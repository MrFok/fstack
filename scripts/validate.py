"""Validate the assembled package and retained local reference closure without model calls."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = set(json.loads((ROOT / "adapters/codex/entrypoints.json").read_text(encoding="utf-8-sig")))


def local_links(path):
    text = path.read_text(encoding="utf-8-sig")
    text = re.sub(r"(?ms)^```.*?^```\s*$", "", text)
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
        target = target.strip("<>").split("#", 1)[0]
        if not target or re.match(r"[a-z]+://", target, re.I):
            continue
        if any(part in target for part in ("<", ">", "$", "{", " ")):
            continue
        yield (path.parent / target).resolve()


def validate_owners(owner_root):
    checked = set()
    owners = json.loads((ROOT / "adapters/codex/owners.json").read_text())
    retired = json.loads((ROOT / "adapters/windows/retirement-plan.json").read_text())["directories"]
    retired = {name.casefold() for name in retired}
    queue = [(owner_root / p).resolve() for p in owners.values()]
    while queue:
        path = queue.pop()
        if not path.is_relative_to(owner_root.resolve()):
            raise ValueError(f"Owner escapes root: {path}")
        relative = path.relative_to(owner_root.resolve())
        if not relative.parts or relative.parts[0].casefold() in retired:
            raise ValueError(f"Required retained reference is scheduled for retirement: {path}")
        if path in checked:
            continue
        if not path.exists():
            raise ValueError(f"Missing retained dependency: {path}")
        checked.add(path)
        if path.suffix == ".md":
            queue.extend(local_links(path))
    return len(checked)


def validate(package, owner_root=None):
    skills = list(package.rglob("SKILL.md"))
    assert NAMES == {"fstack", "setup-pstack", "poteto-mode", "poteto-help", "correct", "no-comments"}
    assert {p.parent.name for p in skills} == NAMES and len(skills) == len(NAMES), "Exactly the declared entrypoints required"
    for skill in skills:
        text = skill.read_text(encoding="utf-8-sig")
        assert text.startswith("---\n"), f"Missing frontmatter: {skill}"
        assert f"name: {skill.parent.name}\n" in text
        assert re.search(r"(?m)^description: .+", text)
        metadata = (skill.parent / "agents/openai.yaml").read_text(encoding="utf-8-sig")
        implicit = "true" if skill.parent.name == "fstack" else "false"
        assert re.search(rf"(?m)^  allow_implicit_invocation: {implicit}$", metadata), skill
        assert (skill.parent / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes()
    for path in package.rglob("*.md"):
        for link in local_links(path):
            assert link.exists(), f"Dangling link: {path} -> {link}"
    assert len(list((package / "fstack/core/playbooks").glob("*.md"))) == 5
    for path in (ROOT / "core").rglob("*.md"):
        text = path.read_text(encoding="utf-8-sig")
        assert not re.search(r"Codex|Cursor|CODEX_HOME|\.codex|Task tool|subagent_type|\$poteto", text, re.I), f"Agent-specific core: {path}"
    lock = json.loads((ROOT / "upstream.lock.json").read_text(encoding="utf-8-sig"))
    assert lock["revision"] == "99743e9c151c8537cbbf1f98bb38f34ef3368453"
    assert lock["version"] == "0.15.25" and lock["author"] == "Lauren Tan"
    assert len(lock["files"]) == 39 and all(re.fullmatch(r"[0-9a-f]{64}", f["sha256"]) for f in lock["files"])
    owner_count = validate_owners(owner_root) if owner_root else 0
    return {"skills": len(skills), "playbooks": 5, "retained_reference_files": owner_count, "model_calls": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path, nargs="?")
    parser.add_argument("--owner-root", type=Path)
    parser.add_argument("--owners-only", action="store_true")
    args = parser.parse_args()
    if args.owners_only:
        if not args.owner_root:
            parser.error("--owners-only requires --owner-root")
        result = {"retained_reference_files": validate_owners(args.owner_root.resolve()), "model_calls": 0}
    else:
        if not args.package:
            parser.error("package is required unless --owners-only is selected")
        result = validate(args.package.resolve(), args.owner_root)
    print(json.dumps(result, indent=2))
