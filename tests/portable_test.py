import json
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fstack
import portable
from validate import local_links


class PortableTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "my project/.agents/skills"
        self.release = {name: {"SKILL.md": b"one"} for name in portable.SKILLS}
        self.release["fstack"]["catalog.md"] = b""
        mock = patch.object(fstack, "package", return_value=self.release)
        mock.start()
        self.addCleanup(mock.stop)

    def run_cli(self, action="install", apply=True):
        return fstack.run(Namespace(action=action, root=self.root, apply=apply))

    def test_full_install_and_portable_archive(self):
        self.release.update(portable.package())
        self.assertEqual(self.run_cli(apply=False)["status"], "preview")
        self.assertFalse(self.root.parent.exists())
        self.run_cli()
        result = self.run_cli("doctor")
        names = {e["name"] for e in portable.read_json(portable.ROOT / "skills/inventory.json")["included"]}
        folder = self.root / "fstack"
        self.assertEqual({p.name for p in (folder / "library").iterdir()}, names | {"oracle-testing"})
        self.assertEqual(result["specialists"], len(names) + 1)
        self.assertEqual(len(list(self.root.rglob("SKILL.md"))), 2)
        bindings = json.loads((folder / "bindings.json").read_text())
        self.assertEqual(set(bindings), set(portable.read_json(portable.CODEX / "owners.json")))
        for guide in bindings.values():
            self.assertTrue((folder / guide).is_file())
        self.assertEqual((folder / bindings["oracle"]).read_bytes(),
                         (self.root / "oracle-testing/SKILL.md").read_bytes())
        for path in folder.rglob("*.md"):
            for link in local_links(path):
                self.assertTrue(link.is_relative_to(folder) and link.exists(), (path, link))
        archives = [self.root.parent / f"{i}.zip" for i in range(2)]
        for target in archives:
            portable.bundle(target, self.release)
        self.assertEqual(archives[0].read_bytes(), archives[1].read_bytes())
        self.assertEqual(portable.embedded(archives[0]), self.release)
        with ZipFile(archives[0]) as zipfile:
            self.assertFalse(any("PERMISSION.md" in name for name in zipfile.namelist()))
            self.assertEqual(zipfile.read("fstack/library/tdd/guide.md"),
                             (folder / "library/tdd/guide.md").read_bytes())

    def test_updates_and_rollback_preserve_existing_oracle(self):
        existing = self.root / "oracle-testing/SKILL.md"
        existing.parent.mkdir(parents=True)
        existing.write_bytes(b"custom")
        self.run_cli()
        self.assertEqual(self.run_cli()["status"], "unchanged")
        self.release["fstack"]["SKILL.md"] = b"two"
        self.run_cli()
        self.run_cli("rollback")
        self.assertEqual((self.root / "fstack/SKILL.md").read_bytes(), b"one")
        self.run_cli("uninstall")
        self.assertEqual(existing.read_bytes(), b"custom")
        self.assertFalse((self.root / "fstack").exists())

    def test_refuses_unmanaged_and_local_changes(self):
        custom = self.root / "fstack"
        custom.mkdir(parents=True)
        with self.assertRaisesRegex(ValueError, "unmanaged"):
            self.run_cli()
        custom.rmdir()
        self.run_cli()
        hidden = custom / ".local"
        hidden.write_text("mine")
        for action in ("install", "doctor", "rollback", "uninstall"):
            with self.assertRaisesRegex(ValueError, "locally changed"):
                self.run_cli(action)
        self.assertEqual(hidden.read_text(), "mine")

    def test_failure_restores_both_directories(self):
        self.run_cli()
        self.release["fstack"]["SKILL.md"] = b"two"
        with patch.object(Path, "replace", side_effect=OSError("injected failure")):
            with self.assertRaisesRegex(OSError, "injected"):
                self.run_cli()
        for name in portable.SKILLS:
            self.assertEqual((self.root / name / "SKILL.md").read_bytes(), b"one")
        self.run_cli("rollback")
        self.assertEqual(list(self.root.iterdir()), [])

    def test_windows_metadata_matches_clean_checkout(self):
        entry = portable.read_json(portable.ROOT / "skills/inventory.json")["included"][0]
        baseline = portable.specialist(entry)
        windows = baseline.copy()
        for path in ("NOTICE.md", "PROVENANCE.json"):
            windows[path] = baseline[path].replace(b"\n", b"\r\n")
        with patch.object(portable, "collect", return_value=windows):
            self.assertEqual(portable.specialist(entry), baseline)
        self.assertNotIn(b"\r", baseline["NOTICE.md"])

    def test_refuse_corrupt_inventory(self):
        entry = portable.read_json(portable.ROOT / "skills/inventory.json")["included"][0]
        entry["files"][0]["published_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "locked file"):
            portable.specialist(entry)


if __name__ == "__main__":
    unittest.main()
