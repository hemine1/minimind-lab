"""Offline regression fixtures with recomputed artifact checksums.

Run with python -B -m unittest discover -s tests -p test_optimization_verification.py -v.
All writes use temporary directories. Inference and model loading are never run.
The main fixture mocks only calibration replay, using real calibration fits for
its expected files. A separate test exercises the real run_evaluation interface.
"""
from contextlib import contextmanager
from copy import copy, deepcopy
import hashlib
import io
import json
import math
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from minimind_lab import calibration
from scripts import benchmark_inference, evaluate_calibration
from scripts import verify_optimization as verifier


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


def dump_rows(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
                    encoding="utf-8", newline="\n")


class OptimizationFixture:
    def __init__(self, directory):
        self.root = Path(directory).resolve()
        self.snapshot = self.root / "experiments/optimization-v2"
        self.history = self.root / verifier.HISTORY
        self.base = "b" * 64
        self.adapter = "a" * 64
        for name in set(verifier.SOURCES) | set(verifier.CALIBRATION_SOURCES):
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((verifier.ROOT / name).read_bytes())
        config = {"version": 2, "selected_model": "qkvo-r8", "weights_modified": False,
                  "training_performed": False, "inference": verifier.INFERENCE_CONFIG,
                  "calibration": verifier.CALIBRATION_CONFIG}
        dump(self.root / "configs/optimization-v2.json", config)
        self.datasets = {}
        for split, count in verifier.COUNTS.items():
            variants = 2 if split == "challenge" else 3
            data = []
            for index in range(count):
                family = f"{split}.{index // variants:03}"
                data.append({"id": f"{family}.v{index % variants + 1}", "family_id": family,
                    "topic": "paging", "question": f"Question {index}",
                    "choices": {key: f"Choice {key}" for key in "ABCD"}, "answer": "A",
                    "split": "test" if split == "challenge" else split})
            self.datasets[split] = data
            dump_rows(self.root / verifier.INPUTS[split], data)
        dump(self.root / "challenges/paging/manifest.json", {"token_counts": {"row_counts": {
            row["id"]: {"chat_prefix": 30} for row in self.datasets["challenge"]}}})
        self.selection = {"selected": "qkvo-r8", "test_used_for_selection": False,
            "criterion": "lowest validation answer+EOS token NLL",
            "test_sha256": verifier.sha256(self.root / verifier.INPUTS["test"]),
            "candidates": {name: {"adapter_sha256": digest, "epoch": 3, "validation_nll": nll}
                for name, digest, nll in (("qo-r4", "c" * 64, .3), ("qo-r8", "d" * 64, .2),
                                           ("qkvo-r8", self.adapter, .1))}}
        dump(self.history / "selection.json", self.selection)
        sidecar = verifier.read_json(verifier.ROOT / verifier.ADAPTER_METADATA)
        sidecar.update({"base_sha256": self.base, "adapter_sha256": self.adapter,
                        "epoch": 3, "validation_nll": .1})
        sidecar["data_hashes"].update({split: verifier.sha256(self.root / verifier.INPUTS[split])
                                        for split in ("validation", "test")})
        dump(self.root / verifier.ADAPTER_METADATA, sidecar)
        dump(self.root / verifier.TRAINING_MANIFEST, {"schema_version": 1,
            "base_sha256": self.base, "config": sidecar["config"], "target_modules": sidecar["targets"]})
        self.sidecar_hash = verifier.sha256(self.root / verifier.ADAPTER_METADATA)
        self.predictions = {}
        for model in verifier.MODELS:
            for split in ("validation", "test"):
                metadata = {"name": model, "split": split, "dataset_kind": "group_heldout_main",
                    "data_sha256": verifier.sha256(self.root / verifier.INPUTS[split]),
                    "base_sha256": self.base, "adapter_sha256": None if model == "base" else self.adapter,
                    "dtype": "bfloat16", "device": "cuda"}
                dump(self.history / split / f"{model}-metadata.json", metadata)
                predictions = [{**row, "mode": f"{model}-likelihood", "prediction": "A",
                    "option_scores": {"A": -.1, "B": -2.0, "C": -3.0, "D": -4.0},
                    "prompt_tokens": 30} for row in self.datasets[split]]
                self.predictions[(model, split)] = predictions
                dump_rows(self.history / split / f"{model}-likelihood.jsonl", predictions)
            self.make_benchmark(model)
        self.rehash_history()
        self.make_calibration()

    def bench(self, model="qkvo-r8"):
        return self.snapshot / "benchmarks" / model

    def rehash(self, model="qkvo-r8"):
        folder = self.bench(model)
        dump(folder / "artifact-manifest.json", {"files": {name: verifier.sha256(folder / name)
                                                           for name in verifier.BENCH_FILES}})

    def rehash_history(self):
        names = ["selection.json", "training/qkvo-r8/adapter.json", "training/qkvo-r8/manifest.json"]
        names += [f"{split}/{model}-{kind}.{extension}"
                  for split in ("validation", "test") for model in verifier.MODELS
                  for kind, extension in (("metadata", "json"), ("likelihood", "jsonl"))]
        dump(self.root / verifier.HISTORICAL_MANIFEST, {"schema_version": 1, "files": {
            name: verifier.sha256(self.history / name) for name in names}})

    def make_benchmark(self, model):
        equivalence, timings = [], []
        for split, data in self.datasets.items():
            for repetition in (range(3) if split == "validation" else (None,)):
                for index, source in enumerate(data):
                    result = {"option_scores": {"A": -.1, "B": -2.0, "C": -3.0, "D": -4.0},
                        "prediction": "A", "output": "A", "generation_prediction": "A",
                        "token_count": 2, "prompt_tokens": 30}
                    row = {"id": source["id"], "split": split, **benchmark_inference.check_pair(result, deepcopy(result))}
                    if repetition is not None:
                        row["repetition"] = repetition
                    equivalence.append(row)
                    if split != "validation":
                        continue
                    order = verifier.MODES if (index + repetition) % 2 == 0 else verifier.MODES[::-1]
                    for position, mode in enumerate(order):
                        fast = mode == "shared_prefill"
                        prefill, generation = (2.0 if fast else 4.0), 3.0 + index * .01
                        timings.append({"id": source["id"], "family_id": source["family_id"],
                            "repetition": repetition, "implementation": mode, "order": position,
                            "wall_ms": (10.0 if fast else 20.0) + index * .1 + repetition * .5,
                            "model_ms": prefill + generation, "prefill_ms": prefill,
                            "generation_ms": generation, "prompt_tokens": 30, "token_count": 2,
                            "peak_allocated_bytes": 1000 + index + (0 if fast else 100)})
        summaries = {}
        for mode in verifier.MODES:
            selected = [r for r in timings if r["implementation"] == mode]
            wall = [r["wall_ms"] for r in selected]
            summaries[mode] = {"count": len(selected), "wall_p50_ms": statistics.median(wall),
                "wall_p95_ms": benchmark_inference.percentile(wall, .95),
                "model_p50_ms": statistics.median(r["model_ms"] for r in selected),
                "serial_questions_per_second": len(selected) * 1000 / sum(wall),
                "peak_allocated_bytes": max(r["peak_allocated_bytes"] for r in selected)}
        summary = {"schema_version": 1, "weights_sha256": self.base,
            "adapter_sha256": self.adapter if model == "qkvo-r8" else None,
            "adapter_metadata_sha256": self.sidecar_hash if model == "qkvo-r8" else None,
            "device": "cuda:1", "dtype": "bfloat16",
            "environment": {"source_hashes": {**{name: verifier.sha256(self.root / name)
                for name in verifier.TOKENIZERS}, "minimind_lab/unrelated.py": "0" * 64}},
            "identity": {"captured_before_loading": True, "checked_after_loading": True,
                         "checked_after_benchmark": True, "source_data_model_and_sidecar_bound": True},
            "source_hashes": {name: verifier.sha256(self.root / name) for name in verifier.SOURCES},
            "input_hashes": {name: verifier.sha256(self.root / name) for name in verifier.INPUTS.values()},
            "protocol": deepcopy(verifier.PROTOCOL), "summaries": summaries,
            "wall_median_speedup": summaries["reference"]["wall_p50_ms"] / summaries["shared_prefill"]["wall_p50_ms"],
            "equivalence": {"pairs": 336, "all_equal": True, "max_score_error": 0.0}}
        folder = self.bench(model)
        dump(folder / "summary.json", summary)
        dump_rows(folder / "timings.jsonl", timings)
        dump_rows(folder / "equivalence.jsonl", equivalence)
        self.rehash(model)

    def make_calibration(self):
        identity = {"model": "qkvo-r8", "base_sha256": self.base, "adapter_sha256": self.adapter,
                    "adapter_metadata_sha256": self.sidecar_hash, "dtype": "bfloat16"}
        policy = calibration.fit_calibration(self.predictions[("qkvo-r8", "validation")], model_identity=identity)
        policy.update(identity)
        val_inputs = {verifier.ADAPTER_METADATA, verifier.TRAINING_MANIFEST, verifier.HISTORICAL_MANIFEST,
            f"{verifier.HISTORY}/selection.json",
            f"{verifier.HISTORY}/validation/qkvo-r8-likelihood.jsonl",
            f"{verifier.HISTORY}/validation/qkvo-r8-metadata.json", verifier.INPUTS["validation"]}
        test_inputs = {f"{verifier.HISTORY}/test/qkvo-r8-likelihood.jsonl",
                      f"{verifier.HISTORY}/test/qkvo-r8-metadata.json", verifier.INPUTS["test"]}
        sources = {name: verifier.sha256(self.root / name) for name in verifier.CALIBRATION_SOURCES}
        hashes = lambda names: {name: verifier.sha256(self.root / name) for name in names}
        policy["provenance"].update({"input_sha256": hashes(val_inputs), "source_sha256": sources,
                                     "test_labels_used": False, "fresh_model_execution": False})
        policy_bytes = evaluate_calibration._json(policy).encode("utf-8")
        report = calibration.evaluate_calibration(self.predictions[("qkvo-r8", "test")], policy)
        report["validation"] = {"count": policy["fit"]["count"],
            "family_count": policy["fit"]["family_count"], "refusal": policy["refusal"]["selected_validation"]}
        report["provenance"] = {"input_sha256": hashes(val_inputs | test_inputs), "source_sha256": sources,
            "artifact_sha256": hashlib.sha256(policy_bytes).hexdigest(), "selected_before_test": "qkvo-r8",
            "test_used_for_selection": False, "fresh_model_execution": False}
        self.replay_bytes = {"calibration.json": policy_bytes,
            "report.json": evaluate_calibration._json(report).encode("utf-8"),
            "report.md": evaluate_calibration._markdown(report, policy).encode("utf-8")}
        folder = self.snapshot / "calibration"
        folder.mkdir(parents=True, exist_ok=True)
        for name, content in self.replay_bytes.items():
            (folder / name).write_bytes(content)

    def replay(self, output):
        output = Path(output)
        output.mkdir(parents=True, exist_ok=True)
        for name, content in self.replay_bytes.items():
            (output / name).write_bytes(content)
        return json.loads(self.replay_bytes["report.json"])

    @contextmanager
    def mock_replay(self):
        with patch.object(evaluate_calibration, "run_evaluation", side_effect=self.replay) as replay:
            yield replay

    def verify(self):
        with self.mock_replay():
            return verifier.verify(self.snapshot, root=self.root)


class VerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory(prefix="minimind-verifier-template-")
        cls.addClassCleanup(directory.cleanup)
        cls.template = OptimizationFixture(directory.name)

    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="minimind-verifier-test-")
        self.addCleanup(directory.cleanup)
        shutil.copytree(self.template.root, directory.name, dirs_exist_ok=True)
        self.fixture = copy(self.template)
        self.fixture.root = Path(directory.name).resolve()
        self.fixture.snapshot = self.fixture.root / "experiments/optimization-v2"
        self.fixture.history = self.fixture.root / verifier.HISTORY

    def change_summary(self, edit, model="qkvo-r8"):
        path = self.fixture.bench(model) / "summary.json"
        summary = verifier.read_json(path)
        edit(summary)
        dump(path, summary)
        self.fixture.rehash(model)

    def change_rows(self, name, edit, model="qkvo-r8"):
        path = self.fixture.bench(model) / name
        rows = verifier.read_rows(path)
        edit(rows)
        dump_rows(path, rows)
        self.fixture.rehash(model)

    def reject(self, pattern):
        with self.assertRaisesRegex(ValueError, pattern):
            self.fixture.verify()

    def test_complete_fixture_and_replay_contract(self):
        with self.fixture.mock_replay() as replay:
            result = verifier.verify(root=self.fixture.root)
        replay.assert_called_once()
        self.assertTrue(result["ok"])
        self.assertFalse(result["gpu_inference_rerun"])
        self.assertEqual(result["total_equivalence_pairs"], 672)
        self.assertTrue(result["calibration"]["all_byte_equal"])
        for result in result["benchmarks"].values():
            self.assertEqual(result["equivalence"]["pairs"], 336)
            self.assertEqual(result["unique_questions"], 240)
            self.assertEqual(result["summaries"]["reference"]["count"], 144)
            self.assertAlmostEqual(result["recomputed_means"]["reference"]["wall_mean_ms"], 22.85)

    def test_unrelated_environment_sources_are_informational(self):
        self.change_summary(lambda s: s["environment"]["source_hashes"].update({
            "minimind_lab/calibration.py": "0" * 64, "future/untracked.py": "1" * 64}))
        self.assertTrue(self.fixture.verify()["ok"])

    def test_environment_tokenizer_resource_is_verified(self):
        self.change_summary(lambda s: s["environment"]["source_hashes"].update({verifier.TOKENIZERS[0]: "0" * 64}))
        self.reject("tokenizer resources.*hash mismatch")

    def test_formal_source_hash_mismatch_with_recomputed_manifest(self):
        self.change_summary(lambda s: s["source_hashes"].update({verifier.SOURCES[0]: "0" * 64}))
        self.reject("source_hashes.*hash mismatch")

    def test_missing_formal_source_hash(self):
        self.change_summary(lambda s: s["source_hashes"].pop(verifier.SOURCES[0]))
        self.reject("source_hashes.*coverage")

    def test_input_hash_mismatch(self):
        self.change_summary(lambda s: s["input_hashes"].update({verifier.INPUTS["test"]: "0" * 64}))
        self.reject("input_hashes.*hash mismatch")

    def test_adapter_sidecar_hash_mismatch(self):
        self.change_summary(lambda s: s.update(adapter_metadata_sha256="0" * 64))
        self.reject("adapter_metadata_sha256.*identity")

    def test_base_cannot_claim_selected_adapter(self):
        self.change_summary(lambda s: s.update(adapter_sha256=self.fixture.adapter), "base")
        self.reject("base/adapter_sha256.*identity")

    def test_weights_identity_mismatch(self):
        self.change_summary(lambda s: s.update(weights_sha256="0" * 64))
        self.reject("weights_sha256.*identity")

    def test_preflight_identity_assertions_must_all_hold(self):
        self.change_summary(lambda s: s["identity"].update(checked_after_loading=False))
        self.reject("identity.checked_after_loading")

    def test_protocol_is_pinned_and_types_are_strict(self):
        path = self.fixture.bench() / "summary.json"
        original = path.read_bytes()
        for field, value in (("repeats", 2), ("warmups_per_implementation", 1), ("greedy_tokens", 5),
                             ("score_absolute_tolerance", .1), ("temperature", 0.0),
                             ("weights_modified", True), ("labels_used_for_optimization", 0)):
            with self.subTest(field=field):
                path.write_bytes(original)
                self.change_summary(lambda s: s["protocol"].update({field: value}))
                self.reject("protocol")

    def test_config_cannot_relax_protocol(self):
        path = self.fixture.root / "configs/optimization-v2.json"
        config = verifier.read_json(path)
        config["inference"]["timing_repetitions"] = 2
        dump(path, config)
        self.reject("config.inference.timing_repetitions")

    def test_every_published_statistic_is_recomputed(self):
        path = self.fixture.bench() / "summary.json"
        original = path.read_bytes()
        keys = tuple(verifier.read_json(path)["summaries"]["reference"])
        for field in keys:
            with self.subTest(field=field):
                path.write_bytes(original)
                self.change_summary(lambda s: s["summaries"]["reference"].update(
                    {field: s["summaries"]["reference"][field] + 1}))
                self.reject("summaries.reference")

    def test_speedup_is_recomputed(self):
        self.change_summary(lambda s: s.update(wall_median_speedup=99.0))
        self.reject("wall_median_speedup")

    def test_equivalence_summary_is_recomputed(self):
        self.change_summary(lambda s: s["equivalence"].update(max_score_error=1e-6))
        self.reject("equivalence.max_score_error")

    def test_missing_equivalence_rows_for_each_split(self):
        path = self.fixture.bench() / "equivalence.jsonl"
        original = path.read_bytes()
        for split in verifier.COUNTS:
            with self.subTest(split=split):
                path.write_bytes(original)
                self.change_rows("equivalence.jsonl", lambda rows: rows.pop(next(
                    i for i, row in enumerate(rows) if row["split"] == split)))
                self.reject("missing rows")

    def test_duplicate_equivalence_row_even_with_expected_count(self):
        self.change_rows("equivalence.jsonl", lambda rows: rows.__setitem__(1, deepcopy(rows[0])))
        self.reject("duplicate/unknown")

    def test_heldout_rows_cannot_add_repetitions(self):
        self.change_rows("equivalence.jsonl", lambda rows: next(
            row for row in rows if row["split"] == "test").update(repetition=0))
        self.reject("Heldout equivalence cannot have repetition")

    def test_flat_output_must_match_nested_payload(self):
        self.change_rows("equivalence.jsonl", lambda rows: rows[0].update(candidate_output="B"))
        self.reject("candidate_output")

    def test_nested_output_drift_despite_claimed_equivalence(self):
        self.change_rows("equivalence.jsonl", lambda rows: rows[0]["candidate"].update(output="B", generation_prediction="B"))
        self.reject("equivalent")

    def test_nested_token_count_drift(self):
        self.change_rows("equivalence.jsonl", lambda rows: rows[0]["candidate"].update(token_count=3))
        self.reject("equivalent")

    def test_recomputed_false_pair_is_still_rejected(self):
        def edit(rows):
            row = rows[0]
            row["candidate"].update(output="B", generation_prediction="B")
            row.update(benchmark_inference.check_pair(row["reference"], row["candidate"]))
        self.change_rows("equivalence.jsonl", edit)
        self.reject("output/token/score drift")

    def test_pair_score_error_is_recomputed(self):
        self.change_rows("equivalence.jsonl", lambda rows: rows[0]["candidate"]["option_scores"].update(A=-.100001))
        self.reject("max_score_error")

    def test_within_tolerance_score_error_with_matching_metadata(self):
        def edit(rows):
            for row in rows:
                row["candidate"]["option_scores"]["A"] -= 1e-6
                row.update(benchmark_inference.check_pair(row["reference"], row["candidate"]))
        self.change_rows("equivalence.jsonl", edit)
        error = verifier.read_rows(self.fixture.bench() / "equivalence.jsonl")[0]["max_score_error"]
        self.change_summary(lambda s: s["equivalence"].update(max_score_error=error))
        self.assertTrue(self.fixture.verify()["ok"])

    def test_score_error_over_tolerance(self):
        def edit(rows):
            row = rows[0]
            row["candidate"]["option_scores"]["A"] -= .001
            row.update(benchmark_inference.check_pair(row["reference"], row["candidate"]))
        self.change_rows("equivalence.jsonl", edit)
        self.reject("output/token/score drift")

    def test_argmax_and_generation_parser_are_recomputed(self):
        self.change_rows("equivalence.jsonl", lambda rows: rows[0]["reference"].update(prediction="B"))
        self.reject("argmax mismatch")

    def test_generation_parser_rejects_inconsistent_metadata(self):
        self.change_rows("equivalence.jsonl", lambda rows: rows[0]["reference"].update(generation_prediction="INVALID"))
        self.reject("parser mismatch")

    def test_matched_pair_cannot_drift_between_validation_repetitions(self):
        def edit(rows):
            row = next(r for r in rows if r.get("repetition") == 1)
            for side in ("reference", "candidate"):
                row[side].update(output="B", generation_prediction="B")
            row.update(benchmark_inference.check_pair(row["reference"], row["candidate"]))
        self.change_rows("equivalence.jsonl", edit)
        self.reject("repetition output/token/score drift")

    def test_prompt_and_generation_budgets(self):
        path = self.fixture.bench() / "equivalence.jsonl"
        original = path.read_bytes()
        for field, value in (("prompt_tokens", 507), ("prompt_tokens", 31), ("token_count", 7),
                             ("token_count", True), ("token_count", 0)):
            with self.subTest(field=field, value=value):
                path.write_bytes(original)
                self.change_rows("equivalence.jsonl", lambda rows: rows[0]["reference"].update({field: value}))
                self.reject("budget|prompt source")

    def test_nonfinite_numbers_are_rejected_even_in_unused_fields(self):
        path = self.fixture.bench() / "summary.json"
        original = path.read_bytes()
        for value in (float("nan"), float("inf"), -float("inf")):
            with self.subTest(value=value):
                path.write_bytes(original)
                self.change_summary(lambda summary: summary.update(unused=value))
                self.reject("Nonfinite")

    def test_nonfinite_last_nested_score_is_rejected(self):
        self.change_rows("equivalence.jsonl", lambda rows: rows[0]["candidate"]["option_scores"].update(D=float("nan")))
        self.reject("Nonfinite")

    def test_missing_timing_row(self):
        self.change_rows("timings.jsonl", lambda rows: rows.pop())
        self.reject("Timings missing rows")

    def test_timing_id_family_and_alternating_order(self):
        path = self.fixture.bench() / "timings.jsonl"
        original = path.read_bytes()
        for field, value in (("id", "unknown"), ("family_id", "test.000"), ("order", 1),
                             ("repetition", True), ("implementation", "another")):
            with self.subTest(field=field):
                path.write_bytes(original)
                self.change_rows("timings.jsonl", lambda rows: rows[0].update({field: value}))
                self.reject("timings/")

    def test_timings_physical_row_order_is_checked(self):
        self.change_rows("timings.jsonl", lambda rows: rows.__setitem__(slice(0, 2), rows[:2][::-1]))
        self.reject("implementation")

    def test_prefill_and_generation_sum_is_checked(self):
        self.change_rows("timings.jsonl", lambda rows: rows[0].update(prefill_ms=1.0))
        self.reject("phase sum")

    def test_positive_latency_peak_and_token_consistency(self):
        path = self.fixture.bench() / "timings.jsonl"
        original = path.read_bytes()
        for field, value in (("wall_ms", 0.0), ("model_ms", -1.0), ("generation_ms", 0.0),
                             ("peak_allocated_bytes", 0), ("token_count", 3), ("prompt_tokens", 31)):
            with self.subTest(field=field):
                path.write_bytes(original)
                self.change_rows("timings.jsonl", lambda rows: rows[0].update({field: value}))
                self.reject("latency|budget|drift")

    def test_manifest_missing_extra_and_digest_mismatch(self):
        path = self.fixture.bench() / "artifact-manifest.json"
        original = path.read_bytes()
        for mutation in (lambda files: files.pop("summary.json"),
                         lambda files: files.update({"extra.json": "0" * 64}),
                         lambda files: files.update({"summary.json": "0" * 64})):
            with self.subTest(mutation=mutation):
                path.write_bytes(original)
                manifest = verifier.read_json(path)
                mutation(manifest["files"])
                dump(path, manifest)
                self.reject("Manifest.*coverage|Manifest.*hash mismatch")

    def test_unmanifested_files_and_directories_are_rejected(self):
        folder = self.fixture.bench() / "nested"
        folder.mkdir()
        (folder / "extra.json").write_text("{}", encoding="utf-8")
        self.reject("directory|coverage")

    def test_manifest_and_source_paths_cannot_escape(self):
        for name in ("../outside", "/outside", "C:/outside", "C:relative",
                     "..\\outside", "a/../b", "a//b", "./summary.json"):
            with self.subTest(name=name):
                with self.assertRaisesRegex(ValueError, "path|containment"):
                    verifier.contained(self.fixture.snapshot, name)

    def test_symlink_escape_is_rejected(self):
        outside = self.fixture.root / "outside.json"
        outside.write_text("{}", encoding="utf-8")
        link = self.fixture.bench() / "escape.json"
        try:
            link.symlink_to(outside)
        except OSError:
            # Some Windows accounts lack symlink privileges. Exercise the same
            # containment decision with an escaped resolved target in that case.
            original_resolve = Path.resolve
            def resolve(path, *args, **kwargs):
                return outside if path == link else original_resolve(path, *args, **kwargs)
            with patch.object(Path, "resolve", autospec=True, side_effect=resolve):
                with self.assertRaisesRegex(ValueError, "containment"):
                    verifier.contained(self.fixture.bench(), "escape.json")
            return
        with self.assertRaisesRegex(ValueError, "containment"):
            verifier.contained(self.fixture.bench(), "escape.json")

    def test_duplicate_json_keys_are_rejected(self):
        path = self.fixture.bench() / "summary.json"
        original = path.read_text(encoding="utf-8")
        path.write_text(original.replace('{', '{"schema_version": 1,', 1), encoding="utf-8")
        self.fixture.rehash()
        self.reject("Duplicate JSON key")

    def test_test_source_is_bound_to_historical_selection(self):
        path = self.fixture.history / "selection.json"
        selection = verifier.read_json(path)
        selection["test_sha256"] = "0" * 64
        dump(path, selection)
        self.fixture.rehash_history()
        self.reject("Test source changed")

    def test_sidecar_semantic_identity_is_bound(self):
        path = self.fixture.root / verifier.ADAPTER_METADATA
        sidecar = verifier.read_json(path)
        sidecar["base_sha256"] = "0" * 64
        dump(path, sidecar)
        self.reject("Historical artifact manifest SHA256 mismatch")

    def test_rehashed_sidecar_cannot_change_loading_config(self):
        path = self.fixture.root / verifier.ADAPTER_METADATA
        sidecar = verifier.read_json(path)
        sidecar["config"]["alpha"] += 1.0
        dump(path, sidecar)
        manifest_path = self.fixture.root / verifier.HISTORICAL_MANIFEST
        manifest = verifier.read_json(manifest_path)
        manifest["files"]["training/qkvo-r8/adapter.json"] = verifier.sha256(path)
        dump(manifest_path, manifest)
        self.change_summary(lambda summary: summary.update(adapter_metadata_sha256=verifier.sha256(path)))
        self.reject("historical sidecar/training config.alpha")

    def test_historical_metadata_must_match_selected_adapter(self):
        path = self.fixture.history / "validation/qkvo-r8-metadata.json"
        metadata = verifier.read_json(path)
        metadata["adapter_sha256"] = "0" * 64
        dump(path, metadata)
        self.fixture.rehash_history()
        self.reject("history/validation/qkvo-r8/adapter_sha256")

    def test_all_consumed_historical_files_must_match_archive(self):
        manifest = verifier.read_json(self.fixture.root / verifier.HISTORICAL_MANIFEST)
        self.assertEqual(len(manifest["files"]), 11)
        for name in manifest["files"]:
            with self.subTest(name=name):
                path = self.fixture.history / name
                original = path.read_bytes()
                try:
                    path.write_bytes(original + b"\n")
                    self.reject("Historical artifact manifest SHA256 mismatch")
                finally:
                    path.write_bytes(original)

    def test_all_consumed_historical_files_require_archive_entries(self):
        path = self.fixture.root / verifier.HISTORICAL_MANIFEST
        manifest = verifier.read_json(path)
        for name in manifest["files"]:
            with self.subTest(name=name):
                changed = deepcopy(manifest)
                del changed["files"][name]
                dump(path, changed)
                self.reject("Historical artifact manifest SHA256 mismatch")

    def test_regenerated_calibration_cannot_bless_changed_historical_scores(self):
        path = self.fixture.history / "test/qkvo-r8-likelihood.jsonl"
        predictions = verifier.read_rows(path)
        predictions[0]["option_scores"]["A"] += 1.0
        dump_rows(path, predictions)
        # Regenerate policy/report provenance and report's policy digest while
        # retaining the historical manifest, as in the original reproduction.
        self.fixture.predictions = deepcopy(self.fixture.predictions)
        self.fixture.predictions[("qkvo-r8", "test")] = predictions
        self.fixture.make_calibration()
        self.reject("Historical artifact manifest SHA256 mismatch: test/qkvo-r8-likelihood.jsonl")

    def test_historical_manifest_schema_is_strict(self):
        path = self.fixture.root / verifier.HISTORICAL_MANIFEST
        manifest = verifier.read_json(path)
        for version in (True, 1.0, 2, None):
            with self.subTest(version=version):
                dump(path, {**manifest, "schema_version": version})
                self.reject("Historical artifact manifest invalid")

    def test_calibration_policy_must_fit_validation_only(self):
        path = self.fixture.snapshot / "calibration/calibration.json"
        policy = verifier.read_json(path)
        policy["fit"]["split"] = "test"
        dump(path, policy)
        self.reject("calibration fit split")

    def test_calibration_cannot_omit_sidecar_provenance(self):
        path = self.fixture.snapshot / "calibration/calibration.json"
        policy = verifier.read_json(path)
        policy["provenance"]["input_sha256"].pop(verifier.ADAPTER_METADATA)
        dump(path, policy)
        self.reject("validation inputs.*coverage")

    def test_calibration_fit_inputs_cannot_include_test(self):
        path = self.fixture.snapshot / "calibration/calibration.json"
        policy = verifier.read_json(path)
        policy["provenance"]["input_sha256"][verifier.INPUTS["test"]] = verifier.sha256(
            self.fixture.root / verifier.INPUTS["test"])
        dump(path, policy)
        self.reject("validation inputs.*coverage")

    def test_calibration_json_semantic_tamper_is_rejected(self):
        path = self.fixture.snapshot / "calibration/report.json"
        report = verifier.read_json(path)
        report["raw"]["accuracy"] = .123
        dump(path, report)
        self.reject("calibration replay/report.json.raw.accuracy")

    def test_calibration_replay_rejects_integer_to_float_coercion(self):
        path = self.fixture.snapshot / "calibration/report.json"
        report = verifier.read_json(path)
        report["count"] = float(report["count"])
        dump(path, report)
        self.reject("count.*type mismatch")

    def test_calibration_replay_rejects_boolean_to_integer_coercion(self):
        path = self.fixture.snapshot / "calibration/report.json"
        report = verifier.read_json(path)
        report["decisions"][0]["should_answer"] = 1
        dump(path, report)
        self.reject("should_answer.*type mismatch")

    def test_calibration_float_only_fallback_is_explicit(self):
        path = self.fixture.snapshot / "calibration/report.json"
        report = verifier.read_json(path)
        report["raw"]["nll"] = math.nextafter(report["raw"]["nll"], math.inf)
        dump(path, report)
        result = self.fixture.verify()["calibration"]
        self.assertFalse(result["all_byte_equal"])
        self.assertTrue(result["files"]["report.json"]["float_tolerance_fallback"])
        self.assertTrue(result["files"]["report.md"]["byte_equal"])

    def change_saved_policy_nll(self, change, *, rebind=True):
        folder = self.fixture.snapshot / "calibration"
        path = folder / "calibration.json"
        policy = verifier.read_json(path)
        item = policy["fit"]["temperature_evaluations"][0]
        item["nll"] = change(item["nll"])
        dump(path, policy)
        if rebind:
            path = folder / "report.json"
            report = verifier.read_json(path)
            report["provenance"]["artifact_sha256"] = verifier.sha256(folder / "calibration.json")
            dump(path, report)

    def test_policy_ulp_fallback_accepts_report_bound_to_saved_bytes(self):
        self.change_saved_policy_nll(lambda value: math.nextafter(value, math.inf))
        result = self.fixture.verify()["calibration"]
        self.assertFalse(result["all_byte_equal"])
        for name in ("calibration.json", "report.json"):
            self.assertTrue(result["files"][name]["float_tolerance_fallback"])
        self.assertTrue(result["files"]["report.md"]["byte_equal"])

    def test_policy_ulp_fallback_still_requires_saved_byte_digest(self):
        self.change_saved_policy_nll(lambda value: math.nextafter(value, math.inf), rebind=False)
        self.reject("Calibration artifact SHA256 mismatch")

    def test_report_cannot_substitute_arbitrary_policy_digest(self):
        self.change_saved_policy_nll(lambda value: math.nextafter(value, math.inf))
        path = self.fixture.snapshot / "calibration/report.json"
        report = verifier.read_json(path)
        report["provenance"]["artifact_sha256"] = "0" * 64
        dump(path, report)
        self.reject("Calibration artifact SHA256 mismatch")

    def test_policy_over_tolerance_is_rejected_despite_valid_digest_binding(self):
        self.change_saved_policy_nll(lambda value: value + .001)
        self.reject(r"calibration replay/calibration.json.fit.temperature_evaluations\[0\].nll")

    def test_policy_fallback_does_not_tolerate_other_report_hashes(self):
        self.change_saved_policy_nll(lambda value: math.nextafter(value, math.inf))
        path = self.fixture.snapshot / "calibration/report.json"
        report = verifier.read_json(path)
        report["provenance"]["input_sha256"][verifier.INPUTS["test"]] = "0" * 64
        dump(path, report)
        self.reject("report inputs.*hash mismatch")

    def test_policy_fallback_still_checks_report_metrics(self):
        self.change_saved_policy_nll(lambda value: math.nextafter(value, math.inf))
        path = self.fixture.snapshot / "calibration/report.json"
        report = verifier.read_json(path)
        report["raw"]["nll"] += .001
        dump(path, report)
        self.reject("calibration replay/report.json.raw.nll")

    def test_replayed_policy_ulp_fallback_accepts_its_own_valid_binding(self):
        def replay(output):
            result = self.fixture.replay(output)
            path = Path(output) / "calibration.json"
            policy = verifier.read_json(path)
            item = policy["fit"]["temperature_evaluations"][0]
            item["nll"] = math.nextafter(item["nll"], math.inf)
            dump(path, policy)
            result["provenance"]["artifact_sha256"] = verifier.sha256(path)
            dump(Path(output) / "report.json", result)
            return result
        with patch.object(evaluate_calibration, "run_evaluation", side_effect=replay):
            result = verifier.verify(self.fixture.snapshot, root=self.fixture.root)
        self.assertTrue(result["ok"])
        for name in ("calibration.json", "report.json"):
            self.assertTrue(result["calibration"]["files"][name]["float_tolerance_fallback"])

    def test_replay_report_must_bind_exact_replayed_policy_bytes(self):
        def replay(output):
            result = self.fixture.replay(output)
            path = Path(output) / "calibration.json"
            policy = verifier.read_json(path)
            item = policy["fit"]["temperature_evaluations"][0]
            item["nll"] = math.nextafter(item["nll"], math.inf)
            dump(path, policy)
            return result
        with patch.object(evaluate_calibration, "run_evaluation", side_effect=replay):
            with self.assertRaisesRegex(ValueError, "Calibration replay artifact SHA256 mismatch"):
                verifier.verify(self.fixture.snapshot, root=self.fixture.root)

    def test_calibration_source_digest_cannot_use_numeric_fallback(self):
        path = self.fixture.snapshot / "calibration/report.json"
        report = verifier.read_json(path)
        report["provenance"]["source_sha256"][verifier.CALIBRATION_SOURCES[0]] = "0" * 64
        dump(path, report)
        self.reject("report sources.*hash mismatch")

    def test_markdown_replay_is_always_byte_exact(self):
        path = self.fixture.snapshot / "calibration/report.md"
        path.write_bytes(path.read_bytes() + b"\n")
        self.reject("byte mismatch: report.md")

    def test_changes_during_replay_are_rejected(self):
        def replay(output):
            result = self.fixture.replay(output)
            path = self.fixture.root / verifier.SOURCES[0]
            path.write_bytes(path.read_bytes() + b"\n")
            return result
        with patch.object(evaluate_calibration, "run_evaluation", side_effect=replay):
            with self.assertRaisesRegex(ValueError, "Source/input changed"):
                verifier.verify(self.fixture.snapshot, root=self.fixture.root)

    def test_evidence_changes_during_replay_are_rejected(self):
        def replay(output):
            result = self.fixture.replay(output)
            self.change_summary(lambda summary: summary.update(extra="changed after benchmark check"))
            return result
        with patch.object(evaluate_calibration, "run_evaluation", side_effect=replay):
            with self.assertRaisesRegex(ValueError, "Evidence changed"):
                verifier.verify(self.fixture.snapshot, root=self.fixture.root)

    def test_new_unmanifested_file_during_replay_is_rejected(self):
        def replay(output):
            result = self.fixture.replay(output)
            (self.fixture.bench() / "extra.json").write_text("{}", encoding="utf-8")
            return result
        with patch.object(evaluate_calibration, "run_evaluation", side_effect=replay):
            with self.assertRaisesRegex(ValueError, "Manifest coverage"):
                verifier.verify(self.fixture.snapshot, root=self.fixture.root)

    def test_cli_json_output_and_no_evidence_overwrite(self):
        output = self.fixture.root / "result.json"
        captured = io.StringIO()
        with self.fixture.mock_replay(), patch.object(verifier, "ROOT", self.fixture.root), patch("sys.stdout", captured):
            status = verifier.main(["--snapshot", str(self.fixture.snapshot), "--output", str(output)])
        self.assertEqual(status, 0)
        self.assertEqual(json.loads(captured.getvalue()), verifier.read_json(output))
        evidence = self.fixture.bench() / "summary.json"
        before = evidence.read_bytes()
        with patch("sys.stdout", io.StringIO()):
            status = verifier.main(["--snapshot", str(self.fixture.snapshot), "--output", str(evidence)])
        self.assertEqual(status, 1)
        self.assertEqual(evidence.read_bytes(), before)

    def test_cli_failure_is_json_and_has_nonzero_status(self):
        self.change_summary(lambda s: s.update(wall_median_speedup=99.0))
        captured = io.StringIO()
        output = self.fixture.root / "failure.json"
        with self.fixture.mock_replay(), patch.object(verifier, "ROOT", self.fixture.root), patch("sys.stdout", captured):
            status = verifier.main(["--snapshot", str(self.fixture.snapshot), "--output", str(output)])
        self.assertEqual(status, 1)
        self.assertFalse(json.loads(captured.getvalue())["ok"])
        self.assertEqual(json.loads(captured.getvalue()), verifier.read_json(output))

    def test_real_calibration_replay_with_fixed_fixture_inputs(self):
        with tempfile.TemporaryDirectory(prefix="minimind-real-calibration-") as temporary:
            output = Path(temporary) / "replay"
            with patch.object(evaluate_calibration, "ROOT", self.fixture.root), \
                    patch.object(evaluate_calibration, "HISTORY", self.fixture.history):
                evaluate_calibration.run_evaluation(output)
                # Use the producer's bytes to exercise the real verifier replay.
                for name in verifier.CALIBRATION_FILES:
                    (self.fixture.snapshot / "calibration" / name).write_bytes((output / name).read_bytes())
                result = verifier.verify(self.fixture.snapshot, root=self.fixture.root)
        self.assertTrue(result["calibration"]["all_byte_equal"])

    def test_entrypoint_imports_without_torch_or_transformers(self):
        code = ("import runpy, sys\n"
                "class BlockModels:\n"
                "    def find_spec(self, name, *args):\n"
                "        if name.split('.')[0] in ('torch', 'transformers'):\n"
                "            raise RuntimeError('Model dependency imported: ' + name)\n"
                "sys.meta_path.insert(0, BlockModels())\n"
                "runpy.run_path(sys.argv[1], run_name='offline_import_test')\n")
        result = subprocess.run([sys.executable, "-B", "-c", code, str(Path(verifier.__file__))],
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
