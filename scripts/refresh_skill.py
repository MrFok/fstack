"""Prepare a reviewable update from a local upstream Git checkout. Never edit the library."""
import argparse
import difflib
import json
import re
import subprocess
from pathlib import Path

from portable import LIBRARY, ROOT, read_json, require, sha, specialist


def git(checkout, *args):
    return subprocess.check_output(["git", "-C", str(checkout), *args])


def tree_at(checkout, revision, directory):
    require(re.fullmatch("[a-f0-9]{40}", revision), "Expected a full commit id")
    spec = f"{revision}:{directory}" if directory != "." else revision
    records = git(checkout, "ls-tree", "-rz", spec).split(b"\0")
    return {path.decode(): header.split()[::2] for record in records if record
            for header, path in [record.split(b"\t", 1)]}


def make_patch(checkout, name, revision):
    index = ROOT / "skills/inventory.json"
    inventory = read_json(index)
    entry = next((e for e in inventory["included"] if e["name"] == name), None)
    require(entry and entry["source"] != "local-custom" and not entry["omitted"],
            "Custom or partially exported source requires manual review")
    source = git(checkout, "remote", "get-url", "origin").decode().strip().removesuffix(".git")
    require(source == entry["source"], "Expected the inventory's HTTPS origin")
    current = specialist(entry)
    directory = entry["upstream_path"]
    old = entry["reference_revision"]
    before = tree_at(checkout, old, directory)
    after = tree_at(checkout, revision, directory)
    changed = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
    tracked = {f["path"] for f in entry["files"]}
    require(changed and changed <= tracked and before.keys() == after.keys(),
            "No update or upstream layout/extra files changed. Review upstream first.")
    paths = git(checkout, "diff", "--no-renames", "--name-only", "-z", old, revision).decode()
    require(not re.search(r"(?i)(^|[/\x00])(license|copying|notice)", paths),
            "Review changed upstream license or notices first")
    pending = {}
    for file in entry["files"]:
        path = file["path"]
        require(path in before and before[path][0] == after[path][0] and
                before[path][0] in (b"100644", b"100755"), f"Review file mode or mapping: {path}")
        if path not in changed:
            continue
        original, updated = [git(checkout, "cat-file", "blob", t[path][1].decode()) for t in (before, after)]
        require(original.replace(b"\r\n", b"\n") == current[path],
                f"Local adaptation requires a reviewed merge: {path}")
        normalized = updated.replace(b"\r\n", b"\n")
        require(b"\x00" not in normalized, f"Review binary separately: {path}")
        file.update(source_sha256=sha(updated), published_sha256=sha(normalized))
        pending[LIBRARY / name / path] = normalized
    provenance = LIBRARY / name / "PROVENANCE.json"
    metadata = read_json(provenance)
    require("source_comparison" not in metadata, "Review adapted sources separately")
    for record in (entry, metadata):
        record["reference_revision"] = revision
        record["copy"] = "installed local snapshot with upstream file updates; UTF-8/LF normalized"
    for path, data in ((index, inventory), (provenance, metadata)):
        pending[path] = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
    patch = []
    for path, data in pending.items():
        relative = path.relative_to(ROOT).as_posix()
        lines = path.read_bytes().decode().splitlines(True)
        updated = data.decode().splitlines(True)
        require(all(not group or group[-1].endswith("\n") for group in (lines, updated)),
                f"Review missing final newline: {relative}")
        patch.extend(difflib.unified_diff(lines, updated, "a/" + relative, "b/" + relative))
    return "".join(patch)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("name")
    parser.add_argument("revision")
    parser.add_argument("patch", type=Path)
    args = parser.parse_args()
    try:
        result = make_patch(args.checkout, args.name, args.revision)
        with args.patch.open("x", encoding="utf8", newline="\n") as output:
            output.write(result)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
