"""Producer provenance regressions using temporary, fully archived inputs."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import evaluate_calibration as producer
from scripts import verify_optimization as verifier
import test_calibration as legacy


class CalibrationProvenanceTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="minimind-calibration-provenance-")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.history = legacy.ScriptTests.fixture(self.root)
        self.manifest_path = self.history / "artifact-manifest.json"
        self.output = self.root / "output"
        self.enterContext(patch.object(producer, "ROOT", self.root))
        self.enterContext(patch.object(producer, "HISTORY", self.history))

    @staticmethod
    def dump(path, value):
        path.write_text(producer._json(value), encoding="utf-8", newline="\n")

    def test_each_dependency_requires_its_archived_bytes(self):
        manifest = verifier.read_json(self.manifest_path)
        self.assertEqual(len(manifest["files"]), 7)
        for name in manifest["files"]:
            with self.subTest(name=name):
                path = self.history / name
                original = path.read_bytes()
                try:
                    path.write_bytes(original + b"\n")
                    with self.assertRaisesRegex(ValueError, "historical artifact manifest SHA256"):
                        producer.run_evaluation(self.output)
                    self.assertFalse(self.output.exists())
                finally:
                    path.write_bytes(original)

    def test_each_dependency_requires_an_archive_entry(self):
        manifest = verifier.read_json(self.manifest_path)
        for name in manifest["files"]:
            with self.subTest(name=name):
                changed = deepcopy(manifest)
                del changed["files"][name]
                self.dump(self.manifest_path, changed)
                with self.assertRaisesRegex(ValueError, "historical artifact manifest SHA256"):
                    producer.run_evaluation(self.output)
                self.assertFalse(self.output.exists())

    def test_changed_scores_cannot_be_regenerated_under_old_archive(self):
        path = self.history / "test/qkvo-r8-likelihood.jsonl"
        rows = verifier.read_rows(path)
        winner = max("ABCD", key=rows[0]["option_scores"].get)
        rows[0]["option_scores"][winner] += 1.0
        path.write_text("".join(json.dumps(row, allow_nan=False) + "\n" for row in rows),
                        encoding="utf-8", newline="\n")
        with patch.object(producer, "evaluate_calibration", side_effect=AssertionError("unexpected evaluation")):
            with self.assertRaisesRegex(ValueError, "SHA256 disagrees with test/qkvo-r8-likelihood.jsonl"):
                producer.run_evaluation(self.output)
        self.assertFalse(self.output.exists())

    def test_validation_archive_failure_prevents_fit(self):
        path = self.history / "selection.json"
        path.write_bytes(path.read_bytes() + b"\n")
        with patch.object(producer, "fit_calibration", side_effect=AssertionError("unexpected fit")):
            with self.assertRaisesRegex(ValueError, "SHA256 disagrees with selection.json"):
                producer.run_evaluation(self.output)

    def test_test_inputs_are_not_opened_until_policy_is_serialized(self):
        frozen, opened = [], set()
        original_json, original_open = producer._json, Path.open
        test_paths = {self.root / "data/test.jsonl",
                      self.history / "test/qkvo-r8-likelihood.jsonl",
                      self.history / "test/qkvo-r8-metadata.json"}

        def serialize(value):
            text = original_json(value)
            if "fit" in value and "refusal" in value:
                frozen.append(text)
            return text

        def open_file(path, *args, **kwargs):
            if path in test_paths:
                self.assertTrue(frozen, f"test input opened before policy freeze: {path}")
                opened.add(path)
            return original_open(path, *args, **kwargs)

        with patch.object(producer, "_json", side_effect=serialize), \
                patch.object(Path, "open", autospec=True, side_effect=open_file):
            producer.run_evaluation(self.output)
        self.assertEqual(opened, test_paths)
        policy_path = self.output / "calibration.json"
        self.assertEqual(policy_path.read_text(encoding="utf-8"), frozen[0])
        report = verifier.read_json(self.output / "report.json")
        self.assertEqual(report["provenance"]["artifact_sha256"], verifier.sha256(policy_path))

    def test_restamped_metadata_still_requires_matching_model_identity(self):
        path = self.history / "test/qkvo-r8-metadata.json"
        metadata = verifier.read_json(path)
        metadata["adapter_sha256"] = "c" * 64
        self.dump(path, metadata)
        legacy.ScriptTests.restamp_fixture(self.history, path)
        with self.assertRaisesRegex(ValueError, "identities disagree"):
            producer.run_evaluation(self.output)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
