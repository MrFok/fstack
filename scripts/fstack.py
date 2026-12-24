"""Offline installation and inspection of one complete fstack release."""
import argparse
import json
import os
import re
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from portable import SKILLS, bundle, check_path, collect, package, read_json, require, sha


def fingerprint(files):
    return sha(json.dumps({p: sha(data) for p, data in files.items()}, sort_keys=True).encode())


def exists(path):
    return os.path.lexists(path)


def check_parents(path):
    for part in [*reversed(path.parents), path]:
        if exists(part):
            check_path(part)
            require(part.is_dir(), f"Directory required: {part}")


def inspect(root, state):
    check_parents(root)
    check_parents(state)
    index = state / "current.json"
    if not exists(index):
        return {"managed": {}, "previous": None}
    check_path(index)
    current = read_json(index)
    require("fstack" in current["managed"] and set(current["managed"]) <= set(SKILLS),
            "Unrecognized ownership state")
    for name, digest in current["managed"].items():
        target = root / name
        require(exists(target) and fingerprint(collect(target)) == digest,
                f"Missing or locally changed: {target}. Preserve and review before continuing.")
    return current


def write_tree(root, files):
    root.mkdir()
    for path, data in files.items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def apply(root, state, current, desired):
    state.mkdir(parents=True, exist_ok=True)
    root.mkdir(exist_ok=True)
    lock = state / "busy"
    lock.mkdir()
    try:
        require(inspect(root, state) == current, "Installation changed since preview")
        with TemporaryDirectory(dir=state) as tmp:
            stage = Path(tmp)
            for name, files in desired.items():
                write_tree(stage / name, files)
                require(collect(stage / name) == files, f"Staging failed: {name}")
            revision = uuid4().hex
            backup = state / revision
            backup.mkdir()
            (backup / "before.json").write_text(json.dumps(current), encoding="utf8")
            record = {"managed": {n: fingerprint(files) for n, files in desired.items()},
                      "previous": revision}
            index = state / "current.json"
            (stage / "next.json").write_text(json.dumps(record), encoding="utf8")
            saved, placed = [], []
            try:
                for name in current["managed"]:
                    (root / name).rename(backup / name)
                    saved.append(name)
                    require(fingerprint(collect(backup / name)) == current["managed"][name],
                            f"Concurrent change: {name}")
                for name in desired:
                    require(not exists(root / name), f"Conflict: {root / name}")
                    (stage / name).rename(root / name)
                    placed.append(name)
                if desired:
                    (stage / "next.json").replace(index)
                else:
                    index.unlink()
            except BaseException:
                for name in reversed(placed):
                    (root / name).rename(stage / name)
                for name in saved:
                    (backup / name).rename(root / name)
                raise
    finally:
        lock.rmdir()


def restore(state, current):
    revision = current["previous"]
    require(revision and re.fullmatch("[0-9a-f]{32}", revision), "No previous installation")
    backup = state / revision
    check_parents(backup)
    check_path(backup / "before.json")
    before = read_json(backup / "before.json")["managed"]
    require(set(before) <= set(SKILLS), "Bad backup")
    files = {name: collect(backup / name) for name in before}
    require(all(fingerprint(files[n]) == digest for n, digest in before.items()), "Changed backup")
    return files


def run(args):
    if args.action == "bundle":
        require(args.output, "Provide --output FILE.zip")
        bundle(args.output, package())
        return {"archive": str(args.output), "sha256": sha(args.output.read_bytes())}
    root = Path(os.path.abspath(args.root.expanduser()))
    require(root != root.parent, "Choose a dedicated skills directory")
    state = root.parent / (".fstack-" + root.name)
    current = inspect(root, state)
    managed = current["managed"]
    result = {"root": str(root), "managed": list(managed)}
    if args.action in ("rollback", "uninstall"):
        require(managed, "No managed installation")
        desired = restore(state, current) if args.action == "rollback" else {}
    else:
        desired = package().copy()
        result["specialists"] = desired["fstack"]["catalog.md"].count(b"\n- [")
        result["drivers"] = "External runtimes and host discovery require a separate smoke test"
        result["oracle"] = "bundled and standalone"
        if root == Path.home() / ".agents/skills":
            result["other_user_skills"] = [
                str(p) for host in (".codex", ".cursor") for skill in SKILLS
                if (p := Path.home() / host / "skills" / skill / "SKILL.md").is_file()
            ]
            require(not (args.apply and args.action == "install" and not managed and
                         result["other_user_skills"]),
                    "Existing host-specific skills detected. Review preview and use a scoped project root.")
        for name in SKILLS:
            path = root / name
            if name in managed or not exists(path):
                continue
            check_path(path)
            require(name == "oracle-testing", f"Existing unmanaged skill: {path}. Choose a clean project root.")
            require(path.is_dir() and (path / "SKILL.md").is_file(), f"Incomplete existing oracle: {path}")
            check_path(path / "SKILL.md")
            del desired[name]
            result["oracle"] = "bundled, preserved existing standalone path (unverified)"
        if args.action == "doctor":
            require(managed, "No managed installation")
            require(set(desired) == set(managed), "Missing standalone oracle")
            require(all(fingerprint(files) == managed[n] for n, files in desired.items()),
                    "Installed release differs from source. Preview install for an update.")
            return {**result, "integrity": "ok"}
    after = {n: fingerprint(files) for n, files in desired.items()}
    if after == managed:
        return {**result, "status": "unchanged"}
    result.update(action=args.action, after=list(desired), state=str(state))
    if args.apply:
        apply(root, state, current, desired)
    return {**result, "status": "applied" if args.apply else "preview"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "doctor", "rollback", "uninstall", "bundle"])
    parser.add_argument("--root", type=Path, default=Path.home() / ".agents/skills",
                        help="Skill discovery directory, e.g. PROJECT/.agents/skills")
    parser.add_argument("--apply", action="store_true", help="Apply a previewable change")
    parser.add_argument("--output", type=Path, help="New archive for bundle")
    args = parser.parse_args()
    try:
        print(json.dumps(run(args), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        sys.exit(f"fstack: {exc}")


if __name__ == "__main__":
    main()
