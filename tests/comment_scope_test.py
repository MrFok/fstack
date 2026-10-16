import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from comment_scope import packet


class CommentScope(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="comment-scope-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.run_git("init", "--quiet")
        (self.root / "app.py").write_text("# Copyright Example; MIT\nvalue = 1\n")
        self.run_git("add", "app.py")
        self.run_git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "--quiet", "-m", "fixture")

    def run_git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root)

    def fingerprint(self):
        return {p.relative_to(self.root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in self.root.rglob("*") if p.is_file()}

    def test_unchanged_and_traversal_rejected(self):
        for path in ("app.py", "../escape.py"):
            with self.assertRaises(ValueError):
                packet(self.root, [path], "review")

    def test_review_preserves_all_files_and_legal_text(self):
        (self.root / "app.py").write_text("# Copyright Example; MIT\n# obvious narration\nvalue = 2\n")
        before = self.fingerprint()
        result = packet(self.root, ["app.py"], "review")
        self.assertEqual(before, self.fingerprint())
        self.assertFalse(result["reviewer_may_write"])
        self.assertFalse(result["owner_may_apply_accepted_scoped_fixes"])
        self.assertIn("Copyright Example; MIT", result["files"][0]["content"])

    def test_change_permission_does_not_edit(self):
        (self.root / "new.ts").write_text("// TODO narration\nexport const value = 1;\n")
        before = self.fingerprint()
        result = packet(self.root, ["new.ts"], "change")
        self.assertEqual(before, self.fingerprint())
        self.assertTrue(result["owner_may_apply_accepted_scoped_fixes"])
        self.assertFalse(result["reviewer_may_write"])
        self.assertEqual([f["path"] for f in result["files"]], ["new.ts"])

    def test_staged_and_unstaged_changes_are_pinned(self):
        path = self.root / "app.py"
        path.write_text("value = 2\n")
        self.run_git("add", "app.py")
        path.write_text("value = 3\n")
        result = packet(self.root, ["app.py"], "review")
        self.assertIn("+value = 3", result["files"][0]["diff"])
        self.assertEqual(result["files"][0]["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())

    def test_generated_vendor_and_noncode_rejected(self):
        for name, text in (("vendor/lib.py", "value = 1"), ("generated.py", "# @generated\nvalue = 1"), ("notes.md", "hello")):
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            path.write_text(text)
            with self.assertRaises(ValueError):
                packet(self.root, [name], "change")

    def test_policy_preserves_strict_exceptions_and_review_boundary(self):
        policy = (ROOT / "core/comment-review.md").read_text(encoding="utf-8-sig")
        for phrase in ("Start from deletion", "Legal, copyright, and license", "external dependency", "tooling directives", "public API contract", "issue/RFC", "MUST KILL", "safety suppressions", "stop at the report", "Pin behavior", "second failed report"):
            self.assertIn(phrase, policy)


if __name__ == "__main__":
    unittest.main()
