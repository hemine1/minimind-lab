"""Frozen-set likelihood ranking and independent short greedy decoding."""
from __future__ import annotations

import argparse
import gc
import json
import re
import time
from pathlib import Path

from .runtime import (ROOT, autocast, chat_prefix, compatibility_hashes, environment, load_model,
                      seed_everything, sha256, write_json, write_jsonl)


def load_experiment_model(weights, adapter_path=None, device="cuda", dtype="bfloat16"):
    import torch
    from .lora import inject_lora, load_adapter_state_dict
    metadata = None
    if adapter_path is not None:
        adapter_path = Path(adapter_path)
        metadata = json.loads(adapter_path.with_suffix(".json").read_text(encoding="utf-8"))
        if metadata["base_sha256"] != sha256(weights):
            raise ValueError("Adapter was trained from different base weights")
        if metadata["adapter_sha256"] != sha256(adapter_path):
            raise ValueError("Adapter digest mismatch")
        if metadata.get("compatibility_hashes") != compatibility_hashes():
            raise ValueError("Model, tokenizer, or LoRA implementation differs from the adapter metadata")
    model, tokenizer, _ = load_model(weights, device, dtype)
    if metadata is not None:
        config = metadata["config"]
        targets = inject_lora(model, tuple(config["targets"]), config["rank"], config["alpha"], config["dropout"])
        if targets != metadata["targets"]:
            raise ValueError("Adapter target module mismatch")
        load_adapter_state_dict(model, torch.load(adapter_path, map_location="cpu", weights_only=True))
    model.eval()
    return model, tokenizer


def _synchronize(device):
    if device.startswith("cuda"):
        import torch
        torch.cuda.synchronize()


def parse_generation(text):
    text = text.strip()
    match = re.fullmatch(r"([ABCD])[。.!！]?", text)
    return match.group(1) if match else "INVALID"


def predict_one(model, tokenizer, row, device, dtype, greedy_tokens=6):
    import torch
    if greedy_tokens < 0 or greedy_tokens > 32:
        raise ValueError("greedy_tokens must be between 0 and 32")
    prefix = chat_prefix(tokenizer, row)
    if not prefix or len(prefix) + max(greedy_tokens, 1) > 512:
        raise ValueError("Prompt exceeds the supported 512-token experiment window")
    option_ids = [tokenizer.encode(c, add_special_tokens=False) for c in "ABCD"]
    if any(len(ids) != 1 for ids in option_ids):
        raise ValueError("Likelihood ranking requires each answer letter to be one token")
    ids = torch.tensor([prefix], device=device)
    _synchronize(device)
    started = time.perf_counter()
    with torch.inference_mode(), autocast(device, dtype):
        scores = model(ids, logits_to_keep=1).logits[0, -1].float().log_softmax(-1)
    option_scores = {c: float(scores[token[0]]) for c, token in zip("ABCD", option_ids)}
    _synchronize(device)
    likelihood_ms = (time.perf_counter() - started) * 1000
    prediction = max(option_scores, key=option_scores.get)
    output, generation_prediction, count, generation_ms = "", "DISABLED", 0, 0.0
    if greedy_tokens:
        _synchronize(device)
        started = time.perf_counter()
        with torch.inference_mode(), autocast(device, dtype):
            generated = model.generate(ids, max_new_tokens=greedy_tokens, do_sample=False,
                                       eos_token_id=tokenizer.eos_token_id, use_cache=True)
        _synchronize(device)
        generation_ms = (time.perf_counter() - started) * 1000
        new_ids = generated[0, len(prefix):].tolist()
        count = len(new_ids)
        output = tokenizer.decode(new_ids, skip_special_tokens=True)
        generation_prediction = parse_generation(output)
    return {"prediction": prediction, "option_scores": option_scores, "output": output,
            "generation_prediction": generation_prediction, "token_count": count,
            "latency_ms": likelihood_ms, "generation_latency_ms": generation_ms,
            "prompt_tokens": len(prefix)}


def evaluate(args):
    import torch
    from .data import audit_dataset, load_rows
    from .metrics import summarize
    seed_everything(42)
    torch.set_num_threads(4)
    challenge = getattr(args, "challenge_file", None)
    if challenge and args.split != "test":
        raise ValueError("An external challenge is test-only and cannot select a checkpoint")
    audit = audit_dataset(Path(args.data))
    if not audit.get("ok"):
        raise ValueError(f"Dataset audit failed: {audit.get('errors')}")
    source = Path(challenge) if challenge else Path(args.data) / f"{args.split}.jsonl"
    rows = load_rows(source)
    if any(row["split"] != args.split for row in rows):
        raise ValueError("Input row split differs from requested evaluation split")
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    base_hash = sha256(args.weights)
    env = environment()
    for specification in args.experiment:
        if "=" not in specification:
            raise ValueError("Use NAME=base or NAME=path/to/adapter.pt")
        name, path = specification.split("=", 1)
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", name):
            raise ValueError("Invalid experiment name")
        target = output / f"{name}-likelihood.jsonl"
        if target.exists():
            raise FileExistsError(f"Refusing to overwrite {target}")
        adapter = None if path == "base" else Path(path)
        if adapter:
            manifest_path = adapter.parent / "manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            sidecar = json.loads(adapter.with_suffix(".json").read_text(encoding="utf-8"))
            if manifest.get("config") != sidecar.get("config") or manifest.get("base_sha256") != sidecar.get("base_sha256"):
                raise ValueError("Adapter metadata conflicts with the training run manifest")
            if sidecar.get("data_hashes") != manifest.get("data_hashes"):
                raise ValueError("Adapter training data metadata conflicts with the run manifest")
            if not challenge and manifest["data_hashes"][args.split] != sha256(source):
                raise ValueError("Evaluation data differs from the pre-training split manifest")
        model, tokenizer = load_experiment_model(args.weights, adapter, args.device, args.dtype)
        # Warmup is excluded from recorded per-question latency.
        predict_one(model, tokenizer, rows[0], args.device, args.dtype, greedy_tokens=0)
        likelihood_rows, generated_rows = [], []
        for index, row in enumerate(rows):
            result = predict_one(model, tokenizer, row, args.device, args.dtype, args.greedy_tokens)
            common = {key: row[key] for key in ("id", "family_id", "topic", "answer")}
            common.update({"question": row["question"], "choices": row["choices"]})
            likelihood_rows.append({**common, "mode": name + "-likelihood",
                                    "prediction": result["prediction"], "option_scores": result["option_scores"],
                                    "latency_ms": result["latency_ms"], "prompt_tokens": result["prompt_tokens"]})
            if args.greedy_tokens:
                generated_rows.append({**common, "mode": name + "-generation",
                                       "prediction": result["generation_prediction"], "output": result["output"],
                                       "token_count": result["token_count"], "latency_ms": result["generation_latency_ms"]})
            if (index + 1) % 12 == 0:
                print(json.dumps({"mode": name, "done": index + 1, "total": len(rows)}), flush=True)
        write_jsonl(target, likelihood_rows)
        summaries = {"likelihood": summarize(likelihood_rows)}
        if generated_rows:
            write_jsonl(output / f"{name}-generation.jsonl", generated_rows)
            summaries["generation"] = summarize(generated_rows)
        write_json(output / f"{name}-metadata.json", {"name": name, "split": args.split,
                   "dataset_kind": "external_exploratory_challenge" if challenge else "group_heldout_main",
                   "data_sha256": sha256(source), "base_sha256": base_hash,
                   "adapter_sha256": sha256(adapter) if adapter else None,
                   "dtype": args.dtype, "device": args.device, "seed": 42,
                   "decoding": {"do_sample": False, "max_new_tokens": args.greedy_tokens, "use_cache": True},
                   "warmup": "one likelihood query per loaded model",
                   "latency_scope": "synchronized model execution only, tokenizer/file/model-loading excluded, batch1",
                   "environment": env, "summaries": summaries})
        print(json.dumps({"mode": name, "summaries": summaries}, ensure_ascii=False), flush=True)
        del model
        gc.collect()
        if args.device.startswith("cuda"):
            torch.cuda.empty_cache()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", required=True)
    parser.add_argument("--experiment", action="append", required=True)
    parser.add_argument("--data", default=str(ROOT / "data"))
    parser.add_argument("--split", choices=("validation", "test"), default="test")
    parser.add_argument("--challenge-file", help="Optional test-only external JSONL, reported as exploratory")
    parser.add_argument("--output", required=True)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--dtype", default="bfloat16")
    parser.add_argument("--greedy-tokens", type=int, default=6)
    evaluate(parser.parse_args())


if __name__ == "__main__":
    main()
