import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import portable
import refresh_skill


class RefreshTests(unittest.TestCase):
    def test_reviewable_update_preserves_adaptations(self):
        with tempfile.TemporaryDirectory() as name:
            base = Path(name)
            source = base / "source"
            folder = base / "skills/library/example"
            folder.mkdir(parents=True)
            source.mkdir()

            def git(*args, data=None):
                return subprocess.check_output(["git", "-c", "user.name=Fixture",
                                                "-c", "user.email=test@example.org", *args],
                                               cwd=source, input=data).decode().strip()

            git("init", "-q")
            url = "https://github.com/example/fixture"
            git("remote", "add", "origin", url)
            skill = source / "example/SKILL.md"
            skill.parent.mkdir()
            old = b"Original guide\n"
            skill.write_bytes(old)
            git("add", ".")
            git("commit", "-qm", "first")
            entry = dict(name="example", source=url, upstream_path="example", license="MIT",
                         reference_revision=git("rev-parse", "HEAD"), omitted=[],
                         files=[dict(path="SKILL.md", published_sha256=portable.sha(old))])
            index = base / "skills/inventory.json"
            index.write_text(json.dumps({"included": [entry]}) + "\n")
            (folder / "PROVENANCE.json").write_text(json.dumps(entry) + "\n")
            (folder / "NOTICE.md").write_text("Fixture")
            (folder / "LICENSE").write_text("Permission is hereby granted")
            (folder / "SKILL.md").write_bytes(old)
            skill.write_bytes(b"Updated guide\n")
            git("commit", "-qam", "second")
            new = git("rev-parse", "HEAD")
            with patch.object(refresh_skill, "ROOT", base), patch.object(refresh_skill, "LIBRARY", folder.parent), \
                    patch.object(portable, "LIBRARY", folder.parent):
                diff = refresh_skill.make_patch(source, "example", new)
                self.assertIn("+Updated guide", diff)
                self.assertEqual((folder / "SKILL.md").read_bytes(), old)
                subprocess.run(["git", "apply", "--check", "-"], cwd=base, input=diff.encode(), check=True)
                (folder / "SKILL.md").write_bytes(b"Custom guide\n")
                entry["files"][0]["published_sha256"] = portable.sha(b"Custom guide\n")
                index.write_text(json.dumps({"included": [entry]}) + "\n")
                with self.assertRaisesRegex(ValueError, "Local adaptation"):
                    refresh_skill.make_patch(source, "example", new)


if __name__ == "__main__":
    unittest.main()
