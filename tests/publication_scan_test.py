import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCANNER = ROOT / "scripts/publication_scan.py"
MARKER = "LOCAL_ONLY_FIXTURE_MARKER"


class PublicationSnapshot(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="publication-snapshot-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "--quiet")
        (self.root / "base.txt").write_text("safe fixture\n", encoding="utf-8")
        self.git("add", "base.txt")
        self.commit()
        self.markers = self.root / "private-markers.txt"
        self.markers.write_text(MARKER + "\n", encoding="utf-8")

    def git(self, *args, data=None):
        return subprocess.check_output(["git", *args], cwd=self.root, input=data)

    def commit(self):
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgSign=false", "-c", "core.hooksPath=nonexistent-fixture-hooks", "commit", "--quiet", "-m", "fixture")

    def scan(self, *args):
        process = subprocess.run([sys.executable, str(SCANNER), "--root", str(self.root), "--private-markers", str(self.markers), *args], capture_output=True, text=True)
        return process.returncode, json.loads(process.stdout)

    def stage(self, name, content):
        path = self.root / name
        path.write_text(content, encoding="utf-8")
        self.git("add", "--", name)
        return path

    def test_staged_marker_cannot_be_hidden_by_clean_worktree(self):
        path = self.stage("staged.txt", MARKER)
        path.write_text("clean working copy\n", encoding="utf-8")
        code, result = self.scan()
        self.assertEqual(code, 1)
        self.assertIn("local-only marker", result["failures"]["staged.txt"])

    def test_unstaged_marker_does_not_fail_clean_index(self):
        path = self.stage("staged.txt", "clean staged content\n")
        path.write_text(MARKER, encoding="utf-8")
        code, result = self.scan()
        self.assertEqual(code, 0)
        self.assertEqual(result["failures"], {})

    def test_deleted_index_entry_is_not_scanned_from_worktree(self):
        self.stage("removed.txt", MARKER)
        self.commit()
        self.git("rm", "--quiet", "--", "removed.txt")
        (self.root / "removed.txt").write_text(MARKER, encoding="utf-8")
        code, result = self.scan()
        self.assertEqual(code, 0)
        self.assertEqual(result["files_checked"], 1)

    def test_rename_reports_new_index_path_and_original_blob(self):
        self.stage("before.txt", MARKER)
        self.commit()
        self.git("mv", "--", "before.txt", "after.txt")
        (self.root / "after.txt").write_text("clean working copy\n", encoding="utf-8")
        code, result = self.scan()
        self.assertEqual(code, 1)
        self.assertIn("after.txt", result["failures"])
        self.assertNotIn("before.txt", result["failures"])

    def test_symlink_index_mode_rejected_without_following_worktree(self):
        oid = self.git("hash-object", "-w", "--stdin", data=b"nonexistent-target.txt").decode().strip()
        self.git("update-index", "--add", "--cacheinfo", f"120000,{oid},link.txt")
        (self.root / "link.txt").write_text("ordinary clean working file\n", encoding="utf-8")
        code, result = self.scan()
        self.assertEqual(code, 1)
        self.assertIn("symlink", " ".join(result["failures"]["link.txt"]))

    def test_gitlink_index_mode_rejected(self):
        oid = self.git("rev-parse", "HEAD").decode().strip()
        self.git("update-index", "--add", "--cacheinfo", f"160000,{oid},submodule")
        code, result = self.scan()
        self.assertEqual(code, 1)
        self.assertIn("gitlink", " ".join(result["failures"]["submodule"]))

    def test_unmerged_index_fails_closed(self):
        oid = self.git("hash-object", "-w", "--stdin", data=b"clean fixture").decode().strip()
        rows = "".join(f"100644 {oid} {stage}\tconflict.txt\n" for stage in (1, 2, 3))
        self.git("update-index", "--index-info", data=rows.encode())
        code, result = self.scan()
        self.assertEqual(code, 1)
        self.assertIn("unmerged", " ".join(result["failures"]["conflict.txt"]))

    def test_committed_tree_ignores_clean_index_and_missing_worktree(self):
        path = self.stage("committed.txt", MARKER)
        self.commit()
        path.unlink()
        self.git("add", "--", "committed.txt")
        code, result = self.scan("--revision", "HEAD")
        self.assertEqual(code, 1)
        self.assertIn("committed.txt", result["failures"])
        self.assertTrue(result["snapshot"].startswith("tree:"))


if __name__ == "__main__":
    unittest.main()
