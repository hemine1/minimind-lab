"""Configuration drift checks do not install packages or import models."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import check_project_config as config


class ProjectConfigTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        for name in ("pyproject.toml", "requirements.txt", "environment/constraints-tested.txt", *config.RESOURCES):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((config.ROOT / name).read_bytes())

    def test_current_source_configuration_matches(self):
        result = config.check(self.root)
        self.assertTrue(result["ok"])
        self.assertFalse(result["installed_dependencies_checked"])

    def test_requirements_drift_is_rejected(self):
        path = self.root / "requirements.txt"
        path.write_text("torch==2.6.0\ntransformers==4.57.5\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "requirements differ"):
            config.check(self.root)

    def test_constraint_drift_is_rejected(self):
        path = self.root / "environment/constraints-tested.txt"
        path.write_text("torch==2.5.0\ntransformers==4.57.6\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "constraints differ"):
            config.check(self.root)

    def test_missing_source_resource_is_rejected(self):
        (self.root / "web/assistant.html").unlink()
        with self.assertRaisesRegex(ValueError, "resources missing"):
            config.check(self.root)

    def test_duplicate_pins_are_rejected_after_name_normalization(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            config.pinned_dependencies(["some_name==1", "Some-Name==1"])

    def test_non_exact_pin_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "exact dependency"):
            config.pinned_dependencies(["torch>=2.6"])

    def test_supported_python_metadata_is_checked(self):
        path = self.root / "pyproject.toml"
        path.write_text(path.read_text(encoding="utf-8").replace(">=3.11,<3.14", ">=3.11"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Python range"):
            config.check(self.root)

    def test_local_wheel_version_suffix_is_preserved(self):
        with patch.object(config.metadata, "version", side_effect=lambda name:
                          "2.6.0+cu124" if name == "torch" else "4.57.6"):
            result = config.check(self.root, check_installed=True)
        self.assertEqual(result["installed_versions"]["torch"], "2.6.0+cu124")

    def test_wrong_installed_version_is_rejected(self):
        with patch.object(config.metadata, "version", return_value="0.0.0"):
            with self.assertRaisesRegex(ValueError, "Installed"):
                config.check(self.root, check_installed=True)


if __name__ == "__main__":
    unittest.main()
