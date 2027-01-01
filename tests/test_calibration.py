"""Standard-library calibration, refusal and frozen evaluation regression tests."""

import copy
import hashlib
import importlib.util
import json
import math
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from minimind_lab import calibration as cal

IDENTITY = {"model": "qkvo-r8", "base_sha256": "a" * 64,
            "adapter_sha256": "b" * 64, "adapter_metadata_sha256": "c" * 64,
            "dtype": "bfloat16"}
ROOT = Path(__file__).resolve().parents[1]


def make_row(index, *, split="validation", family=None, answer="A", scores=None):
    scores = dict(scores or {"A": 2.0, "B": 0.0, "C": -1.0, "D": -2.0})
    return {"id": f"{split}-{index}", "family_id": family or f"{split}-family-{index}",
            "topic": "topic", "mode": "qkvo-r8-likelihood",
            "answer": answer, "prediction": max(cal.OPTIONS, key=scores.__getitem__),
            "option_scores": scores, "split": split, "question": "Which option?",
            "choices": {key: f"choice {key}" for key in cal.OPTIONS}}


def fit(rows=None):
    return cal.fit_calibration(rows if rows is not None else [make_row(i) for i in range(8)],
                               model_identity=IDENTITY)


class ProbabilityTests(unittest.TestCase):
    def test_uniform_and_translation_invariance(self):
        self.assertEqual(cal.probabilities(dict.fromkeys(cal.OPTIONS, 1e308)),
                         dict.fromkeys(cal.OPTIONS, 0.25))
        scores = {"A": 5, "B": 3, "C": -2, "D": 0}
        for key, value in cal.probabilities(scores, 2).items():
            self.assertAlmostEqual(value, cal.probabilities({k: v + 10000 for k, v in scores.items()}, 2)[key])

    def test_extreme_finite_scores_are_stable(self):
        cases = [
            {"A": 10000.0, "B": -10000.0, "C": 0.0, "D": -1000.0},
            {"A": sys.float_info.max, "B": -sys.float_info.max, "C": 0.0, "D": 1.0},
            {"A": -sys.float_info.max, "B": -sys.float_info.max, "C": -sys.float_info.max, "D": -sys.float_info.max},
        ]
        for scores in cases:
            for temperature in (*cal.TEMPERATURE_GRID, sys.float_info.min):
                with self.subTest(scores=scores, temperature=temperature):
                    p = cal.probabilities(scores, temperature)
                    self.assertAlmostEqual(math.fsum(p.values()), 1.0)
                    self.assertTrue(all(math.isfinite(v) and 0 <= v <= 1 for v in p.values()))

    def test_argmax_and_alphabetical_ties_preserved(self):
        for scores in ({"D": 2, "C": 2, "B": 2, "A": 2},
                       {"D": 2, "C": 3, "B": 3, "A": 0}):
            original = max(cal.OPTIONS, key=scores.__getitem__)
            for temperature in cal.TEMPERATURE_GRID:
                p = cal.probabilities(scores, temperature)
                self.assertEqual(max(cal.OPTIONS, key=p.__getitem__), original)

    def test_invalid_scores_and_temperature(self):
        bad_scores = [None, [], {}, {"A": 1}, dict.fromkeys("ABCDE", 0)]
        for value in (None, True, "1", float("nan"), float("inf"), -float("inf"), 10 ** 500):
            bad_scores.append({"A": value, "B": 0, "C": 0, "D": 0})
        for scores in bad_scores:
            with self.subTest(scores=scores), self.assertRaises(ValueError):
                cal.probabilities(scores)
        for temperature in (0, -1, True, None, "1", float("nan"), float("inf")):
            with self.subTest(temperature=temperature), self.assertRaises(ValueError):
                cal.probabilities(dict.fromkeys(cal.OPTIONS, 0), temperature)


class FitAndRefusalTests(unittest.TestCase):
    def test_fixed_log_grid_and_minimum_nll(self):
        self.assertEqual(len(cal.TEMPERATURE_GRID), 121)
        self.assertEqual((cal.TEMPERATURE_GRID[0], cal.TEMPERATURE_GRID[-1]), (0.25, 8.0))
        gaps = [math.log(b) - math.log(a) for a, b in zip(cal.TEMPERATURE_GRID, cal.TEMPERATURE_GRID[1:])]
        self.assertTrue(all(abs(gap - math.log(32) / 120) < 1e-14 for gap in gaps))
        rows = [make_row(i, answer="A" if i < 6 else "B") for i in range(10)]
        artifact = fit(rows)
        evaluated = artifact["fit"]["temperature_evaluations"]
        for item in evaluated:
            t = item["temperature"]
            losses = []
            for row in rows:
                scores = row["option_scores"]
                high = max(scores.values())
                losses.append(math.log(math.fsum(math.exp((s - high) / t) for s in scores.values()))
                              + (high - scores[row["answer"]]) / t)
            self.assertAlmostEqual(item["nll"], math.fsum(losses) / len(rows), places=14)
        self.assertEqual(artifact["temperature"], min(evaluated, key=lambda item: (item["nll"], item["temperature"]))["temperature"])

    def test_exact_fit_ties_choose_smallest_temperature(self):
        artifact = fit([make_row(i, scores=dict.fromkeys(cal.OPTIONS, 0)) for i in range(8)])
        self.assertEqual(artifact["temperature"], 0.25)
        self.assertEqual(artifact["threshold"], 0.0)

    def test_highest_coverage_then_smallest_threshold(self):
        rows = [make_row(i, scores={"A": 4, "B": 0, "C": 0, "D": 0}) for i in range(8)]
        rows += [make_row(i, answer="B", scores={"A": 0.1, "B": 0, "C": 0, "D": 0}) for i in range(8, 12)]
        artifact = fit(rows)
        selected = artifact["refusal"]["selected_validation"]
        self.assertEqual(selected["accepted_count"], 8)
        self.assertEqual(selected["accepted_family_count"], 8)
        self.assertEqual(selected["accuracy"], 1.0)
        eligible = [x for x in artifact["refusal"]["threshold_evaluations"] if x["qualifies"]]
        self.assertEqual(selected, min(eligible, key=lambda x: (-x["accepted_count"], x["threshold"])))
        self.assertIsNone(artifact["refusal"]["threshold_evaluations"][-1]["threshold"])
        self.assertGreater(artifact["threshold"], 0)

    def test_exact_point_eight_qualifies_and_all_accept_tie_is_zero(self):
        rows = [make_row(i, answer="A" if i < 8 else "B") for i in range(10)]
        artifact = fit(rows)
        self.assertEqual(artifact["threshold"], 0.0)
        self.assertEqual(artifact["refusal"]["selected_validation"]["accuracy"], 0.8)

    def test_family_count_is_not_variant_count(self):
        rows = [make_row(i, family=f"family-{i % 7}") for i in range(28)]
        artifact = fit(rows)
        self.assertIsNone(artifact["threshold"])
        self.assertTrue(all(not x["qualifies"] for x in artifact["refusal"]["threshold_evaluations"]))

    def test_no_qualifying_accuracy_refuses_all_and_null_selective_rates(self):
        artifact = fit([make_row(i, answer="B") for i in range(12)])
        self.assertIsNone(artifact["threshold"])
        result = cal.evaluate_calibration([make_row(i, split="test") for i in range(10)], artifact)
        self.assertEqual(result["refusal"]["accepted_count"], 0)
        self.assertEqual(result["refusal"]["coverage"], 0)
        self.assertIsNone(result["refusal"]["accuracy"])
        self.assertIsNone(result["refusal"]["risk"])
        self.assertTrue(all(not row["should_answer"] for row in result["decisions"]))

    def test_confidence_comparison_is_inclusive(self):
        scores = make_row(0)["option_scores"]
        confidence = max(cal.probabilities(scores).values())
        policy = cal.CalibrationPolicy(**IDENTITY, temperature=1, threshold=confidence)
        self.assertTrue(policy.should_answer(scores))
        stricter = cal.CalibrationPolicy(**IDENTITY, temperature=1, threshold=math.nextafter(confidence, 1))
        self.assertFalse(stricter.should_answer(scores))

    def test_determinism_permutation_and_no_input_mutation(self):
        rows = [make_row(i, answer="B" if i % 3 == 0 else "A") for i in range(12)]
        original = copy.deepcopy(rows)
        first = fit(rows)
        self.assertEqual(rows, original)
        random.Random(123).shuffle(rows)
        for row in rows:
            row["option_scores"] = dict(reversed(list(row["option_scores"].items())))
        self.assertEqual(first, fit(rows))
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(fit(rows), sort_keys=True))

    def test_validation_labels_are_used_only_during_fit(self):
        good = fit([make_row(i) for i in range(8)])
        bad = fit([make_row(i, answer="B") for i in range(8)])
        self.assertEqual(good["threshold"], 0)
        self.assertIsNone(bad["threshold"])
        self.assertNotEqual(good["temperature"], bad["temperature"])


class EvaluationTests(unittest.TestCase):
    def test_test_labels_change_metrics_but_never_fit_or_decisions(self):
        artifact = fit()
        before = copy.deepcopy(artifact)
        test = [make_row(i, split="test") for i in range(8)]
        changed = copy.deepcopy(test)
        for row in changed:
            row["answer"] = "B"
        with patch.object(cal, "fit_calibration", side_effect=AssertionError("unexpected refit")):
            first = cal.evaluate_calibration(test, artifact)
            second = cal.evaluate_calibration(changed, artifact)
        self.assertEqual(artifact, before)
        self.assertEqual(first["decisions"], second["decisions"])
        self.assertEqual(first["threshold"], second["threshold"])
        self.assertEqual(first["temperature"], second["temperature"])
        self.assertNotEqual(first["raw"]["accuracy"], second["raw"]["accuracy"])
        self.assertTrue(all("answer" not in row for row in first["decisions"]))

    def test_uniform_nll_four_class_brier_and_ece(self):
        uniform = dict.fromkeys(cal.OPTIONS, 0)
        artifact = fit([make_row(i, scores=uniform) for i in range(8)])
        result = cal.evaluate_calibration([make_row(0, split="test", scores=uniform)], artifact)
        for key in ("raw", "calibrated"):
            metrics = result[key]
            self.assertAlmostEqual(metrics["nll"], math.log(4))
            self.assertAlmostEqual(metrics["brier"], 0.75)
            self.assertAlmostEqual(metrics["ece"], 0.75)
            self.assertEqual(len(metrics["ece_bins"]), 10)
            self.assertEqual(metrics["ece_bins"][2]["count"], 1)
            self.assertIsNone(metrics["ece_bins"][0]["accuracy"])

    def test_nll_no_clipping_when_probability_underflows(self):
        test = make_row(0, split="test", answer="B",
                        scores={"A": 1000, "B": -1000, "C": -1000, "D": -1000})
        result = cal.evaluate_calibration([test], fit())
        self.assertEqual(result["raw"]["nll"], 2000)
        self.assertEqual(result["calibrated"]["nll"], 8000)
        self.assertEqual(result["raw"]["ece_bins"][9]["count"], 1)
        self.assertEqual(result["raw"]["brier"], 2)
        self.assertTrue(result["accuracy_unchanged"])
        self.assertEqual(result["raw"]["accuracy"], result["calibrated"]["accuracy"])

    def test_ece_equal_width_boundary_and_row_weighting(self):
        rows = [make_row(0, split="test", scores={"A": 0, "B": 0, "C": -10000, "D": -10000}),
                make_row(1, split="test", answer="B",
                         scores={"A": 10000, "B": 0, "C": 0, "D": 0})]
        metrics = cal.evaluate_calibration(rows, fit())["raw"]
        self.assertEqual(metrics["ece_bins"][5]["count"], 1)
        self.assertEqual(metrics["ece_bins"][9]["count"], 1)
        self.assertEqual(metrics["ece"], 0.75)

    def test_unrepresentable_nll_is_explicit_error(self):
        row = make_row(0, split="test", answer="B",
                       scores={"A": 1e308, "B": -1e308, "C": 0, "D": 0})
        with self.assertRaisesRegex(ValueError, "finite float range"):
            cal.evaluate_calibration([row], fit())

    def test_empty_evaluation_has_null_rates_and_empty_fit_is_invalid(self):
        with self.assertRaises(ValueError):
            fit([])
        result = cal.evaluate_calibration([], fit())
        self.assertEqual(result["count"], 0)
        for key in ("raw", "calibrated"):
            for field in ("nll", "brier", "ece", "accuracy"):
                self.assertIsNone(result[key][field])
        self.assertIsNone(result["refusal"]["coverage"])
        self.assertIsNone(result["refusal"]["accuracy"])
        self.assertIsNone(result["refusal"]["risk"])

    def test_split_id_and_family_overlap_rejected(self):
        artifact = fit()
        for field, value in (("id", "validation-0"), ("family_id", "validation-family-0")):
            row = make_row(0, split="test")
            row[field] = value
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "overlap"):
                cal.evaluate_calibration([row], artifact)

    def test_test_order_deterministic(self):
        artifact = fit()
        rows = [make_row(i, split="test") for i in range(9)]
        first = cal.evaluate_calibration(rows, artifact)
        self.assertEqual(first, cal.evaluate_calibration(reversed(rows), artifact))


class ValidationAndArtifactTests(unittest.TestCase):
    def test_invalid_rows(self):
        invalid = [
            ("id", ""), ("id", " padded"), ("id", 1),
            ("family_id", None), ("family_id", " "), ("family_id", []),
            ("answer", "E"), ("answer", []), ("answer", "a"),
            ("prediction", "B"), ("prediction", None), ("prediction", "AB"),
            ("option_scores", {"A": 0}), ("mode", "base-likelihood"),
            ("split", "test"), ("correct", False), ("correct", 1),
            ("latency_ms", -1), ("latency_ms", True), ("token_count", True),
            ("prompt_tokens", -1), ("topic", ""), ("choices", []),
            ("choices", dict.fromkeys(cal.OPTIONS, "")), ("question", None),
            ("metadata", {"nested": [float("nan")]}),
        ]
        for field, value in invalid:
            row = make_row(0)
            row[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                fit([row])
        for field in ("id", "family_id", "answer", "prediction", "mode", "option_scores"):
            row = make_row(0)
            del row[field]
            with self.subTest(missing=field), self.assertRaises(ValueError):
                fit([row])
        for rows in (None, "text", {}, [None], [1]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                fit(rows) if rows is not None else cal.fit_calibration(None, model_identity=IDENTITY)

    def test_duplicate_ids_in_each_split(self):
        with self.assertRaisesRegex(ValueError, "duplicate id"):
            fit([make_row(0), make_row(0)])
        with self.assertRaisesRegex(ValueError, "duplicate id"):
            cal.evaluate_calibration([make_row(0, split="test")] * 2, fit())

    def test_wrong_score_tie_prediction_rejected(self):
        row = make_row(0, scores=dict.fromkeys(cal.OPTIONS, 0))
        row["prediction"] = "B"
        with self.assertRaisesRegex(ValueError, "tie order"):
            fit([row])

    def test_invalid_model_identity(self):
        for field, value in (("model", "base"), ("base_sha256", "abc"),
                             ("adapter_sha256", "B" * 64), ("dtype", "int8"),
                             ("adapter_metadata_sha256", None),
                             ("adapter_metadata_sha256", "x" * 64),
                             ("adapter_metadata_sha256", "C" * 64),
                             ("adapter_metadata_sha256", "c" * 63)):
            identity = dict(IDENTITY, **{field: value})
            with self.subTest(field=field), self.assertRaises(ValueError):
                cal.fit_calibration([make_row(0)], model_identity=identity)

    def test_sidecar_identity_is_required_by_fit_policy_load_and_evaluation(self):
        missing = dict(IDENTITY)
        del missing["adapter_metadata_sha256"]
        with self.assertRaisesRegex(ValueError, "adapter_metadata_sha256"):
            cal.fit_calibration([make_row(0)], model_identity=missing)
        with self.assertRaises(TypeError):
            cal.CalibrationPolicy(**missing, temperature=1, threshold=None)
        for value in (None, "", "invalid", True, "D" * 64):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "adapter_metadata_sha256"):
                cal.CalibrationPolicy(**dict(IDENTITY, adapter_metadata_sha256=value),
                                      temperature=1, threshold=None)
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "calibration.json"
            for value in (None, "invalid", "D" * 64, False):
                artifact = fit()
                if value is None:
                    del artifact["adapter_metadata_sha256"]
                else:
                    artifact["adapter_metadata_sha256"] = value
                path.write_text(json.dumps(artifact), encoding="utf-8")
                with self.subTest(value=value), self.assertRaisesRegex(ValueError, "adapter_metadata_sha256"):
                    cal.load_calibration(path)
                with self.subTest(value=value), self.assertRaisesRegex(ValueError, "adapter_metadata_sha256"):
                    cal.evaluate_calibration([], artifact)

    def test_evaluation_carries_complete_identity_and_sidecar_does_not_change_fit(self):
        artifact = fit()
        result = cal.evaluate_calibration([], artifact)
        for key, value in IDENTITY.items():
            self.assertEqual(result[key], value)
        other = dict(IDENTITY, adapter_metadata_sha256="d" * 64)
        changed = cal.fit_calibration([make_row(i) for i in range(8)], model_identity=other)
        self.assertNotEqual(changed["adapter_metadata_sha256"], artifact["adapter_metadata_sha256"])
        artifact["adapter_metadata_sha256"] = other["adapter_metadata_sha256"]
        self.assertEqual(artifact, changed)

    def test_tampered_sidecar_identity_disagrees_with_provenance(self):
        artifact = fit()
        source = "experiments/local-3060-v1/training/qkvo-r8/adapter.json"
        artifact["provenance"]["input_sha256"] = {source: IDENTITY["adapter_metadata_sha256"]}
        artifact["adapter_metadata_sha256"] = "d" * 64
        with self.assertRaisesRegex(ValueError, "sidecar provenance"):
            cal.evaluate_calibration([], artifact)
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "calibration.json"
            path.write_text(json.dumps(artifact), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "sidecar provenance"):
                cal.load_calibration(path)

    def test_roundtrip_service_api_without_labels(self):
        artifact = fit()
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "calibration.json"
            path.write_text(json.dumps(artifact, allow_nan=False), encoding="utf-8")
            policy = cal.load_calibration(path)
            for key, value in IDENTITY.items():
                self.assertEqual(getattr(policy, key), value)
            self.assertEqual(policy.scope, cal.SCOPE)
            scores = make_row(0)["option_scores"]
            self.assertEqual(policy.probabilities(scores), cal.probabilities(scores, artifact["temperature"]))
            self.assertTrue(policy.should_answer(scores))
            with self.assertRaises(TypeError):
                policy.should_answer(scores, answer="A")
            with self.assertRaises(AttributeError):
                policy.threshold = 0.9

    def test_invalid_artifact(self):
        for field, value in (("schema_version", True), ("schema_version", 2),
                             ("temperature", 0), ("temperature", 0.3),
                             ("threshold", True), ("threshold", 2),
                             ("scope", "full_vocab"), ("fit", {}), ("refusal", {})):
            artifact = fit()
            artifact[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                cal.evaluate_calibration([], artifact)
        artifact = fit()
        artifact["fit"]["ids"].append(artifact["fit"]["ids"][0])
        with self.assertRaises(ValueError):
            cal.evaluate_calibration([], artifact)

    def test_artifact_selection_tables_reject_inconsistent_or_missing_values(self):
        mutations = [
            lambda a: a["fit"]["temperature_evaluations"].pop(),
            lambda a: a["fit"]["temperature_evaluations"][0].update(nll=-1),
            lambda a: a.update(temperature=8.0),
            lambda a: a["refusal"]["threshold_evaluations"][0].update(accuracy=0.9),
            lambda a: a["refusal"]["threshold_evaluations"][0].update(accepted_family_count=[]),
            lambda a: a["refusal"]["threshold_evaluations"][0].update(accepted_count=True),
            lambda a: a["refusal"]["threshold_evaluations"][0].update(qualifies=False),
            lambda a: a["refusal"].update(selected_validation=None),
            lambda a: a["refusal"].update(threshold_evaluations=[]),
        ]
        for mutate in mutations:
            artifact = fit()
            mutate(artifact)
            with self.subTest(mutation=mutate), self.assertRaises(ValueError):
                cal.evaluate_calibration([], artifact)

    def test_null_threshold_still_validates_inference_scores(self):
        policy = cal.CalibrationPolicy(**IDENTITY, temperature=1, threshold=None)
        self.assertFalse(policy.should_answer(make_row(0)["option_scores"]))
        with self.assertRaises(ValueError):
            policy.should_answer({"A": float("nan"), "B": 0, "C": 0, "D": 0})

    def test_strict_json_input_rejects_duplicate_keys_nonfinite_and_blanks(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "input.jsonl"
            for content in ('{"x":1,"x":2}\n', '{"x":NaN}\n', '{"x":1e999}\n', '\n', '[]\n'):
                path.write_text(content, encoding="utf-8")
                with self.subTest(content=content), self.assertRaises(ValueError):
                    cal.read_jsonl(path)
            path.write_text("", encoding="utf-8")
            self.assertEqual(cal.load_rows(path, split="validation"), [])
            path.write_text('{"x":1,"x":2}', encoding="utf-8")
            with self.assertRaises(ValueError):
                cal.read_json(path)


class ScriptTests(unittest.TestCase):
    @staticmethod
    def script():
        spec = importlib.util.spec_from_file_location("evaluate_calibration_tested", ROOT / "scripts/evaluate_calibration.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    @staticmethod
    def fixture(root):
        def write(path, content):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
        history = root / "experiments/local-3060-v1"
        for split, count in (("validation", 8), ("test", 3)):
            rows = [make_row(i, split=split) for i in range(count)]
            data = [{k: v for k, v in row.items() if k not in ("prediction", "option_scores", "mode")} for row in rows]
            dataset = root / f"data/{split}.jsonl"
            write(dataset, "".join(json.dumps(row) + "\n" for row in data))
            write(history / f"{split}/qkvo-r8-likelihood.jsonl", "".join(json.dumps(row) + "\n" for row in rows))
            metadata = {"name": cal.MODEL, "split": split,
                        "dataset_kind": "group_heldout_main",
                        "data_sha256": hashlib.sha256(dataset.read_bytes()).hexdigest(),
                        **{key: IDENTITY[key] for key in ("base_sha256", "adapter_sha256", "dtype")}}
            write(history / f"{split}/qkvo-r8-metadata.json", json.dumps(metadata))
        selection = {"selected": cal.MODEL, "test_used_for_selection": False,
                     "test_sha256": hashlib.sha256((root / "data/test.jsonl").read_bytes()).hexdigest(),
                     "candidates": {cal.MODEL: {"adapter_sha256": IDENTITY["adapter_sha256"]}}}
        write(history / "selection.json", json.dumps(selection))
        config = {"name": cal.MODEL, "dtype": IDENTITY["dtype"], "rank": 8,
                  "alpha": 16.0, "dropout": 0.0, "targets": ["q_proj", "k_proj", "v_proj", "o_proj"]}
        targets = [f"model.layers.0.self_attn.{name}" for name in config["targets"]]
        sidecar = {"config": config, "base_sha256": IDENTITY["base_sha256"],
                   "adapter_sha256": IDENTITY["adapter_sha256"], "targets": targets}
        write(history / "training/qkvo-r8/adapter.json", json.dumps(sidecar))
        training = {"schema_version": 1, "config": config,
                    "base_sha256": IDENTITY["base_sha256"], "target_modules": targets}
        write(history / "training/qkvo-r8/manifest.json", json.dumps(training))
        historical = {"schema_version": 1, "files": {name: hashlib.sha256((history / name).read_bytes()).hexdigest()
                      for name in ("training/qkvo-r8/adapter.json", "training/qkvo-r8/manifest.json",
                                   "selection.json", "validation/qkvo-r8-likelihood.jsonl",
                                   "validation/qkvo-r8-metadata.json", "test/qkvo-r8-likelihood.jsonl",
                                   "test/qkvo-r8-metadata.json")}}
        write(history / "artifact-manifest.json", json.dumps(historical))
        for path in ("minimind_lab/calibration.py", "scripts/evaluate_calibration.py", "tests/test_calibration.py"):
            write(root / path, "fixture source\n")
        return history

    def test_arbitrary_empty_output_freeze_before_test_and_reproduction(self):
        script = self.script()
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            history = self.fixture(root)
            output = root / "runs/calibration-reproduction"
            fitted = []
            original_fit, original_load = script.fit_calibration, script.load_rows
            def fitting(*args, **kwargs):
                result = original_fit(*args, **kwargs)
                fitted.append(True)
                return result
            def loading(path, *, split):
                if split == "test":
                    self.assertTrue(fitted, "test opened before validation fit")
                return original_load(path, split=split)
            with patch.object(script, "ROOT", root), patch.object(script, "HISTORY", history), \
                 patch.object(script, "fit_calibration", side_effect=fitting), \
                 patch.object(script, "load_rows", side_effect=loading):
                report = script.run_evaluation(output)
                self.assertEqual(len(fitted), 1)
                artifact = cal.read_json(output / "calibration.json")
                sidecar = history / "training/qkvo-r8/adapter.json"
                digest = hashlib.sha256(sidecar.read_bytes()).hexdigest()
                self.assertEqual(artifact["adapter_metadata_sha256"], digest)
                self.assertEqual(report["adapter_metadata_sha256"], digest)
                self.assertEqual(cal.load_calibration(output / "calibration.json").adapter_metadata_sha256, digest)
                for result in (artifact, report):
                    self.assertEqual(result["provenance"]["input_sha256"][sidecar.relative_to(root).as_posix()], digest)
                    for name in ("training/qkvo-r8/manifest.json", "artifact-manifest.json"):
                        source = history / name
                        self.assertEqual(result["provenance"]["input_sha256"][source.relative_to(root).as_posix()],
                                         hashlib.sha256(source.read_bytes()).hexdigest())
                self.assertFalse(artifact["provenance"]["test_labels_used"])
                self.assertTrue(all("test/" not in key and key != "data/test.jsonl"
                                    for key in artifact["provenance"]["input_sha256"]))
                self.assertEqual(cal.load_calibration(output / "calibration.json").model, cal.MODEL)
                self.assertEqual(report["provenance"]["artifact_sha256"],
                                 hashlib.sha256((output / "calibration.json").read_bytes()).hexdigest())
                with self.assertRaises(FileExistsError):
                    script.run_evaluation(output)
                second = root / "anywhere-else"
                second.mkdir()
                script.run_evaluation(second)
                for name in ("calibration.json", "report.json", "report.md"):
                    self.assertEqual((output / name).read_bytes(), (second / name).read_bytes())

    def test_mismatched_model_identity_is_rejected_without_output(self):
        script = self.script()
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            history = self.fixture(root)
            path = history / "test/qkvo-r8-metadata.json"
            metadata = json.loads(path.read_text(encoding="utf-8"))
            metadata["adapter_sha256"] = "c" * 64
            path.write_text(json.dumps(metadata), encoding="utf-8")
            output = root / "runs/output"
            with patch.object(script, "ROOT", root), patch.object(script, "HISTORY", history):
                with self.assertRaisesRegex(ValueError, "SHA256 disagrees with test/qkvo-r8-metadata.json"):
                    script.run_evaluation(output)
            self.assertFalse(output.exists())

    @staticmethod
    def restamp_fixture(history, path):
        manifest_path = history / "artifact-manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["files"][path.relative_to(history).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    def test_sidecar_and_training_manifest_tampering_rejected_before_fit(self):
        script = self.script()
        for name in ("training/qkvo-r8/adapter.json", "training/qkvo-r8/manifest.json"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as scratch:
                root = Path(scratch)
                history = self.fixture(root)
                path = history / name
                value = json.loads(path.read_text(encoding="utf-8"))
                value["config"]["alpha"] = 32.0
                path.write_text(json.dumps(value), encoding="utf-8")
                output = root / "runs/output"
                with patch.object(script, "ROOT", root), patch.object(script, "HISTORY", history), \
                     patch.object(script, "fit_calibration", side_effect=AssertionError("unexpected fit")):
                    with self.assertRaisesRegex(ValueError, "historical artifact manifest SHA256"):
                        script.run_evaluation(output)
                self.assertFalse(output.exists())

    def test_sidecar_semantics_match_historical_predictions_and_training_manifest(self):
        script = self.script()
        cases = [
            ("adapter.json", "base_sha256", "d" * 64, "base_sha256"),
            ("adapter.json", "adapter_sha256", "d" * 64, "adapter_sha256"),
            ("adapter.json", "config.alpha", 32.0, "config"),
            ("adapter.json", "config.rank", 4, "config"),
            ("adapter.json", "config.targets", ["q_proj"], "config"),
            ("adapter.json", "config.dtype", "float32", "config"),
            ("adapter.json", "config.name", "qo-r8", "config"),
            ("adapter.json", "config", None, "config"),
            ("adapter.json", "targets", [], "targets"),
            ("manifest.json", "base_sha256", "d" * 64, "base_sha256"),
            ("manifest.json", "config.alpha", 32.0, "config"),
        ]
        for name, field, value, message in cases:
            with self.subTest(name=name, field=field), tempfile.TemporaryDirectory() as scratch:
                root = Path(scratch)
                history = self.fixture(root)
                path = history / f"training/qkvo-r8/{name}"
                metadata = json.loads(path.read_text(encoding="utf-8"))
                if field.startswith("config."):
                    metadata["config"][field.split(".")[1]] = value
                else:
                    metadata[field] = value
                path.write_text(json.dumps(metadata), encoding="utf-8")
                self.restamp_fixture(history, path)
                output = root / "runs/output"
                with patch.object(script, "ROOT", root), patch.object(script, "HISTORY", history), \
                     patch.object(script, "fit_calibration", side_effect=AssertionError("unexpected fit")):
                    with self.assertRaisesRegex(ValueError, message):
                        script.run_evaluation(output)
                self.assertFalse(output.exists())

    def test_missing_sidecar_digest_in_historical_manifest_is_rejected(self):
        script = self.script()
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            history = self.fixture(root)
            path = history / "artifact-manifest.json"
            manifest = json.loads(path.read_text(encoding="utf-8"))
            del manifest["files"]["training/qkvo-r8/adapter.json"]
            path.write_text(json.dumps(manifest), encoding="utf-8")
            with patch.object(script, "ROOT", root), patch.object(script, "HISTORY", history):
                with self.assertRaisesRegex(ValueError, "historical artifact manifest SHA256"):
                    script.run_evaluation(root / "runs/output")

    def test_sidecar_changed_after_fit_prevents_output(self):
        script = self.script()
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            history = self.fixture(root)
            path = history / "training/qkvo-r8/adapter.json"
            original_evaluate = script.evaluate_calibration
            def evaluating(*args, **kwargs):
                result = original_evaluate(*args, **kwargs)
                path.write_bytes(path.read_bytes() + b"\n")
                return result
            output = root / "runs/output"
            with patch.object(script, "ROOT", root), patch.object(script, "HISTORY", history), \
                 patch.object(script, "evaluate_calibration", side_effect=evaluating):
                with self.assertRaisesRegex(RuntimeError, "source or historical data changed"):
                    script.run_evaluation(output)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
