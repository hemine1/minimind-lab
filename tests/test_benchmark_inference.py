import unittest
from pathlib import Path
import tempfile

from scripts.benchmark_inference import check_pair, percentile, snapshot_files, require_unchanged


class BenchmarkTests(unittest.TestCase):
    def fixture(self):
        return {"option_scores": dict.fromkeys("ABCD", -1.4), "prediction": "A",
                "output": "A", "generation_prediction": "A", "token_count": 2, "prompt_tokens": 24}

    def test_interpolated_percentiles(self):
        self.assertEqual(percentile([4, 1, 3, 2], .5), 2.5)
        self.assertAlmostEqual(percentile([4, 1, 3, 2], .95), 3.85)

    def test_equivalence_includes_generation_and_budget(self):
        for key, value in (("prediction", "B"), ("output", "A text"),
                           ("generation_prediction", "INVALID"), ("token_count", 3),
                           ("prompt_tokens", 25)):
            changed = self.fixture()
            changed[key] = value
            self.assertFalse(check_pair(self.fixture(), changed)["equivalent"], key)
        self.assertTrue(check_pair(self.fixture(), self.fixture())["equivalent"])

    def test_score_drift_is_rejected(self):
        changed = self.fixture()
        changed["option_scores"]["A"] += .001
        self.assertFalse(check_pair(self.fixture(), changed)["equivalent"])

    def test_nonfinite_option_is_rejected_even_when_not_first(self):
        changed = self.fixture()
        changed["option_scores"]["D"] = float("nan")
        self.assertFalse(check_pair(self.fixture(), changed)["equivalent"])

    def test_file_identity_is_fixed_before_execution(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "model.json"
            path.write_text("original", encoding="utf-8")
            before = snapshot_files([path])
            require_unchanged(before)
            path.write_text("changed", encoding="utf-8")
            with self.assertRaises(RuntimeError):
                require_unchanged(before)


if __name__ == "__main__":
    unittest.main()
