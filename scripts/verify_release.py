"""Verify the published evidence from a source checkout without a GPU."""
import argparse
import json
import math
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from minimind_lab.data import audit_dataset, load_rows
from minimind_lab.report import load_experiments, write_report
from minimind_lab.runtime import sha256, write_json

NAMES = ("qo-r4", "qo-r8", "qkvo-r8")
EVALUATION_SOURCES = ("minimind_lab/evaluate.py", "minimind_lab/runtime.py",
    "minimind_lab/data.py", "minimind_lab/lora.py", "minimind_lab/metrics.py",
    "minimind_lab/report.py", "vendor/minimind/model/__init__.py",
    "vendor/minimind/model/model_minimind.py", "vendor/minimind/model/tokenizer.json",
    "vendor/minimind/model/tokenizer_config.json")
VENDOR_SOURCES = tuple(name for name in EVALUATION_SOURCES if name.startswith("vendor/"))
TRAINING_SOURCES = ("minimind_lab/data.py", "minimind_lab/lora.py",
                    "minimind_lab/runtime.py", "minimind_lab/training.py", *VENDOR_SOURCES)
COMPATIBILITY_SOURCES = ("minimind_lab/lora.py", *VENDOR_SOURCES)


def finite(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def verify_metadata(snapshot, split, decision, base_hash):
    names = ("base", decision["selected"]) if split == "challenge" else ("base", *NAMES)
    source = ROOT / "challenges/paging/test.jsonl" if split == "challenge" else ROOT / "data" / f"{split}.jsonl"
    records = {}
    for name in names:
        metadata = read(snapshot / split / f"{name}-metadata.json")
        expected_split = "test" if split == "challenge" else split
        kind = "external_exploratory_challenge" if split == "challenge" else "group_heldout_main"
        for key, expected in {"name": name, "split": expected_split, "dataset_kind": kind,
                "data_sha256": sha256(source), "base_sha256": base_hash,
                "adapter_sha256": None if name == "base" else decision["candidates"][name]["adapter_sha256"],
                "seed": 42, "dtype": "bfloat16", "device": "cuda"}.items():
            require(metadata.get(key) == expected, f"Evaluation metadata mismatch: {split}/{name}/{key}")
        require(metadata.get("decoding") == {"do_sample": False, "max_new_tokens": 6 if split == "test" else 0, "use_cache": True}, f"Decoding mismatch: {split}/{name}")
        for relative in EVALUATION_SOURCES:
            require(metadata["environment"]["source_hashes"].get(relative) == sha256(ROOT / relative), f"Evaluation source mismatch: {split}/{name}/{relative}")
        records[name] = metadata
    expected_files = {f"{name}-metadata.json" for name in names}
    expected_files |= {f"{name}-likelihood.jsonl" for name in names}
    if split == "test":
        expected_files |= {f"{name}-generation.jsonl" for name in names}
    if split == "challenge":
        expected_files |= {"reference-solver.jsonl", "reference-solver-metadata.json"}
        solver = read(snapshot / split / "reference-solver-metadata.json")
        require(solver["data_sha256"] == sha256(source), "Solver data identity mismatch")
        require(solver["implementation_sha256"] == sha256(ROOT / "minimind_lab/paging.py"), "Solver source mismatch")
        require(solver["language_model"] is False and solver["uses_reference_labels_for_prediction"] is False, "Solver role mismatch")
        records["reference-solver"] = solver
    actual_files = {p.name for p in (snapshot / split).iterdir() if p.is_file()}
    require(actual_files == expected_files, f"Unexpected or missing evaluation files: {split}")
    return source, records


def verify_prediction_rows(rows, source, records, split):
    original = {row["id"]: row for row in load_rows(source)}
    grouped = {}
    for row in rows:
        mode = row["mode"]
        grouped.setdefault(mode, []).append(row)
        require(row["id"] in original, f"Unknown prediction ID: {mode}/{row['id']}")
        for field in ("family_id", "topic", "answer", "question", "choices"):
            require(row[field] == original[row["id"]][field], f"Prediction reference mismatch: {mode}/{row['id']}/{field}")
        if mode.endswith("-likelihood"):
            scores = row["option_scores"]
            require(set(scores) == set("ABCD") and all(finite(v) for v in scores.values()), f"Invalid option scores: {mode}")
            require(row["prediction"] == max("ABCD", key=scores.get), f"Option argmax mismatch: {mode}/{row['id']}")
        elif mode.endswith("-generation"):
            match = re.fullmatch(r"([ABCD])[。.!！]?", row["output"].strip())
            require(row["prediction"] == (match.group(1) if match else "INVALID"), f"Generation parser mismatch: {mode}/{row['id']}")
            require(type(row["token_count"]) is int and 0 <= row["token_count"] <= 6, f"Invalid generation budget: {mode}")
    expected_modes = set()
    for name in records:
        expected_modes.add(name if name == "reference-solver" else name + "-likelihood")
        if split == "test":
            expected_modes.add(name + "-generation")
    require(set(grouped) == expected_modes, f"Unexpected evaluation modes: {split}")
    for mode, predictions in grouped.items():
        ids = [row["id"] for row in predictions]
        require(len(ids) == len(set(ids)) and set(ids) == set(original), f"Prediction ID coverage mismatch: {split}/{mode}")
    return grouped


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def contained(root, name):
    target = (root / name).resolve()
    require(target.is_relative_to(root.resolve()), f"Manifest path escapes its root: {name}")
    return target


def verify(snapshot):
    audit = audit_dataset(ROOT / "data")
    require(audit["ok"], f"Dataset audit failed: {audit['errors']}")
    artifact_manifest = read(snapshot / "artifact-manifest.json")
    actual = {p.relative_to(snapshot).as_posix() for p in snapshot.rglob("*") if p.is_file() and p.name != "artifact-manifest.json"}
    require(actual == set(artifact_manifest["files"]), "Artifact manifest coverage mismatch")
    for name, digest in artifact_manifest["files"].items():
        require(sha256(contained(snapshot, name)) == digest, f"Published artifact digest mismatch: {name}")
    decision = read(snapshot / "selection.json")
    require(decision["test_used_for_selection"] is False, "Selection claims test use")
    require(set(decision["candidates"]) == set(NAMES), "Candidate set differs from declared protocol")
    require(all(finite(c["validation_nll"]) for c in decision["candidates"].values()), "Non-finite selection NLL")
    expected = min(NAMES, key=lambda name: decision["candidates"][name]["validation_nll"])
    require(decision["selected"] == expected, "Selection differs from its criterion")
    require(decision["test_sha256"] == sha256(ROOT / "data" / "test.jsonl"), "Test split differs from selection")
    base_hashes, training_times = set(), {}
    execution = read(snapshot / "execution.json")
    require(set(execution["training_invocation_end_epochs"]) == set(NAMES), "Invocation candidates mismatch")
    for name, selected in decision["candidates"].items():
        folder = snapshot / "training" / name
        manifest, status, adapter = [read(folder / f"{kind}.json") for kind in ("manifest", "status", "adapter")]
        history = read(folder / "history.json")
        require(status["complete"] is True, f"Incomplete candidate {name}")
        require(len(history) == status["completed_epochs"] == status["requested_epochs"] == manifest["config"]["epochs"], f"Epoch count mismatch: {name}")
        require([row["epoch"] for row in history] == list(range(1, len(history) + 1)), f"History epoch order mismatch: {name}")
        require(manifest["config"] == adapter["config"] == read(ROOT / "configs" / f"{name}.json"), f"Config mismatch: {name}")
        require(selected["adapter_sha256"] == adapter["adapter_sha256"] == status["adapter_sha256"], f"Adapter identity mismatch: {name}")
        require(selected["validation_nll"] == min(row["validation_nll"] for row in history), f"Checkpoint selection mismatch: {name}")
        require(all(finite(row["validation_nll"]) for row in history), f"Non-finite validation history: {name}")
        best = min(history, key=lambda row: row["validation_nll"])
        require(selected["validation_nll"] == adapter["validation_nll"] == status["best_validation_nll"] == best["validation_nll"], f"Best NLL mismatch: {name}")
        require(selected["epoch"] == adapter["epoch"] == best["epoch"], f"Best epoch mismatch: {name}")
        require(manifest["base_sha256"] == adapter["base_sha256"] and re.fullmatch(r"[0-9a-f]{64}", manifest["base_sha256"]), f"Training base identity mismatch: {name}")
        base_hashes.add(manifest["base_sha256"])
        require(adapter["targets"] == manifest["target_modules"], f"Adapter target mismatch: {name}")
        require(set(manifest["data_hashes"]) == {"train", "validation", "test"}, f"Training data hash coverage mismatch: {name}")
        require(set(manifest["training_source_hashes"]) == set(TRAINING_SOURCES), f"Training source hash coverage mismatch: {name}")
        require(set(adapter["compatibility_hashes"]) == set(COMPATIBILITY_SOURCES), f"Adapter compatibility hash coverage mismatch: {name}")
        for relative, digest in adapter["compatibility_hashes"].items():
            require(sha256(contained(ROOT, relative)) == digest, f"Adapter compatibility mismatch: {name}/{relative}")
        for split, digest in manifest["data_hashes"].items():
            require(sha256(ROOT / "data" / f"{split}.jsonl") == digest, f"Training data mismatch: {name}/{split}")
        require(adapter["data_hashes"] == manifest["data_hashes"], f"Adapter data identity mismatch: {name}")
        for relative, digest in manifest["training_source_hashes"].items():
            require(sha256(contained(ROOT, relative)) == digest, f"Measured training source differs: {relative}")
        ends = execution["training_invocation_end_epochs"][name]
        require(ends and ends == sorted(set(ends)) and 1 <= ends[0] and ends[-1] == len(history), f"Invalid invocation boundaries: {name}")
        start = 0
        for end in ends:
            values = [row["elapsed_seconds_this_invocation"] for row in history[start:end]]
            require(all(finite(v) and v >= 0 for v in values) and values == sorted(values), f"Invalid invocation timing: {name}")
            start = end
        training_times[name] = sum(history[end - 1]["elapsed_seconds_this_invocation"] for end in ends)
    require(len(base_hashes) == 1, "Candidates use different base identities")
    base_hash = base_hashes.pop()
    paging = ROOT / "challenges" / "paging"
    challenge_manifest = read(paging / "manifest.json")
    for name, record in challenge_manifest["files"].items():
        require(sha256(contained(paging, name)) == record["sha256"], f"Challenge digest mismatch: {name}")
    for name, record in challenge_manifest["source_files"].items():
        require(sha256(contained(ROOT, name)) == record["sha256"], f"Challenge source mismatch: {name}")
    counts = {}
    with tempfile.TemporaryDirectory(prefix="minimind-report-verification-") as temporary:
        for split in ("validation", "test", "challenge"):
            source, metadata = verify_metadata(snapshot, split, decision, base_hash)
            rows = load_experiments(sorted((snapshot / split).glob("*.jsonl")))
            verify_prediction_rows(rows, source, metadata, split)
            for path in (snapshot / split).glob("*.jsonl"):
                require(all(row["mode"] == path.stem for row in load_experiments([path])), f"Prediction filename/mode mismatch: {path}")
            regenerated = Path(temporary) / split
            report = write_report(rows, regenerated, csv_export=True)
            expected_report = snapshot / f"{split}-report"
            require(report == read(expected_report / "summary.json"), f"Statistical regeneration mismatch: {split}")
            for name, record in metadata.items():
                if name == "reference-solver":
                    require(record["summary"] == report["summaries"][name], "Solver summary mismatch")
                else:
                    methods = ("likelihood", "generation") if split == "test" else ("likelihood",)
                    require(set(record["summaries"]) == set(methods), f"Metadata summary modes mismatch: {split}/{name}")
                    for method in methods:
                        require(record["summaries"][method] == report["summaries"][name + "-" + method], f"Metadata summary mismatch: {split}/{name}/{method}")
            for filename in ("index.html", "summary.md", "predictions.csv"):
                require((regenerated / filename).read_text(encoding="utf-8-sig") == (expected_report / filename).read_text(encoding="utf-8-sig"), f"Report regeneration mismatch: {split}/{filename}")
            for mode, summary in report["summaries"].items():
                counts[mode + "/" + split] = {"rows": summary["count"], "families": summary["family_count"]}
    links = 0
    for path in [ROOT / "README.md", ROOT / "THIRD_PARTY_NOTICES.md", *(ROOT / "docs").glob("*.md")]:
        for match in re.finditer(r"\[[^]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8-sig")):
            target = match.group(1).strip("<>")
            if urlsplit(target).scheme or target.startswith("#"):
                continue
            filename = unquote(target.split("#")[0])
            require((path.parent / filename).exists(), f"Broken local Markdown link: {path.name} -> {target}")
            links += 1
    return {"ok": True, "dataset_rows": audit["counts"], "dataset_families": audit["family_counts"],
            "published_artifacts": len(artifact_manifest["files"]), "regenerated_reports": 3,
            "prediction_counts": counts, "checked_local_markdown_links": links,
            "selected": decision["selected"], "requires_gpu": False,
            "base_sha256": base_hash, "training_loop_seconds": training_times,
            "semantic_checks": ["training and evaluation identities", "checkpoint NLL and epoch",
                "evaluation source fingerprints and decoding", "prediction/data alignment and scoring",
                "metadata/report agreement", "solver role and source", "invocation timing boundaries"],
            "limitations": ["Binary model/adapters are checked by digest records only and are not in the source release",
                            "This check validates recorded evidence, without rerunning model training or GPU inference"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", default=str(ROOT / "experiments" / "local-3060-v1"))
    parser.add_argument("--output")
    args = parser.parse_args()
    result = verify(Path(args.snapshot))
    if args.output:
        write_json(args.output, result)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
