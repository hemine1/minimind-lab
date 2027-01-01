"""Exercise a running local workbench with real model and verified-tool calls."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from minimind_lab.runtime import sha256, write_json


def run(port, output):
    if not 1 <= port <= 65535:
        raise ValueError("port must be between 1 and 65535")
    output = Path(output)
    if output.exists():
        raise FileExistsError(output)
    origin = f"http://127.0.0.1:{port}"

    def request(path, payload=None):
        data = None if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers = {"Origin": origin, "Content-Type": "application/json"}
        started = time.perf_counter()
        with urlopen(Request(origin + path, data=data, headers=headers), timeout=120) as response:
            body = response.read()
            value = json.loads(body) if "application/json" in response.headers.get("Content-Type", "") else body.decode("utf-8")
            return {"status": response.status, "client_wall_ms": (time.perf_counter() - started) * 1000,
                    "response": value}

    home = request("/")
    if home["status"] != 200 or "__CSP_NONCE__" in home["response"]:
        raise ValueError("workbench home failed")
    models, examples = request("/api/models"), request("/api/examples")
    public = examples["response"]["examples"]
    if any(set(row) != {"id", "topic", "question", "choices"} for row in public):
        raise ValueError("demo examples exposed unexpected fields")
    # Fixed historical failing case. Reference labels are never sent to the server.
    sample = next(row for row in public if row["id"] == "scheduling.006.v1")
    predictions = {}
    for name in ("base", "qkvo-r8"):
        payload = {"model": name, "question": sample["question"], "choices": sample["choices"]}
        response = request("/api/predict", payload)
        if response["response"]["reliability"]["accepted"]:
            raise ValueError("fixed acceptance case unexpectedly endorsed")
        predictions[name] = {"request": payload, **response}

    catalog = json.loads((ROOT / "challenges/paging/families.json").read_text(encoding="utf-8"))
    expected = {row["id"]: row for row in map(json.loads,
        (ROOT / "challenges/paging/test.jsonl").read_text(encoding="utf-8").splitlines())}
    tool_results = []
    for family in catalog["families"]:
        for variant in family["variants"]:
            payload = {"algorithm": variant["algorithm"], "frame_count": family["frame_count"],
                       "references": family["references"]}
            response = request("/api/tool/paging", payload)
            result = response["response"]
            if result["mode"] != "verified-tool" or result["verification"]["passed"] is not True:
                raise ValueError("unverified tool response")
            row = expected[variant["id"]]
            matches = [key for key, value in row["choices"].items() if value == f"{result['faults']}次"]
            correct = len(matches) == 1 and matches[0] == row["answer"]
            if not correct:
                raise ValueError("tool challenge mismatch")
            tool_results.append({"id": row["id"], "faults": result["faults"],
                "algorithm": result["algorithm"], "steps_checked": result["verification"]["steps_checked"],
                "correct": correct})
    paths = ("minimind_lab/assistant_demo.py", "minimind_lab/assisted.py",
        "minimind_lab/fast_inference.py", "minimind_lab/calibration.py", "web/assistant.html",
        "scripts/accept_workbench.py", "challenges/paging/families.json",
        "challenges/paging/test.jsonl", "experiments/optimization-v2/calibration/calibration.json")
    record = {"ok": True, "origin": origin, "models": models["response"], "example_count": len(public),
        "home": {"status": home["status"], "nonce_replaced": True},
        "fixed_model_case": {"id": sample["id"], "reference_answer": "A", "predictions": predictions,
            "selection_rule": "repeat the historical acceptance failure without choosing a favorable case",
            "aggregate_accuracy_claim": False},
        "tool": {"count": len(tool_results), "all_correct": True, "results": tool_results,
            "reference_labels_sent_to_service": False, "language_model": False},
        "source_sha256": {path: sha256(ROOT / path) for path in paths},
        "limitations": ["One model example is a live integration check, not an accuracy estimate",
            "Tool inputs are structured parameters from the challenge catalog",
            "Visual layout is reviewed separately", "Client latency includes loading and is not a benchmark"]}
    write_json(output, record)
    print(json.dumps({"ok": True, "tool_requests": len(tool_results),
        "model_requests": len(predictions), "output": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    run(args.port, args.output)
