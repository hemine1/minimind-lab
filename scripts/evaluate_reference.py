"""Evaluate the exact paging solver from structured challenge inputs."""
import argparse
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from minimind_lab.data import load_rows
from minimind_lab.paging import solve_paging, naive_reference
from minimind_lab.metrics import summarize
from minimind_lab.runtime import sha256, write_json, write_jsonl


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--challenge", default=str(ROOT / "challenges" / "paging"))
    parser.add_argument("--output", default=str(ROOT / "runs" / "main" / "challenge"))
    args = parser.parse_args()
    source, output = Path(args.challenge), Path(args.output)
    target = output / "reference-solver.jsonl"
    if target.exists():
        raise FileExistsError(target)
    catalog = json.loads((source / "families.json").read_text(encoding="utf-8"))
    variants = {}
    for family in catalog["families"]:
        for variant in family["variants"]:
            variants[variant["id"]] = (family, variant["algorithm"])
    predictions = []
    for row in load_rows(source / "test.jsonl"):
        family, algorithm = variants[row["id"]]
        started = time.perf_counter()
        result = solve_paging(family["references"], family["frame_count"], algorithm)
        elapsed = (time.perf_counter() - started) * 1000
        reference = naive_reference(family["references"], family["frame_count"], algorithm)
        if result != reference:
            raise ValueError("Exact solver and independent reference disagree")
        matching = [choice for choice, value in row["choices"].items() if value == f"{result.faults}次"]
        if len(matching) != 1:
            raise ValueError("Missing or ambiguous numeric option")
        predictions.append({**{k: row[k] for k in ("id", "family_id", "topic", "answer", "question", "choices")},
                            "mode": "reference-solver", "prediction": matching[0],
                            "latency_ms": elapsed, "output": f"{algorithm} faults={result.faults}"})
    write_jsonl(target, predictions)
    write_json(output / "reference-solver-metadata.json", {"data_sha256": sha256(source / "test.jsonl"),
               "implementation_sha256": sha256(ROOT / "minimind_lab" / "paging.py"),
               "input_scope": "structured reference sequence, frame count and policy, same information as the rendered question",
               "language_model": False, "uses_reference_labels_for_prediction": False,
               "latency_scope": "CPU solver only, parsing and independent checking excluded, incomparable to model timing",
               "summary": summarize(predictions)})
    print(json.dumps(summarize(predictions), ensure_ascii=False))


if __name__ == "__main__":
    main()
