import argparse
import re
from pathlib import Path

PATTERNS = {
    "credential literal": re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{25,}|sk-[A-Za-z0-9_-]{25,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"),
    "personal Windows path": re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+(?!Public\b|Default\b)[^\\/\s]+", re.I),
    "private local state": re.compile(r"(?:^|/)(?:auth\.json|history\.jsonl|sessions|\.env)(?:$|/)", re.I),
}


def inspect(path, relative, private_markers=()):
    reasons = []
    if PATTERNS["private local state"].search(relative.replace("\\", "/")):
        reasons.append("private local state")
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeError:
        return reasons + ["binary or non-UTF-8 content requires separate review"]
    if "\0" in text:
        reasons.append("binary content")
    for label in ("credential literal", "personal Windows path"):
        if PATTERNS[label].search(text):
            reasons.append(label)
    if any(marker.casefold() in (relative + "\n" + text).casefold() for marker in private_markers):
        reasons.append("local-only marker")
    return reasons


def scan(root, paths, private_markers=()):
    failures = {}
    for relative in paths:
        candidate = root / relative
        path = candidate.resolve()
        if not path.is_relative_to(root.resolve()) or any(p.is_symlink() for p in (candidate, *candidate.parents)):
            failures[relative] = ["path escapes publication root or is a symlink"]
            continue
        reasons = inspect(path, relative, private_markers)
        if reasons:
            failures[relative] = reasons
    return failures


if __name__ == "__main__":
    import json
    import subprocess
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--private-markers", type=Path, required=True)
    args = parser.parse_args()
    markers = [line.strip() for line in args.private_markers.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    paths = subprocess.check_output(["git", "ls-files", "--cached", "-z"], cwd=args.root).decode().split("\0")
    failures = scan(args.root, [p for p in paths if p], markers)
    print(json.dumps({"files_checked": len([p for p in paths if p]), "failures": failures}, indent=2))
    raise SystemExit(bool(failures))
