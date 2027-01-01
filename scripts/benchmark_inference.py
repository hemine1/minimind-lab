"""Paired, alternating-order benchmark of unchanged weights and decoding.

Validation rows measure performance. Test and challenge rows check equivalence
only. No labels influence inference, ordering, or the implementation choice.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import statistics
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from minimind_lab.data import load_rows
from minimind_lab.runtime import environment, seed_everything, sha256, write_json, write_jsonl


def percentile(values, fraction):
    values = sorted(values)
    position = (len(values) - 1) * fraction
    lower = math.floor(position)
    upper = math.ceil(position)
    return values[lower] + (values[upper] - values[lower]) * (position - lower)


def check_pair(reference, candidate):
    error = max(abs(reference["option_scores"][key] - candidate["option_scores"][key]) for key in "ABCD")
    finite = all(math.isfinite(row["option_scores"][key])
                 for row in (reference, candidate) for key in "ABCD")
    equal = all(reference[key] == candidate[key] for key in
                ("prediction", "output", "generation_prediction", "token_count", "prompt_tokens"))
    fields = ("option_scores", "prediction", "output", "generation_prediction", "token_count", "prompt_tokens")
    return {"equivalent": finite and equal and error <= 1e-5, "max_score_error": error,
            "reference": {key: reference[key] for key in fields},
            "candidate": {key: candidate[key] for key in fields},
            "reference_prediction": reference["prediction"],
            "candidate_prediction": candidate["prediction"],
            "reference_output": reference["output"], "candidate_output": candidate["output"],
            "reference_token_count": reference["token_count"],
            "candidate_token_count": candidate["token_count"]}


def snapshot_files(paths):
    return {str(path): sha256(path) for path in paths}


def require_unchanged(expected):
    if any(sha256(path) != digest for path, digest in expected.items()):
        raise RuntimeError("Benchmark source, data or model files changed during execution")


def run(args):
    import torch
    sources = ("minimind_lab/evaluate.py", "minimind_lab/fast_inference.py",
        "minimind_lab/runtime.py", "minimind_lab/lora.py", "minimind_lab/data.py",
        "vendor/minimind/model/model_minimind.py", "vendor/minimind/model/tokenizer.json",
        "vendor/minimind/model/tokenizer_config.json", "scripts/benchmark_inference.py")
    inputs = ("data/validation.jsonl", "data/test.jsonl", "challenges/paging/test.jsonl")
    adapter = None if args.adapter is None else Path(args.adapter)
    sidecar = None if adapter is None else adapter.with_suffix(".json")
    bound = [ROOT / path for path in (*sources, *inputs)] + [Path(args.weights)]
    if adapter is not None:
        bound += [adapter, sidecar]
    before = snapshot_files(bound)
    source_hashes = {path: before[str(ROOT / path)] for path in sources}
    input_hashes = {path: before[str(ROOT / path)] for path in inputs}
    from minimind_lab.evaluate import load_experiment_model, predict_one as reference
    from minimind_lab.fast_inference import predict_one as candidate

    device = torch.device(args.device)
    if device.type == "cuda":
        device = torch.device("cuda", torch.cuda.current_device() if device.index is None else device.index)
        torch.cuda.set_device(device)
    output = Path(args.output)
    if output.exists() and any(output.iterdir()):
        raise FileExistsError("Refusing to overwrite a benchmark")
    output.mkdir(parents=True, exist_ok=True)
    if args.repeats < 1:
        raise ValueError("repeats must be positive")
    seed_everything(42)
    torch.set_num_threads(4)
    rows = load_rows(ROOT / "data/validation.jsonl")
    env = environment()
    require_unchanged(before)
    model, tokenizer = load_experiment_model(args.weights, adapter, args.device, args.dtype)
    require_unchanged(before)
    functions = {"reference": reference, "shared_prefill": candidate}
    for _ in range(2):
        for function in functions.values():
            function(model, tokenizer, rows[0], args.device, args.dtype, greedy_tokens=6)
    timings, equivalence = [], []
    for repetition in range(args.repeats):
        for index, row in enumerate(rows):
            order = tuple(functions) if (index + repetition) % 2 == 0 else tuple(reversed(functions))
            results = {}
            for name in order:
                if args.device.startswith("cuda"):
                    torch.cuda.synchronize(device)
                    torch.cuda.reset_peak_memory_stats(device)
                start = time.perf_counter()
                result = functions[name](model, tokenizer, row, args.device, args.dtype, greedy_tokens=6)
                if args.device.startswith("cuda"):
                    torch.cuda.synchronize(device)
                wall_ms = (time.perf_counter() - start) * 1000
                results[name] = result
                timings.append({"id": row["id"], "family_id": row["family_id"],
                    "repetition": repetition, "implementation": name, "order": order.index(name),
                    "wall_ms": wall_ms,
                    "model_ms": result["latency_ms"] + result["generation_latency_ms"],
                    "prefill_ms": result["latency_ms"],
                    "generation_ms": result["generation_latency_ms"],
                    "prompt_tokens": result["prompt_tokens"], "token_count": result["token_count"],
                    "peak_allocated_bytes": torch.cuda.max_memory_allocated(device) if args.device.startswith("cuda") else None})
            equivalence.append({"split": "validation", "id": row["id"], "repetition": repetition,
                                **check_pair(results["reference"], results["shared_prefill"])})
        print(json.dumps({"repetition_completed": repetition + 1}), flush=True)
    for split, path in (("test", ROOT / "data/test.jsonl"),
                        ("challenge", ROOT / "challenges/paging/test.jsonl")):
        for row in load_rows(path):
            pair = {name: function(model, tokenizer, row, args.device, args.dtype, greedy_tokens=6)
                    for name, function in functions.items()}
            equivalence.append({"split": split, "id": row["id"],
                                **check_pair(pair["reference"], pair["shared_prefill"])})
        print(json.dumps({"equivalence_completed": split}), flush=True)
    summaries = {}
    for name in functions:
        selected = [row for row in timings if row["implementation"] == name]
        summaries[name] = {"count": len(selected),
            "wall_p50_ms": statistics.median(row["wall_ms"] for row in selected),
            "wall_p95_ms": percentile([row["wall_ms"] for row in selected], .95),
            "model_p50_ms": statistics.median(row["model_ms"] for row in selected),
            "serial_questions_per_second": len(selected) * 1000 / sum(row["wall_ms"] for row in selected),
            "peak_allocated_bytes": max((row["peak_allocated_bytes"] or 0) for row in selected) or None}
    require_unchanged(before)
    write_jsonl(output / "timings.jsonl", timings)
    write_jsonl(output / "equivalence.jsonl", equivalence)
    summary = {"schema_version": 1, "weights_sha256": before[str(Path(args.weights))],
        "adapter_sha256": before[str(adapter)] if adapter else None,
        "adapter_metadata_sha256": before[str(sidecar)] if sidecar else None,
        "device": args.device, "dtype": args.dtype,
        "environment": env, "source_hashes": source_hashes, "input_hashes": input_hashes,
        "identity": {"captured_before_loading": True, "checked_after_loading": True,
                     "checked_after_benchmark": True, "source_data_model_and_sidecar_bound": True},
        "protocol": {"timing_split": "validation", "repeats": args.repeats, "warmups_per_implementation": 2,
            "order": "alternating paired rows and repetitions", "greedy_tokens": 6,
            "temperature": None, "score_absolute_tolerance": 1e-5,
            "wall_scope": "tokenization, synchronized scoring and greedy generation, parsing; no model loading",
            "model_scope": "sum of synchronized prefill/scoring and decoding; no tokenization",
            "equivalence_splits": ["validation", "test", "challenge"],
            "labels_used_for_optimization": False, "weights_modified": False},
        "summaries": summaries,
        "wall_median_speedup": summaries["reference"]["wall_p50_ms"] / summaries["shared_prefill"]["wall_p50_ms"],
        "equivalence": {"pairs": len(equivalence),
            "all_equal": all(row["equivalent"] for row in equivalence),
            "max_score_error": max(row["max_score_error"] for row in equivalence)},
        "limitations": ["Single local GPU with desktop load and power management uncontrolled",
            "Latency reflects this fixed short single-request workload",
            "Equal outputs do not establish answer correctness",
            "No retraining, knowledge improvement, throughput batching, or cross-device guarantee"]}
    write_json(output / "summary.json", summary)
    write_json(output / "artifact-manifest.json", {"files": {p.name: sha256(p) for p in sorted(output.iterdir()) if p.is_file()}})
    print(json.dumps({"summaries": summaries, "wall_median_speedup": summary["wall_median_speedup"],
                      "equivalence": summary["equivalence"]}, indent=2), flush=True)
    if not summary["equivalence"]["all_equal"]:
        raise RuntimeError("Inference equivalence check failed, do not deploy this implementation")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", required=True)
    parser.add_argument("--adapter")
    parser.add_argument("--output", required=True)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--dtype", default="bfloat16")
    parser.add_argument("--repeats", type=int, default=3)
    run(parser.parse_args())


if __name__ == "__main__":
    main()
