import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def validate():
    catalog = json.loads((ROOT / "skills/pstack-catalog.json").read_text(encoding="utf-8-sig"))
    lock = json.loads((ROOT / "upstream.lock.json").read_text(encoding="utf-8-sig"))
    assert catalog["catalog_only"] is True
    assert catalog["revision"] == lock["revision"] and catalog["version"] == lock["version"]
    entries = catalog["entries"]
    assert len(entries) == len({entry["name"] for entry in entries}) == 54
    assert sum(entry["status"] == "adapted" for entry in entries) == 5
    document = (ROOT / "skills/PSTACK-CATALOG.md").read_text(encoding="utf-8-sig")
    for entry in entries:
        assert entry["status"] in {"adapted", "adapted (partial)", "covered", "covered (partial)", "not installed"}
        assert entry["source"] == f'https://github.com/cursor/plugins/blob/{catalog["revision"]}/pstack/skills/{entry["name"]}/SKILL.md'
        assert entry["description"] and entry["coverage"]
        assert re.fullmatch(r"[0-9a-f]{64}", entry["source_sha256"])
        assert f'[{entry["name"]}]({entry["source"]})' in document
    assert "does not install, register, activate" in document
    return {"catalog_entries": len(entries), "catalog_only": True, "model_calls": 0}


if __name__ == "__main__":
    print(json.dumps(validate(), indent=2))
