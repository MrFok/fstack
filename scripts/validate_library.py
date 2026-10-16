import hashlib
import json
from pathlib import Path
from validate import local_links

ROOT = Path(__file__).resolve().parents[1]


def validate():
    inventory = json.loads((ROOT / "skills/inventory.json").read_text(encoding="utf-8-sig"))
    library = ROOT / "skills/library"
    names = [entry["name"] for entry in inventory["included"]]
    assert len(names) == len(set(names)) == 69
    assert {p.name for p in library.iterdir()} == set(names)
    count = 0
    for entry in inventory["included"]:
        directory = library / entry["name"]
        assert entry["source"] in ("https://github.com/mattpocock/skills", "https://github.com/garrytan/gstack")
        assert entry["license"] == "MIT" and len(entry["reference_revision"]) == 40
        expected = {f["path"] for f in entry["files"]} | {"LICENSE", "NOTICE.md", "PROVENANCE.json"}
        assert {p.relative_to(directory).as_posix() for p in directory.rglob("*") if p.is_file()} == expected
        assert "Permission is hereby granted" in (directory / "LICENSE").read_text(encoding="utf-8-sig")
        assert entry["author"] in (directory / "NOTICE.md").read_text(encoding="utf-8-sig")
        assert "installed local snapshot" in (directory / "PROVENANCE.json").read_text(encoding="utf-8-sig")
        for file in entry["files"]:
            path = directory / file["path"]
            assert path.resolve().is_relative_to(directory.resolve()) and not path.is_symlink()
            assert hashlib.sha256(path.read_bytes()).hexdigest() == file["published_sha256"], str(path)
            count += 1
        for omitted in entry["omitted"]:
            assert not (directory / omitted["path"]).exists(), omitted
    for path in library.rglob("*.md"):
        for link in local_links(path):
            assert link.exists(), f"Missing reference: {path} -> {link}"
    assert not set(names) & {e["name"] for e in inventory["excluded"]}
    return {"library_directories": len(names), "source_files": count, "attribution_files": len(names) * 3, "excluded_directories": len(inventory["excluded"]), "model_calls": 0}


if __name__ == "__main__":
    print(json.dumps(validate(), indent=2))
