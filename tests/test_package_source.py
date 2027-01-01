"""Source delivery checks using isolated temporary Git repositories."""
from pathlib import Path
import subprocess
import tempfile
import unittest
import zipfile

from scripts.package_source import committed_files, package_source, verify_archive


class PackageSourceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "source"
        self.root.mkdir()
        self.run_git("init", "-q")
        self.run_git("config", "user.name", "Source delivery test")
        self.run_git("config", "user.email", "delivery@example.invalid")
        self.run_git("config", "core.autocrlf", "false")
        (self.root / ".gitignore").write_bytes(b"runs/\n")
        (self.root / "readme.md").write_bytes(b"# Source\n")
        (self.root / "binary.bin").write_bytes(bytes(range(256)))
        (self.root / "中文 空格.txt").write_text("源码\n", encoding="utf-8")
        self.run_git("add", "--all")
        self.run_git("commit", "-qm", "fixture")
        self.output = self.root / "runs/source.zip"

    def run_git(self, *arguments):
        return subprocess.check_output(["git", *arguments], cwd=self.root,
                                       stderr=subprocess.STDOUT)

    def test_archive_matches_every_committed_blob(self):
        record = package_source(self.root, self.output)
        commit, contents = committed_files(self.root)
        self.assertEqual(record["commit"], commit)
        self.assertEqual(record["file_count"], 4)
        self.assertTrue(record["all_members_equal_committed_blobs"])
        verify_archive(self.output, contents)
        self.assertTrue(self.output.with_suffix(".delivery.json").is_file())

    def test_modified_source_is_rejected(self):
        (self.root / "readme.md").write_text("pending", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "pending source"):
            package_source(self.root, self.output)
        self.assertFalse(self.output.exists())

    def test_untracked_source_is_rejected(self):
        (self.root / "new.py").write_bytes(b"pass\n")
        with self.assertRaisesRegex(ValueError, "pending source"):
            package_source(self.root, self.output)

    def test_ignored_weights_are_excluded(self):
        (self.root / "runs").mkdir()
        (self.root / "runs/adapter.pt").write_bytes(b"local weight fixture")
        package_source(self.root, self.output)
        with zipfile.ZipFile(self.output) as archive:
            self.assertNotIn("runs/adapter.pt", archive.namelist())

    def test_existing_output_is_not_overwritten(self):
        package_source(self.root, self.output)
        original = self.output.read_bytes()
        with self.assertRaises(FileExistsError):
            package_source(self.root, self.output)
        self.assertEqual(original, self.output.read_bytes())

    def test_archives_are_reproducible_for_same_commit(self):
        first = package_source(self.root, self.output)
        second_path = self.output.with_name("again.zip")
        second = package_source(self.root, second_path)
        self.assertEqual(first["archive_sha256"], second["archive_sha256"])

    def test_corrupt_member_is_detected(self):
        _, contents = committed_files(self.root)
        self.output.parent.mkdir()
        with zipfile.ZipFile(self.output, "w") as archive:
            for name, (_, content) in contents.items():
                archive.writestr(name, b"changed" if name == "readme.md" else content)
        with self.assertRaisesRegex(ValueError, "content differs"):
            verify_archive(self.output, contents)

    def test_extra_member_is_detected(self):
        package_source(self.root, self.output)
        _, contents = committed_files(self.root)
        with zipfile.ZipFile(self.output, "a") as archive:
            archive.writestr("extra.txt", "unexpected")
        with self.assertRaisesRegex(ValueError, "coverage differs"):
            verify_archive(self.output, contents)

    def test_invalid_revision_is_rejected(self):
        with self.assertRaises(subprocess.CalledProcessError):
            package_source(self.root, self.output, "does-not-exist")
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
