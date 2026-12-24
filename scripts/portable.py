"""Build the single portable fstack distribution from the reviewed skill inventory."""
import hashlib
import json
import re
import stat
from pathlib import Path
from zipimport import zipimporter
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "skills/library"
PORTABLE = ROOT / "skills/portable"
CODEX = ROOT / "adapters/codex"
SKILLS = ("fstack", "oracle-testing")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_path(path):
    info = path.lstat()
    require(not path.is_symlink() and not getattr(info, "st_file_attributes", 0)
            & stat.FILE_ATTRIBUTE_REPARSE_POINT, f"Link or junction: {path}")
    require(path.is_dir() or path.is_file(), f"Unsupported file: {path}")


def tree(root):
    check_path(root)
    for path in sorted(root.iterdir()):
        check_path(path)
        if path.is_dir():
            yield from tree(path)
        else:
            yield path


def collect(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in tree(root)}


def instructions(root):
    files = collect(root)
    for path in files:
        require((path.endswith(".md") or path == "LICENSE" or path == "agents/openai.yaml")
                and ".local." not in path and not any(c.startswith(".") for c in path.split("/")),
                f"Unexpected release file: {path}")
    return files


def specialist(entry):
    name = entry["name"]
    require(re.fullmatch(r"[a-z0-9-]+", name), f"Bad skill id: {name}")
    if entry["source"] == "local-custom":
        require(name in {"engineering-gate", "finalize-change"}, name)
        return {"SKILL.md": (PORTABLE / name / "SKILL.md").read_bytes()}
    require(entry["license"] == "MIT" and re.fullmatch("[0-9a-f]{40}", entry["reference_revision"]),
            f"Review source permissions and revision: {name}")
    files = collect(LIBRARY / name)
    expected = {f["path"]: f["published_sha256"] for f in entry["files"]}
    require(set(files) == set(expected) | {"LICENSE", "NOTICE.md", "PROVENANCE.json"},
            f"Inventory mismatch: {name}")
    require(b"Permission is hereby granted" in files["LICENSE"], f"Missing license: {name}")
    for path in ("NOTICE.md", "PROVENANCE.json"):
        files[path] = files[path].replace(b"\r\n", b"\n")
    provenance = json.loads(files["PROVENANCE.json"].decode("utf-8-sig"))
    for key in ("name", "source", "reference_revision", "upstream_path", "license"):
        require(provenance[key] == entry[key], f"Source mismatch: {name}/{key}")
    for path, digest in expected.items():
        require(sha(files[path]) == digest, f"Changed locked file: {name}/{path}")
    return files


def embedded(archive):
    content = {name: {} for name in SKILLS}
    with ZipFile(archive) as release:
        for info in release.infolist():
            if info.filename in {"__main__.py", "portable.py", "release.json"}:
                continue
            name, _, path = info.filename.partition("/")
            require(name in content and not re.search(r"[:\\\\]", path) and
                    all(part not in ("", ".", "..") for part in path.split("/")),
                    f"Invalid release path: {info.filename}")
            require(path not in content[name], "Duplicate release entry")
            content[name][path] = release.read(info)
        require(json.loads(release.read("release.json")) == manifest(content),
                "Release content differs from manifest")
    return content


def manifest(content):
    return {f"{name}/{path}": sha(data) for name, files in content.items()
            for path, data in files.items()}


def package():
    if isinstance(__loader__, zipimporter):
        return embedded(__loader__.archive)
    files = instructions(CODEX / "skills/fstack")
    for path, data in instructions(ROOT / "core").items():
        files["core/" + path] = data
    files.update(instructions(ROOT / "adapters/portable"))
    files["SKILL.md"] += b"""
For an explicit correction use [correction](core/correction.md). For no-comments use the [comment policy](core/comment-review.md) and [reviewer instructions](references/comment-sicko.md). Treat poteto-mode as an alias. For help explain the relevant workflow without changing setup.
"""
    files["references/comment-sicko.md"] = (CODEX / "skills/no-comments/references/comment-sicko.md").read_bytes()
    entries = read_json(ROOT / "skills/inventory.json")["included"]
    catalog = {}
    for entry in entries:
        name = entry["name"]
        require(name not in catalog, f"Duplicate: {name}")
        source = specialist(entry)
        header = re.search(rb"(?m)^name: (\S+)", source["SKILL.md"])
        require(header, f"Missing skill name: {name}")
        title = header[1].decode()
        guide = f"library/{name}/guide.md"
        catalog[name] = {"invoke": title, "guide": guide}
        for path, data in source.items():
            if path.endswith(".md"):
                data = re.sub(rb"\]\((?:\./)?SKILL\.md", b"](guide.md", data)
            target = guide if path == "SKILL.md" else f"library/{name}/{path}"
            require(target not in files, f"Duplicate file: {target}")
            files[target] = data
    oracle = instructions(PORTABLE / "oracle-testing")
    files["library/oracle-testing/guide.md"] = oracle["SKILL.md"]
    catalog["oracle-testing"] = {"invoke": "oracle-testing", "guide": "library/oracle-testing/guide.md"}
    owners = read_json(CODEX / "owners.json")
    bindings = {key: catalog[path.split("/")[0]]["guide"] for key, path in owners.items()}
    files["bindings.json"] = json.dumps(bindings, indent=2).encode()
    lines = ["# Specialists", "", "Read only the requested guide. Paths are relative to this index.", ""]
    for name, item in sorted(catalog.items()):
        lines.append(f"- [{name}]({item['guide']})" + (f" ({item['invoke']})" if name != item["invoke"] else ""))
    files["catalog.md"] = ("\n".join(lines) + "\n").encode()
    require(not any(p.endswith("/SKILL.md") for p in files), "Unexpected nested host skills")
    return {"fstack": files, "oracle-testing": oracle}


def bundle(target, content):
    require(not isinstance(__loader__, zipimporter), "Build a release from the source checkout")
    with ZipFile(target, "x") as archive:
        for path, source in (("__main__.py", "fstack.py"), ("portable.py", "portable.py")):
            archive.writestr(ZipInfo(path), (ROOT / "scripts" / source).read_bytes(), compress_type=ZIP_DEFLATED)
        archive.writestr(ZipInfo("release.json"), json.dumps(manifest(content), sort_keys=True),
                         compress_type=ZIP_DEFLATED)
        for name, files in content.items():
            for path, data in sorted(files.items()):
                archive.writestr(ZipInfo(f"{name}/{path}"), data, compress_type=ZIP_DEFLATED)
