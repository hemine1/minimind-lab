"""Verify optimization-v2 evidence offline, without loading a model or using a GPU.

Run ``python -B scripts/verify_optimization.py`` from a source checkout.
The current checkout, historical selection and prediction metadata are the
trust inputs. This verifies recorded evidence and replays calibration only.
It cannot establish that recorded GPU measurements were actually executed.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path, PureWindowsPath
import re
import statistics
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts import benchmark_inference, evaluate_calibration
from minimind_lab.evaluate import parse_generation

SOURCES = (
    "minimind_lab/evaluate.py", "minimind_lab/fast_inference.py",
    "minimind_lab/runtime.py", "minimind_lab/lora.py", "minimind_lab/data.py",
    "vendor/minimind/model/model_minimind.py", "scripts/benchmark_inference.py",
    "vendor/minimind/model/tokenizer.json", "vendor/minimind/model/tokenizer_config.json",
)
TOKENIZERS = ("vendor/minimind/model/tokenizer.json",
              "vendor/minimind/model/tokenizer_config.json")
INPUTS = {"validation": "data/validation.jsonl", "test": "data/test.jsonl",
          "challenge": "challenges/paging/test.jsonl"}
HISTORY = "experiments/local-3060-v1"
ADAPTER_METADATA = f"{HISTORY}/training/qkvo-r8/adapter.json"
TRAINING_MANIFEST = f"{HISTORY}/training/qkvo-r8/manifest.json"
HISTORICAL_MANIFEST = f"{HISTORY}/artifact-manifest.json"
MODES = ("reference", "shared_prefill")
MODELS = ("base", "qkvo-r8")
COUNTS = {"validation": 48, "test": 72, "challenge": 120}
FAMILIES = {"validation": 16, "test": 24, "challenge": 60}
RESULT_FIELDS = {"option_scores", "prediction", "output",
                 "generation_prediction", "token_count", "prompt_tokens"}
BENCH_FILES = {"summary.json", "timings.jsonl", "equivalence.jsonl"}
CALIBRATION_FILES = {"calibration.json", "report.json", "report.md"}
CALIBRATION_SOURCES = ("minimind_lab/calibration.py", "scripts/evaluate_calibration.py",
                       "tests/test_calibration.py")
PROTOCOL = {
    "timing_split": "validation", "repeats": 3, "warmups_per_implementation": 2,
    "order": "alternating paired rows and repetitions", "greedy_tokens": 6,
    "temperature": None, "score_absolute_tolerance": 1e-5,
    "wall_scope": "tokenization, synchronized scoring and greedy generation, parsing; no model loading",
    "model_scope": "sum of synchronized prefill/scoring and decoding; no tokenization",
    "equivalence_splits": ["validation", "test", "challenge"],
    "labels_used_for_optimization": False, "weights_modified": False,
}
INFERENCE_CONFIG = {
    "method": "shared prefill with unrestricted greedy decoding and KV cache",
    "greedy_tokens": 6, "timing_split": "validation", "timing_repetitions": 3,
    "paired_order": "alternate by row and repetition", "warmups_per_implementation": 2,
    "score_absolute_tolerance": 1e-5,
    "equivalence_splits": ["validation", "test", "paging challenge"],
    "require_identical_prediction_output_and_token_count": True,
}
CALIBRATION_CONFIG = {
    "fit_split": "validation",
    "temperature_grid": {"minimum": 0.25, "maximum": 8.0, "count": 121, "scale": "log"},
    "criterion": "four-option conditional NLL", "ece_equal_width_bins": 10,
    "acceptance_minimum_families": 8, "acceptance_minimum_empirical_accuracy": 0.8,
    "acceptance_objective": "highest validation coverage among eligible thresholds",
    "no_eligible_threshold": "abstain on all model candidates",
    "statistical_risk_guarantee": False,
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def contained(root, name):
    """Require a canonical relative path, including on non-Windows hosts."""
    require(isinstance(name, str) and bool(name) and "\\" not in name
            and ":" not in name and not PureWindowsPath(name).is_absolute()
            and all(part not in ("", ".", "..") for part in name.split("/")),
            f"Invalid relative path or containment escape: {name!r}")
    root = Path(root).resolve()
    target = (root / name).resolve()
    require(target.is_relative_to(root) and target != root, f"Path escapes containment: {name}")
    return target


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def _finite(value):
    if isinstance(value, float):
        require(math.isfinite(value), "Nonfinite JSON number")
    elif isinstance(value, dict):
        for child in value.values():
            _finite(child)
    elif isinstance(value, list):
        for child in value:
            _finite(child)


def _decode(text):
    value = json.loads(text, object_pairs_hook=_object)
    _finite(value)
    return value


def read_json(path):
    return _decode(Path(path).read_text(encoding="utf-8-sig"))


def read_rows(path):
    rows = []
    for index, line in enumerate(Path(path).read_text(encoding="utf-8-sig").splitlines(), 1):
        try:
            row = _decode(line)
            require(isinstance(row, dict), "row must be an object")
        except ValueError as exc:
            raise ValueError(f"{path}:{index}: {exc}") from exc
        rows.append(row)
    require(bool(rows), f"Empty JSONL: {path}")
    return rows


def compare(actual, expected, where, *, float_tolerance=1e-12):
    """Compare full structure. Only float/float pairs receive a tolerance."""
    if isinstance(expected, dict):
        require(isinstance(actual, dict) and set(actual) == set(expected), f"{where}: fields mismatch")
        for key in expected:
            compare(actual[key], expected[key], f"{where}.{key}", float_tolerance=float_tolerance)
    elif isinstance(expected, list):
        require(isinstance(actual, list) and len(actual) == len(expected), f"{where}: length mismatch")
        for index, (left, right) in enumerate(zip(actual, expected)):
            compare(left, right, f"{where}[{index}]", float_tolerance=float_tolerance)
    elif type(expected) is float and type(actual) is float:
        require(math.isfinite(actual) and math.isfinite(expected) and math.isclose(
            actual, expected, rel_tol=float_tolerance, abs_tol=float_tolerance), f"{where}: value mismatch")
    else:
        require(type(actual) is type(expected) and actual == expected, f"{where}: value/type mismatch")


def _integer(value, minimum, maximum, where):
    require(type(value) is int and minimum <= value <= maximum, f"{where}: invalid integer/budget")


def _number(value, where):
    require(type(value) in (int, float) and math.isfinite(value), f"{where}: invalid finite number")
    return value


def _digest(value, where):
    require(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value), f"{where}: invalid SHA256")


def verify_hashes(root, mapping, expected_paths, where, *, exact=True):
    require(isinstance(mapping, dict), f"{where}: hashes must be an object")
    expected_paths = set(expected_paths)
    require(set(mapping) == expected_paths if exact else expected_paths <= set(mapping),
            f"{where}: hash coverage mismatch")
    # For environment records the caller passes only the two fixed resources.
    for name, digest in mapping.items():
        target = contained(root, name)
        _digest(digest, f"{where}/{name}")
        require(target.is_file() and sha256(target) == digest, f"{where}: hash mismatch for {name}")


def verify_manifest(folder):
    folder = Path(folder).resolve()
    manifest = read_json(contained(folder, "artifact-manifest.json"))
    require(isinstance(manifest, dict) and set(manifest) == {"files"}, "Manifest fields mismatch")
    files = manifest["files"]
    require(isinstance(files, dict), "Manifest files must be an object")
    # Validate every manifest path even when its presence already violates coverage.
    for name in files:
        contained(folder, name)
    children = list(folder.iterdir())
    require(all(contained(folder, p.name).is_file() for p in children), "Manifest contains a directory or escaped file")
    require({p.name for p in children} == BENCH_FILES | {"artifact-manifest.json"}
            and set(files) == BENCH_FILES, "Manifest coverage mismatch")
    verify_hashes(folder, files, BENCH_FILES, "Manifest")
    return files


def verify_config(root):
    config = read_json(contained(root, "configs/optimization-v2.json"))
    for key, expected in {"version": 2, "selected_model": "qkvo-r8",
                          "weights_modified": False, "training_performed": False,
                          "inference": INFERENCE_CONFIG, "calibration": CALIBRATION_CONFIG}.items():
        compare(config.get(key), expected, f"config.{key}", float_tolerance=0)
    return config


def verify_datasets(root):
    datasets = {}
    seen_ids, seen_families = set(), set()
    for split, name in INPUTS.items():
        rows = read_rows(contained(root, name))
        ids = [row.get("id") for row in rows]
        families = [row.get("family_id") for row in rows]
        require(all(isinstance(x, str) and x and x.strip() == x for x in ids + families),
                f"{split}: invalid ID/family")
        require(len(rows) == COUNTS[split] and len(set(ids)) == len(rows), f"{split}: ID coverage mismatch")
        require(len(set(families)) == FAMILIES[split], f"{split}: family coverage mismatch")
        variants = 2 if split == "challenge" else 3
        require(set(Counter(families).values()) == {variants}, f"{split}: family variants mismatch")
        require(not (set(ids) & seen_ids) and not (set(families) & seen_families), f"{split}: split leakage")
        for row in rows:
            require(row.get("split") == ("test" if split == "challenge" else split), f"{split}: source split mismatch")
            require(row["id"] in {f"{row['family_id']}.v{i}" for i in range(1, variants + 1)},
                    f"{split}: ID/family source mismatch")
        seen_ids.update(ids)
        seen_families.update(families)
        datasets[split] = rows
    return datasets


def verify_history(root, datasets):
    history = contained(root, HISTORY)
    historical = read_json(contained(root, HISTORICAL_MANIFEST))
    require(isinstance(historical, dict) and type(historical.get("schema_version")) is int
            and historical["schema_version"] == 1 and isinstance(historical.get("files"), dict),
            "Historical artifact manifest invalid")
    historical_inputs = ["selection.json",
                         ADAPTER_METADATA.removeprefix(HISTORY + "/"),
                         TRAINING_MANIFEST.removeprefix(HISTORY + "/")]
    historical_inputs += [f"{split}/{model}-{kind}.{extension}"
                          for split in ("validation", "test") for model in MODELS
                          for kind, extension in (("metadata", "json"), ("likelihood", "jsonl"))]
    for name in historical_inputs:
        require(historical["files"].get(name) == sha256(contained(history, name)),
                f"Historical artifact manifest SHA256 mismatch: {name}")
    selection = read_json(contained(history, "selection.json"))
    require(selection.get("selected") == "qkvo-r8" and selection.get("test_used_for_selection") is False,
            "Historical selection must select qkvo-r8 using validation only")
    candidates = selection.get("candidates", {})
    require(set(candidates) == {"qo-r4", "qo-r8", "qkvo-r8"}, "Historical candidate coverage mismatch")
    for name, candidate in candidates.items():
        _number(candidate.get("validation_nll"), f"selection/{name}/NLL")
        _digest(candidate.get("adapter_sha256"), f"selection/{name}/adapter")
    require(min(candidates, key=lambda name: candidates[name]["validation_nll"]) == "qkvo-r8",
            "Historical selection disagrees with validation NLL")
    require(selection.get("test_sha256") == sha256(contained(root, INPUTS["test"])),
            "Test source changed since historical selection")
    sidecar = read_json(contained(root, ADAPTER_METADATA))
    training = read_json(contained(root, TRAINING_MANIFEST))
    compare(training.get("schema_version"), 1, "historical training schema")
    compare(training.get("config"), sidecar.get("config"), "historical sidecar/training config")
    compare(training.get("target_modules"), sidecar.get("targets"), "historical sidecar/training targets")
    compare(training.get("base_sha256"), sidecar.get("base_sha256"), "historical sidecar/training base")
    require(sidecar.get("adapter_sha256") == candidates["qkvo-r8"]["adapter_sha256"],
            "Historical adapter sidecar SHA256 identity mismatch")
    for split in ("validation", "test"):
        require(sidecar.get("data_hashes", {}).get(split) == sha256(contained(root, INPUTS[split])),
                f"Historical adapter sidecar {split} source mismatch")
    identities, prompts = {}, {}
    for model in MODELS:
        prompts[model] = {}
        for split in ("validation", "test"):
            metadata = read_json(contained(history, f"{split}/{model}-metadata.json"))
            for key, expected in {"name": model, "split": split, "dataset_kind": "group_heldout_main",
                    "data_sha256": sha256(contained(root, INPUTS[split])),
                    "adapter_sha256": None if model == "base" else candidates[model]["adapter_sha256"]}.items():
                compare(metadata.get(key), expected, f"history/{split}/{model}/{key}")
            _digest(metadata.get("base_sha256"), "historical base")
            require(metadata.get("dtype") in ("float32", "float16", "bfloat16"), "Historical dtype invalid")
            identity = {key: metadata[key] for key in ("base_sha256", "adapter_sha256", "dtype")}
            if model == "qkvo-r8":
                require(sidecar.get("base_sha256") == identity["base_sha256"], "Historical adapter sidecar base mismatch")
                require(sidecar.get("config", {}).get("dtype") == identity["dtype"], "Historical adapter sidecar dtype mismatch")
            identity["adapter_metadata_sha256"] = sha256(contained(root, ADAPTER_METADATA)) if model == "qkvo-r8" else None
            if model in identities:
                compare(identity, identities[model], f"history/{model}/split identity")
            identities[model] = identity
            predictions = read_rows(contained(history, f"{split}/{model}-likelihood.jsonl"))
            source = {row["id"]: row for row in datasets[split]}
            require(len(predictions) == len(source) and {p.get("id") for p in predictions} == set(source),
                    f"Historical prompt ID coverage mismatch: {model}/{split}")
            prompts[model][split] = {}
            for row in predictions:
                require(row.get("family_id") == source[row["id"]]["family_id"], "Historical family source mismatch")
                _integer(row.get("prompt_tokens"), 1, 506, "historical prompt_tokens")
                prompts[model][split][row["id"]] = row["prompt_tokens"]
    for key in ("base_sha256", "dtype"):
        require(identities["base"][key] == identities["qkvo-r8"][key], f"Historical base/adapter {key} mismatch")
    challenge = read_json(contained(root, "challenges/paging/manifest.json"))
    counts = challenge.get("token_counts", {}).get("row_counts", {})
    require(set(counts) == {row["id"] for row in datasets["challenge"]}, "Challenge prompt ID coverage mismatch")
    for model in MODELS:
        prompts[model]["challenge"] = {}
        for row_id, record in counts.items():
            _integer(record.get("chat_prefix"), 1, 506, "challenge prompt_tokens")
            prompts[model]["challenge"][row_id] = record["chat_prefix"]
    return identities, prompts


def _verify_result(result, prompt_tokens, where):
    require(isinstance(result, dict) and set(result) == RESULT_FIELDS, f"{where}: result fields mismatch")
    scores = result["option_scores"]
    require(isinstance(scores, dict) and set(scores) == set("ABCD"), f"{where}: option score fields mismatch")
    for score in scores.values():
        _number(score, f"{where}/score")
    require(result["prediction"] == max("ABCD", key=scores.get), f"{where}: score argmax mismatch")
    require(isinstance(result["output"], str), f"{where}: output must be text")
    require(result["generation_prediction"] == parse_generation(result["output"]), f"{where}: output parser mismatch")
    _integer(result["token_count"], 1, 6, f"{where}/token_count")
    _integer(result["prompt_tokens"], 1, 506, f"{where}/prompt_tokens")
    require(result["prompt_tokens"] == prompt_tokens, f"{where}: prompt source/budget mismatch")


def verify_equivalence(rows, datasets, prompts):
    expected = {(split, row["id"], repetition) for split, data in datasets.items()
                for row in data for repetition in (range(3) if split == "validation" else (None,))}
    source = {split: {row["id"]: row for row in data} for split, data in datasets.items()}
    seen, baseline, results, errors = set(), {}, {}, []
    for row in rows:
        split, row_id = row.get("split"), row.get("id")
        require(isinstance(split, str) and split in source and isinstance(row_id, str), "Equivalence split/ID invalid")
        repetition = row.get("repetition")
        if split == "validation":
            _integer(repetition, 0, 2, "equivalence repetition")
        else:
            require("repetition" not in row, "Heldout equivalence cannot have repetition")
        key = (split, row_id, repetition)
        require(key in expected and key not in seen, f"Equivalence duplicate/unknown ID or repetition: {key}")
        seen.add(key)
        if "family_id" in row:
            require(row["family_id"] == source[split][row_id]["family_id"], "Equivalence family source mismatch")
        for field in ("error", "errors"):
            require(not row.get(field), f"Equivalence recorded {field}")
        for side in ("reference", "candidate"):
            result = row.get(side)
            _verify_result(result, prompts[split][row_id], f"{key}/{side}")
            prior = baseline.setdefault((split, row_id, side), result)
            require(benchmark_inference.check_pair(prior, result)["equivalent"],
                    f"Equivalence repetition output/token/score drift: {key}/{side}")
        recomputed = benchmark_inference.check_pair(row["reference"], row["candidate"])
        compare({key: row.get(key) for key in recomputed}, recomputed, f"equivalence/{key}")
        require(recomputed["equivalent"], f"Equivalence output/token/score drift: {key}")
        errors.append(recomputed["max_score_error"])
        results[key] = {"reference": row["reference"], "shared_prefill": row["candidate"]}
    require(seen == expected, "Equivalence missing rows / ID-repetition coverage mismatch")
    return results, {"pairs": len(rows), "all_equal": True, "max_score_error": max(errors)}


def _percentile(values, fraction):
    ordered = sorted(values)
    position = (len(ordered) - 1) * fraction
    low, high = math.floor(position), math.ceil(position)
    return ordered[low] + (ordered[high] - ordered[low]) * (position - low)


def verify_timings(rows, validation, equivalence):
    expected = []
    for repetition in range(3):
        for index, source in enumerate(validation):
            modes = MODES if (index + repetition) % 2 == 0 else MODES[::-1]
            expected.extend((source, repetition, mode, order) for order, mode in enumerate(modes))
    require(len(rows) == len(expected), "Timings missing rows / count mismatch")
    for row, (source, repetition, mode, order) in zip(rows, expected):
        for field, value in {"id": source["id"], "family_id": source["family_id"],
                "repetition": repetition, "implementation": mode, "order": order}.items():
            compare(row.get(field), value, f"timings/{source['id']}/{field}")
        for field in ("wall_ms", "model_ms", "prefill_ms", "generation_ms"):
            require(_number(row.get(field), f"timings/{field}") > 0, f"timings/{field}: latency must be positive")
        compare(row["model_ms"], row["prefill_ms"] + row["generation_ms"], "timings/model_ms phase sum")
        require(row["model_ms"] <= row["wall_ms"] + 1e-6, "Timings model latency exceeds wall scope")
        _integer(row.get("peak_allocated_bytes"), 1, 2**63 - 1, "timings/peak_allocated_bytes")
        result = equivalence[("validation", source["id"], repetition)][mode]
        for field in ("prompt_tokens", "token_count"):
            compare(row.get(field), result[field], f"timings/{field} drift")
        require(not row.get("error") and not row.get("errors"), "Timings recorded error")
    summaries, means = {}, {}
    for mode in MODES:
        selected = [row for row in rows if row["implementation"] == mode]
        wall = [row["wall_ms"] for row in selected]
        model = [row["model_ms"] for row in selected]
        summaries[mode] = {
            "count": len(selected), "wall_p50_ms": statistics.median(wall),
            "wall_p95_ms": _percentile(wall, .95), "model_p50_ms": statistics.median(model),
            "serial_questions_per_second": len(selected) * 1000 / sum(wall),
            "peak_allocated_bytes": max(row["peak_allocated_bytes"] for row in selected),
        }
        means[mode] = {"wall_mean_ms": statistics.mean(wall), "model_mean_ms": statistics.mean(model)}
    speedup = summaries["reference"]["wall_p50_ms"] / summaries["shared_prefill"]["wall_p50_ms"]
    return summaries, means, speedup


def verify_benchmark(folder, root, model, datasets, identity, prompts):
    manifest = verify_manifest(folder)
    summary = read_json(contained(folder, "summary.json"))
    compare(summary.get("schema_version"), 1, "summary/schema_version")
    for field, expected in {"weights_sha256": identity["base_sha256"],
                            "adapter_sha256": identity["adapter_sha256"],
                            "adapter_metadata_sha256": identity["adapter_metadata_sha256"],
                            "dtype": identity["dtype"]}.items():
        compare(summary.get(field), expected, f"summary/{model}/{field} identity")
    require(isinstance(summary.get("device"), str) and re.fullmatch(r"cuda(?::[0-9]+)?", summary["device"]),
            "Benchmark must identify its recorded CUDA device")
    compare(summary.get("protocol"), PROTOCOL, f"summary/{model}/protocol", float_tolerance=0)
    compare(summary.get("identity"), {"captured_before_loading": True, "checked_after_loading": True,
            "checked_after_benchmark": True, "source_data_model_and_sidecar_bound": True},
            f"summary/{model}/identity")
    verify_hashes(root, summary.get("source_hashes"), SOURCES, "summary.source_hashes")
    verify_hashes(root, summary.get("input_hashes"), INPUTS.values(), "summary.input_hashes")
    environment = summary.get("environment", {})
    require(isinstance(environment, dict), "Benchmark environment must be an object")
    environment_sources = environment.get("source_hashes", {})
    require(isinstance(environment_sources, dict), "Environment source hashes must be an object")
    verify_hashes(root, {name: environment_sources.get(name) for name in TOKENIZERS}, TOKENIZERS,
                  "environment tokenizer resources")
    # Other environment source hashes describe the measurement-time checkout.
    # They intentionally do not constrain independently developed modules.
    equivalence, pair_summary = verify_equivalence(read_rows(contained(folder, "equivalence.jsonl")), datasets, prompts)
    recomputed, means, speedup = verify_timings(read_rows(contained(folder, "timings.jsonl")),
                                               datasets["validation"], equivalence)
    compare(summary.get("summaries"), recomputed, f"summary/{model}/summaries")
    compare(summary.get("wall_median_speedup"), speedup, f"summary/{model}/wall_median_speedup")
    compare(summary.get("equivalence"), pair_summary, f"summary/{model}/equivalence")
    require(verify_manifest(folder) == manifest, "Benchmark changed during verification")
    return {"summaries": recomputed, "recomputed_means": means, "wall_median_speedup": speedup,
            "equivalence": pair_summary, "unique_questions": sum(COUNTS.values()),
            "timing_rows": 288, "source_hashes_verified": len(SOURCES), "tokenizer_hashes_verified": 2}


def verify_calibration(folder, root, identity):
    require({p.name for p in folder.iterdir()} == CALIBRATION_FILES, "Calibration file coverage mismatch")
    for name in CALIBRATION_FILES:
        require(contained(folder, name).is_file(), "Calibration escaped or missing file")
    policy = read_json(contained(folder, "calibration.json"))
    report = read_json(contained(folder, "report.json"))
    for field, value in {"model": "qkvo-r8", **identity}.items():
        compare(policy.get(field), value, f"calibration/{field} identity")
    compare(policy.get("fit", {}).get("split"), "validation", "calibration fit split")
    compare(policy.get("refusal", {}).get("selection_split"), "validation", "calibration refusal split")
    compare(policy.get("fit", {}).get("count"), 48, "calibration fit count")
    val_inputs = {ADAPTER_METADATA, TRAINING_MANIFEST, HISTORICAL_MANIFEST,
                  f"{HISTORY}/selection.json", f"{HISTORY}/validation/qkvo-r8-likelihood.jsonl",
                  f"{HISTORY}/validation/qkvo-r8-metadata.json", INPUTS["validation"]}
    test_inputs = {f"{HISTORY}/test/qkvo-r8-likelihood.jsonl",
                   f"{HISTORY}/test/qkvo-r8-metadata.json", INPUTS["test"]}
    provenance = policy.get("provenance", {})
    compare(provenance.get("test_labels_used"), False, "calibration test_labels_used")
    compare(provenance.get("fresh_model_execution"), False, "calibration fresh_model_execution")
    verify_hashes(root, provenance.get("input_sha256"), val_inputs, "calibration validation inputs")
    verify_hashes(root, provenance.get("source_sha256"), CALIBRATION_SOURCES, "calibration sources")
    provenance = report.get("provenance", {})
    compare(provenance.get("test_used_for_selection"), False, "report test_used_for_selection")
    compare(provenance.get("fresh_model_execution"), False, "report fresh_model_execution")
    verify_hashes(root, provenance.get("input_sha256"), val_inputs | test_inputs, "report inputs")
    verify_hashes(root, provenance.get("source_sha256"), CALIBRATION_SOURCES, "report sources")
    require(provenance.get("artifact_sha256") == sha256(folder / "calibration.json"), "Calibration artifact SHA256 mismatch")
    comparisons = {}
    with tempfile.TemporaryDirectory(prefix="minimind-optimization-verification-") as temporary:
        replay = Path(temporary)
        evaluate_calibration.run_evaluation(replay)
        require({p.name for p in replay.iterdir()} == CALIBRATION_FILES, "Calibration replay file coverage mismatch")
        replay_report = read_json(contained(replay, "report.json"))
        require(replay_report.get("provenance", {}).get("artifact_sha256")
                == sha256(contained(replay, "calibration.json")),
                "Calibration replay artifact SHA256 mismatch")
        # Compare the policy before allowing its verified digest to differ in
        # the report. Each report must bind its own exact policy bytes.
        for name in ("calibration.json", "report.json", "report.md"):
            original = contained(folder, name).read_bytes()
            regenerated = contained(replay, name).read_bytes()
            byte_equal = original == regenerated
            if not byte_equal:
                require(name.endswith(".json"), f"Calibration replay byte mismatch: {name}")
                saved = _decode(original.decode("utf-8"))
                expected = _decode(regenerated.decode("utf-8"))
                if name == "report.json":
                    expected["provenance"]["artifact_sha256"] = provenance["artifact_sha256"]
                compare(saved, expected,
                        f"calibration replay/{name}", float_tolerance=1e-12)
            comparisons[name] = {"byte_equal": byte_equal, "float_tolerance_fallback": not byte_equal}
    return {"files": comparisons, "all_byte_equal": all(v["byte_equal"] for v in comparisons.values()),
            "fit_split": "validation", "test_source_unchanged": True,
            "validation_count": policy["fit"]["count"], "test_count": report["count"]}


def verify(snapshot=None, *, root=None):
    root = Path(ROOT if root is None else root).resolve()
    snapshot = Path(root / "experiments/optimization-v2" if snapshot is None else snapshot).resolve()
    watched = set(SOURCES) | set(TOKENIZERS) | set(INPUTS.values()) | set(CALIBRATION_SOURCES)
    watched |= {ADAPTER_METADATA, TRAINING_MANIFEST, HISTORICAL_MANIFEST, "configs/optimization-v2.json",
                f"{HISTORY}/selection.json", "challenges/paging/manifest.json"}
    watched |= {f"{HISTORY}/{split}/{model}-{kind}.{extension}" for split in ("validation", "test")
                for model in MODELS for kind, extension in (("metadata", "json"), ("likelihood", "jsonl"))}
    before = {name: sha256(contained(root, name)) for name in watched}
    evidence_names = {f"benchmarks/{model}/{name}" for model in MODELS
                      for name in BENCH_FILES | {"artifact-manifest.json"}}
    evidence_names |= {f"calibration/{name}" for name in CALIBRATION_FILES}
    evidence_before = {name: sha256(contained(snapshot, name)) for name in evidence_names}
    verify_config(root)
    datasets = verify_datasets(root)
    identities, prompts = verify_history(root, datasets)
    benchmarks = {}
    for model in MODELS:
        folder = contained(snapshot, f"benchmarks/{model}")
        benchmarks[model] = verify_benchmark(folder, root, model, datasets, identities[model], prompts[model])
    calibration = verify_calibration(contained(snapshot, "calibration"), root, identities["qkvo-r8"])
    require(before == {name: sha256(contained(root, name)) for name in watched}, "Source/input changed during verification")
    require(evidence_before == {name: sha256(contained(snapshot, name)) for name in evidence_names},
            "Evidence changed during verification")
    for model in MODELS:
        verify_manifest(contained(snapshot, f"benchmarks/{model}"))
    require({p.name for p in contained(snapshot, "calibration").iterdir()} == CALIBRATION_FILES,
            "Calibration file coverage changed during verification")
    return {"ok": True, "schema_version": 1, "snapshot": str(snapshot),
            "requires_gpu": False, "gpu_inference_rerun": False, "selected": "qkvo-r8",
            "identity": identities["qkvo-r8"], "dataset_rows": COUNTS, "dataset_families": FAMILIES,
            "benchmarks": benchmarks, "total_equivalence_pairs": 672, "calibration": calibration,
            "limitations": ["Checks recorded evidence without rerunning GPU inference or training.",
                            "Checkpoint binaries are identified by historical digest metadata and are not loaded.",
                            "Calibration JSON permits only float/float tolerance of 1e-12 when bytes differ. Markdown remains exact."]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=ROOT / "experiments/optimization-v2")
    parser.add_argument("--output", type=Path, help="Save the JSON result to a new file")
    args = parser.parse_args(argv)
    try:
        if args.output:
            destination = args.output.resolve()
            require(not destination.exists(), "Output already exists and will not be overwritten")
            for subdirectory in ("benchmarks", "calibration"):
                require(not destination.is_relative_to((args.snapshot / subdirectory).resolve()),
                        "Output cannot be written inside benchmark/calibration evidence")
        result = verify(args.snapshot)
    except (OSError, ValueError, KeyError, TypeError, OverflowError, RuntimeError) as exc:
        result = {"ok": False, "requires_gpu": False, "gpu_inference_rerun": False,
                  "errors": [str(exc)]}
    rendered = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.output and not args.output.exists():
        try:
            destination = args.output.resolve()
            require(all(not destination.is_relative_to((args.snapshot / p).resolve())
                        for p in ("benchmarks", "calibration")), "Output would alter evidence")
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("x", encoding="utf-8", newline="\n") as handle:
                handle.write(rendered)
        except (OSError, ValueError) as exc:
            result = {"ok": False, "requires_gpu": False, "gpu_inference_rerun": False,
                      "errors": [*result.get("errors", []), str(exc)]}
            rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    print(rendered, end="")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
