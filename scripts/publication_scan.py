import argparse
import hashlib
import io
import json
import re
from pathlib import Path, PurePosixPath
import subprocess

PATTERNS = {
    "credential literal": re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{25,}|sk-[A-Za-z0-9_-]{25,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"),
    "personal Windows path": re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+(?!Public\b|Default\b)[^\\/\s]+", re.I),
    "private local state": re.compile(r"(?:^|/)(?:auth\.json|history\.jsonl|sessions|\.env)(?:$|/)", re.I),
}


def inspect(path, relative, private_markers=()):
    return inspect_bytes(path.read_bytes(), relative, private_markers)


def inspect_bytes(data, relative, private_markers=()):
    reasons = []
    if PATTERNS["private local state"].search(relative.replace("\\", "/")):
        reasons.append("private local state")
    try:
        text = data.decode("utf-8-sig")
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


def git(root, *args, data=None):
    return subprocess.check_output(["git", "--no-optional-locks", *args], cwd=root, input=data)


def snapshot_entries(root, revision=None):
    if revision is None:
        records = git(root, "ls-files", "--stage", "-z")
        entries = []
        for record in records.split(b"\0"):
            if not record:
                continue
            header, path = record.split(b"\t", 1)
            mode, oid, stage = header.decode("ascii").split()
            entries.append((path.decode("utf-8", "surrogateescape"), mode, oid, int(stage)))
        return "index:" + hashlib.sha256(records).hexdigest(), entries
    tree = git(root, "rev-parse", "--verify", "--end-of-options", revision + "^{tree}").decode("ascii").strip()
    records = git(root, "ls-tree", "-r", "-z", "--full-tree", tree)
    entries = []
    for record in records.split(b"\0"):
        if not record:
            continue
        header, path = record.split(b"\t", 1)
        mode, _, oid = header.decode("ascii").split()
        entries.append((path.decode("utf-8", "surrogateescape"), mode, oid, 0))
    return "tree:" + tree, entries


def read_blobs(root, oids):
    if not oids:
        return {}
    requested = sorted(oids)
    output = git(root, "cat-file", "--batch", data=("\n".join(requested) + "\n").encode("ascii"))
    stream = io.BytesIO(output)
    blobs = {}
    for oid in requested:
        fields = stream.readline().decode("ascii").strip().split()
        if len(fields) != 3 or fields[0] != oid or fields[1] != "blob":
            raise ValueError("Snapshot contains an unavailable or non-blob object")
        size = int(fields[2])
        data = stream.read(size)
        if len(data) != size or stream.read(1) != b"\n":
            raise ValueError("Incomplete Git blob response")
        blobs[oid] = data
    if stream.read():
        raise ValueError("Unexpected Git blob response")
    return blobs


def scan_snapshot(root, private_markers=(), revision=None):
    snapshot, entries = snapshot_entries(root, revision)
    failures = {}
    regular = []
    for relative, mode, oid, stage in entries:
        path = PurePosixPath(relative)
        if stage:
            failures[relative] = ["unmerged index entry cannot be published"]
        elif path.is_absolute() or ".." in path.parts:
            failures[relative] = ["invalid snapshot path"]
        elif mode == "120000":
            failures[relative] = ["symlink snapshot entry requires separate review; target not followed"]
        elif mode == "160000":
            failures[relative] = ["gitlink snapshot entry requires separate submodule review"]
        elif mode not in {"100644", "100755"} or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", oid):
            failures[relative] = ["unsupported snapshot entry"]
        else:
            regular.append((relative, oid))
    blobs = read_blobs(root, {oid for _, oid in regular})
    for relative, oid in regular:
        if relative in failures:
            continue
        reasons = inspect_bytes(blobs[oid], relative, private_markers)
        if reasons:
            failures[relative] = reasons
    return {"snapshot": snapshot, "files_checked": len({entry[0] for entry in entries}), "failures": failures}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--private-markers", type=Path, required=True)
    parser.add_argument("--revision", help="Scan an immutable resolved Git tree instead of the current index (for example HEAD)")
    args = parser.parse_args()
    markers = [line.strip() for line in args.private_markers.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    result = scan_snapshot(args.root, markers, args.revision)
    print(json.dumps(result, indent=2))
    raise SystemExit(bool(result["failures"]))
