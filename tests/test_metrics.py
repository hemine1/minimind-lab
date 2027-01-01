"""CPU-only tests for family-aware evaluation."""

import copy
import math
import random
import unittest
from unittest.mock import patch

from minimind_lab import metrics
from minimind_lab.metrics import compare, summarize


def row(identifier="one", family="family-one", topic="os", answer="A", prediction="A", mode="base", **extra):
    return {"id": identifier, "family_id": family, "topic": topic, "answer": answer,
            "prediction": prediction, "mode": mode, "latency_ms": 2.0, **extra}


class MetricsTests(unittest.TestCase):
    def test_accuracy_topics_invalid_and_measurements(self):
        rows = [row("a", token_count=4), row("b", prediction="B"),
                row("c", family="two", prediction=None),
                row("d", family="three", topic="hardware", latency_ms=6, token_count=8)]
        result = summarize(rows)
        self.assertEqual(result["count"], 4)
        self.assertEqual(result["family_count"], 3)
        self.assertEqual(result["correct_count"], 2)
        self.assertEqual(result["accuracy"], 0.5)
        self.assertAlmostEqual(result["macro_topic_accuracy"], (1 / 3 + 1) / 2)
        self.assertEqual(result["per_topic"]["os"]["count"], 3)
        self.assertEqual(result["per_topic"]["os"]["family_count"], 2)
        self.assertEqual(result["invalid_count"], 1)
        self.assertEqual(result["invalid_rate"], 0.25)
        self.assertEqual(result["mean_latency_ms"], 3)
        self.assertEqual(result["mean_token_count"], 6)
        self.assertEqual(result["token_count_observations"], 2)

    def test_invalid_predictions_stay_in_denominator(self):
        predictions = [None, "", " A", "A ", "a", "AB", "A because", "<script>", "B", "A"]
        result = summarize([row(str(index), prediction=prediction) for index, prediction in enumerate(predictions)])
        self.assertEqual(result["accuracy"], 0.1)
        self.assertEqual(result["invalid_count"], 8)
        self.assertEqual(result["invalid_rate"], 0.8)

    def test_empty_summary_is_undefined(self):
        result = summarize([])
        for field in ("accuracy", "macro_topic_accuracy", "invalid_rate", "accuracy_ci95",
                      "mean_latency_ms", "mean_token_count", "mode"):
            self.assertIsNone(result[field])
        self.assertEqual(result["count"], 0)
        self.assertEqual(result["per_topic"], {})
        self.assertEqual(result["bootstrap"]["resamples"], 0)

    def test_one_family_warns_about_degenerate_interval(self):
        result = summarize([row("a"), row("b", prediction="B")])
        self.assertEqual(result["accuracy_ci95"], [0.5, 0.5])
        self.assertTrue(any("One family" in warning for warning in result["bootstrap"]["warnings"]))

    def test_bootstrap_uses_whole_families_with_row_weighting(self):
        rows = [row(f"a{index}", family="a") for index in range(8)]
        rows += [row("b0", family="b", prediction="B"),
                 row("c0", family="c"), row("c1", family="c", prediction="B")]
        # Independent explicit family expansion, including unequal family sizes.
        family_scores = [[1] * 8, [0], [1, 0]]
        rng = random.Random(metrics.BOOTSTRAP_SEED)
        samples = []
        for _ in range(113):
            sampled_rows = []
            for _ in family_scores:
                sampled_rows.extend(family_scores[rng.randrange(3)])
            samples.append(sum(sampled_rows) / len(sampled_rows))
        samples.sort()
        def quantile(probability):
            position = (len(samples) - 1) * probability
            low = math.floor(position)
            high = math.ceil(position)
            return samples[low] + (samples[high] - samples[low]) * (position - low)
        with patch.object(metrics, "BOOTSTRAP_RESAMPLES", 113):
            result = summarize(rows)
        self.assertAlmostEqual(result["accuracy"], 9 / 11)
        self.assertEqual(result["bootstrap"]["unit"], "family_id")
        self.assertAlmostEqual(result["accuracy_ci95"][0], quantile(0.025))
        self.assertAlmostEqual(result["accuracy_ci95"][1], quantile(0.975))

    def test_order_determinism_and_global_random_state(self):
        rows = [row("b", family="b"), row("a", family="a", prediction="C")]
        before = random.getstate()
        first = summarize(iter(rows))
        second = summarize(reversed(rows))
        self.assertEqual(first, second)
        self.assertEqual(before, random.getstate())

    def test_finite_and_numeric_validation(self):
        bad_fields = [
            {"latency_ms": float("nan")}, {"latency_ms": float("inf")},
            {"latency_ms": -1}, {"latency_ms": True}, {"latency_ms": "1"},
            {"latency_ms": 10 ** 400}, {"token_count": -1}, {"token_count": 1.5},
            {"token_count": True}, {"token_count": float("inf")},
            {"option_scores": dict(A=0, B=0, C=0, D=float("nan"))},
            {"option_scores": dict(A=0, B=0, C=0)},
            {"option_scores": dict(A=True, B=0, C=0, D=0)},
            {"metadata": {"nested": [float("inf")] }},
        ]
        for changes in bad_fields:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                summarize([row(**changes)])
        maximum = float.fromhex("0x1.fffffffffffffp+1023")
        for count in (2, 3, 7):
            result = summarize([row(str(index), latency_ms=maximum) for index in range(count)])
            self.assertEqual(result["mean_latency_ms"], maximum)
        self.assertEqual(summarize([row(latency_ms=0, token_count=0)])["mean_latency_ms"], 0)

    def test_valid_optional_fields_and_no_mutation(self):
        rows = [row(output="A", correct=True, option_scores=dict(A=-1.0, B=-2, C=-3, D=-4),
                    metadata={"value": [1, None, True]}, token_count=None)]
        original = copy.deepcopy(rows)
        self.assertEqual(summarize(rows)["accuracy"], 1.0)
        self.assertEqual(rows, original)

    def test_schema_and_duplicate_validation(self):
        for field in metrics.REQUIRED_FIELDS:
            missing = row()
            del missing[field]
            with self.subTest(missing=field), self.assertRaisesRegex(ValueError, "missing required"):
                summarize([missing])
        for changes in ({"id": " "}, {"id": 1}, {"family_id": None}, {"topic": ""},
                        {"mode": ""}, {"answer": "E"}, {"prediction": 1},
                        {"output": []}, {"correct": False}, {"correct": 1}):
            invalid = row()
            invalid.update(changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                summarize([invalid])
        for invalid_rows in (None, "rows", {}, [None], [row(), row()]):
            with self.subTest(rows=invalid_rows), self.assertRaises(ValueError):
                summarize(invalid_rows)
        with self.assertRaisesRegex(ValueError, "one mode"):
            summarize([row("a"), row("b", mode="adapter")])

    def test_paired_direction_counts_and_invalid(self):
        left = [row("a", family="one"), row("b", family="one", prediction="B"),
                row("c", family="two", prediction="B"), row("d", family="two")]
        right = [dict(item, mode="adapter") for item in left]
        right[0]["prediction"] = None
        right[1]["prediction"] = "A"
        right[2]["prediction"] = "A"
        result = compare(left, reversed(right))
        self.assertEqual(result["paired_count"], 4)
        self.assertEqual(result["family_count"], 2)
        self.assertEqual(result["accuracy_a"], 0.5)
        self.assertEqual(result["accuracy_b"], 0.75)
        self.assertEqual(result["accuracy_delta"], 0.25)
        self.assertEqual(result["improved_count"], 2)
        self.assertEqual(result["regressed_count"], 1)
        self.assertEqual(result["both_correct_count"], 1)
        self.assertEqual(result["both_wrong_count"], 0)
        self.assertEqual(result["invalid_count_b"], 1)
        self.assertEqual(result["delta_ci95"], [0, 0.5])
        reverse = compare(right, left)
        self.assertEqual(reverse["accuracy_delta"], -0.25)
        self.assertEqual(reverse["delta_ci95"], [-0.5, 0])

    def test_identical_paired_outputs_have_zero_uncertainty_in_delta(self):
        left = [row(str(index), family=str(index), prediction="A" if index % 2 else "B") for index in range(8)]
        right = [dict(item, mode="adapter") for item in left]
        result = compare(left, right)
        self.assertEqual(result["delta_ci95"], [0, 0])
        self.assertEqual(result["accuracy_delta"], 0)
        self.assertNotEqual(summarize(left)["accuracy_ci95"], [0.5, 0.5])

    def test_paired_bootstrap_preserves_unequal_family_sizes(self):
        left = [row(f"a{index}", family="a", prediction="B") for index in range(8)]
        left += [row("b0", family="b"), row("c0", family="c"),
                 row("c1", family="c", prediction="B")]
        right = [dict(item, mode="adapter", prediction="A" if item["family_id"] == "a" else "B") for item in left]
        # Explicitly expand each sampled family into paired row differences.
        differences = [[1] * 8, [-1], [-1, 0]]
        rng = random.Random(metrics.BOOTSTRAP_SEED)
        samples = []
        for _ in range(127):
            drawn = []
            for _ in differences:
                drawn.extend(differences[rng.randrange(len(differences))])
            samples.append(sum(drawn) / len(drawn))
        samples.sort()
        expected = []
        for probability in (0.025, 0.975):
            position = (len(samples) - 1) * probability
            low, high = math.floor(position), math.ceil(position)
            expected.append(samples[low] + (samples[high] - samples[low]) * (position - low))
        with patch.object(metrics, "BOOTSTRAP_RESAMPLES", 127):
            result = compare(left, right)
        self.assertAlmostEqual(result["accuracy_delta"], 6 / 11)
        for actual, wanted in zip(result["delta_ci95"], expected):
            self.assertAlmostEqual(actual, wanted)

    def test_paired_comparison_rejects_any_alignment_difference(self):
        left = [row()]
        for field, value in (("id", "other"), ("family_id", "other"), ("topic", "other"), ("answer", "B")):
            right = [dict(left[0], mode="adapter", **{field: value})]
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "identical ids|mismatch"):
                compare(left, right)
        for right in ([], [row(), row()], [row(), row("extra")]):
            with self.subTest(right=right), self.assertRaises(ValueError):
                compare(left, right)
        with self.assertRaisesRegex(ValueError, "nonempty"):
            compare([], [])
        with self.assertRaises(ValueError):
            compare([row(), row()], left)


if __name__ == "__main__":
    unittest.main()
