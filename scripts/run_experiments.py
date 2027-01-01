"""Run a predeclared serial experiment matrix using the current interpreter."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from minimind_lab.runtime import sha256, write_json


def execute(arguments):
    print("Running " + " ".join(map(str, arguments)), flush=True)
    subprocess.run([sys.executable, *map(str, arguments)], cwd=ROOT, check=True)


def verify_completed_run(target, config_path, weights_hash):
    config = json.loads(Path(config_path).read_text(encoding="utf-8-sig"))
    status = json.loads((target / "status.json").read_text(encoding="utf-8"))
    manifest = json.loads((target / "manifest.json").read_text(encoding="utf-8"))
    record = json.loads((target / "adapter.json").read_text(encoding="utf-8"))
    if status.get("complete") is not True or status.get("completed_epochs") != config["epochs"] or status.get("requested_epochs") != config["epochs"]:
        raise ValueError(f"Incomplete candidate: {target.name}")
    if manifest.get("config") != config or record.get("config") != config:
        raise ValueError(f"Candidate config mismatch: {target.name}")
    if manifest.get("base_sha256") != weights_hash or record.get("base_sha256") != weights_hash:
        raise ValueError(f"Candidate base mismatch: {target.name}")
    for split in ("train", "validation", "test"):
        if manifest["data_hashes"][split] != sha256(ROOT / "data" / f"{split}.jsonl"):
            raise ValueError(f"Candidate data mismatch: {target.name}/{split}")
    digest = sha256(target / "adapter.pt")
    if digest != record.get("adapter_sha256") or digest != status.get("adapter_sha256"):
        raise ValueError(f"Candidate adapter mismatch: {target.name}")
    if not isinstance(record.get("validation_nll"), (int, float)) or not math.isfinite(record["validation_nll"]):
        raise ValueError(f"Invalid candidate validation score: {target.name}")
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", required=True)
    parser.add_argument("--output", default=str(ROOT / "runs" / "main"))
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--phase", choices=("train", "evaluate", "all"), default="all")
    parser.add_argument("--reuse-completed", action="store_true")
    args = parser.parse_args()
    output = Path(args.output).resolve()
    names = ("qo-r4", "qo-r8", "qkvo-r8")
    weights_hash = sha256(args.weights)
    for name in names:
        target = output / name
        if args.phase in ("train", "all"):
            status = target / "status.json"
            if args.reuse_completed and status.exists() and json.loads(status.read_text())["complete"]:
                verify_completed_run(target, ROOT / "configs" / f"{name}.json", weights_hash)
                continue
            execute(["-m", "minimind_lab.training", "--weights", args.weights, "--config",
                     ROOT / "configs" / f"{name}.json", "--output", target, "--device", args.device])
    if args.phase in ("evaluate", "all"):
        # Preserve every existing selection and prediction set, including partial runs.
        for name in ("selection.json", "validation", "test", "validation-report", "test-report"):
            if (output / name).exists():
                raise FileExistsError(f"Evaluation evidence already exists: {output / name}")
        # Selection happens before any test prediction. This file records the decision.
        records = {name: verify_completed_run(output / name, ROOT / "configs" / f"{name}.json", weights_hash) for name in names}
        selected = min(names, key=lambda name: records[name]["validation_nll"])
        decision = {"criterion": "lowest validation answer+EOS token NLL", "selected": selected,
                    "candidates": {name: {"validation_nll": records[name]["validation_nll"],
                                           "epoch": records[name]["epoch"],
                                           "adapter_sha256": records[name]["adapter_sha256"]} for name in names},
                    "test_sha256": sha256(ROOT / "data" / "test.jsonl"),
                    "test_used_for_selection": False,
                    "ablation": "qo-r4 vs qo-r8 isolates rank; qo-r8 vs qkvo-r8 changes targets and parameter count"}
        write_json(output / "selection.json", decision)
        for split, tokens in (("validation", 0), ("test", 6)):
            command = ["-m", "minimind_lab.evaluate", "--weights", args.weights, "--split", split,
                       "--output", output / split, "--device", args.device, "--greedy-tokens", tokens,
                       "--experiment", "base=base"]
            for name in names:
                command += ["--experiment", f"{name}={output / name / 'adapter.pt'}"]
            execute(command)
            report = ["-m", "minimind_lab.report", "--output", output / f"{split}-report"]
            for path in sorted((output / split).glob("*.jsonl")):
                report += ["--input", path]
            execute(report)


if __name__ == "__main__":
    main()
