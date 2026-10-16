"""Validate the assembled package and retained local reference closure without model calls."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = {"setup-pstack", "poteto-mode", "poteto-help", "correct"}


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


def validate(package, owner_root=None):
    skills = list(package.rglob("SKILL.md"))
    assert {p.parent.name for p in skills} == NAMES and len(skills) == 4, "Exactly four registered entrypoints required"
    for skill in skills:
        text = skill.read_text(encoding="utf-8-sig")
        assert text.startswith("---\n"), f"Missing frontmatter: {skill}"
        assert f"name: {skill.parent.name}\n" in text
        assert re.search(r"(?m)^description: .+", text)
        metadata = (skill.parent / "agents/openai.yaml").read_text(encoding="utf-8-sig")
        assert re.search(r"policy:\s+allow_implicit_invocation:\s+false", metadata)
        assert (skill.parent / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes()
    for path in package.rglob("*.md"):
        for link in local_links(path):
            assert link.exists(), f"Dangling link: {path} -> {link}"
    assert len(list((package / "poteto-mode/core/playbooks").glob("*.md"))) == 5
    for path in (ROOT / "core").rglob("*.md"):
        text = path.read_text(encoding="utf-8-sig")
        assert not re.search(r"Codex|Cursor|CODEX_HOME|\.codex|Task tool|subagent_type|\$poteto", text, re.I), f"Agent-specific core: {path}"
    lock = json.loads((ROOT / "upstream.lock.json").read_text(encoding="utf-8-sig"))
    assert lock["revision"] == "99743e9c151c8537cbbf1f98bb38f34ef3368453"
    assert lock["version"] == "0.15.25" and lock["author"] == "Lauren Tan"
    assert len(lock["files"]) == 37 and all(re.fullmatch(r"[0-9a-f]{64}", f["sha256"]) for f in lock["files"])
    checked = set()
    if owner_root:
        owners = json.loads((ROOT / "adapters/codex/owners.json").read_text())
        queue = [(owner_root / p).resolve() for p in owners.values()]
        while queue:
            path = queue.pop()
            assert path.is_relative_to(owner_root.resolve()), f"Owner escapes root: {path}"
            if path in checked:
                continue
            assert path.exists(), f"Missing retained dependency: {path}"
            checked.add(path)
            if path.suffix == ".md":
                queue.extend(local_links(path))
    return {"skills": len(skills), "playbooks": 5, "retained_reference_files": len(checked), "model_calls": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path)
    parser.add_argument("--owner-root", type=Path)
    args = parser.parse_args()
    print(json.dumps(validate(args.package.resolve(), args.owner_root), indent=2))
