"""Token-normalized LoRA training with epoch-boundary recovery."""
from __future__ import annotations

import argparse
import json
import math
import random
import time
from pathlib import Path

from .runtime import (ROOT, autocast, collate_examples, compatibility_hashes, encode_example, environment,
                      load_model, seed_everything, sha256, write_json)


def token_loss(logits, labels):
    import torch.nn.functional as F
    shifted = labels[:, 1:].contiguous()
    count = int((shifted != -100).sum())
    if count == 0:
        raise ValueError("No supervised tokens in batch")
    loss = F.cross_entropy(logits[:, :-1, :].contiguous().float().view(-1, logits.size(-1)),
                           shifted.view(-1), ignore_index=-100, reduction="sum")
    return loss, count


def normalize_gradients(parameters, token_count):
    if token_count <= 0:
        raise ValueError("token_count must be positive")
    for param in parameters:
        if param.grad is not None:
            param.grad.div_(token_count)


def learning_rate(step, total_steps, peak, warmup_ratio):
    warmup = int(total_steps * warmup_ratio)
    if warmup and step < warmup:
        return peak * (step + 1) / warmup
    progress = (step - warmup) / max(total_steps - warmup - 1, 1)
    return peak * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * min(progress, 1))))


def validation_loss(model, encoded, pad_id, device, dtype, batch_size):
    import torch
    model.eval()
    total_loss, total_tokens = 0.0, 0
    with torch.inference_mode():
        for start in range(0, len(encoded), batch_size):
            batch = {k: v.to(device) for k, v in collate_examples(encoded[start:start + batch_size], pad_id).items()}
            labels = batch.pop("labels")
            with autocast(device, dtype):
                loss, count = token_loss(model(**batch).logits, labels)
            total_loss += float(loss)
            total_tokens += count
    return total_loss / total_tokens


def atomic_torch_save(path, value):
    import torch
    path = Path(path)
    temporary = path.with_suffix(path.suffix + ".tmp")
    torch.save(value, temporary)
    temporary.replace(path)


def train(args):
    import torch
    from .data import audit_dataset, load_rows
    from .lora import inject_lora, adapter_state_dict, load_adapter_state_dict, trainable_parameters

    config = json.loads(Path(args.config).read_text(encoding="utf-8-sig"))
    required = {"name", "seed", "rank", "alpha", "targets", "dropout", "epochs",
                "batch_size", "accumulation_steps", "max_length", "learning_rate",
                "warmup_ratio", "grad_clip", "dtype"}
    if set(config) != required:
        raise ValueError(f"Config keys differ: {set(config) ^ required}")
    for key in ("epochs", "batch_size", "accumulation_steps", "max_length", "rank"):
        if not isinstance(config[key], int) or isinstance(config[key], bool) or config[key] < 1:
            raise ValueError(f"{key} must be a positive integer")
    if not 0 <= config["warmup_ratio"] < 1 or not 0 <= config["dropout"] < 1:
        raise ValueError("Invalid warmup or dropout")
    if not all(math.isfinite(config[k]) and config[k] > 0 for k in ("alpha", "learning_rate", "grad_clip")):
        raise ValueError("Invalid training scalar")
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    if (output / "manifest.json").exists() and not args.resume:
        raise FileExistsError("Run already exists. Use a new output directory or --resume")
    audit = audit_dataset(Path(args.data))
    if not audit.get("ok"):
        raise ValueError(f"Dataset audit failed: {audit.get('errors')}")
    data_paths = {s: Path(args.data) / f"{s}.jsonl" for s in ("train", "validation", "test")}
    input_hashes = {s: sha256(path) for s, path in data_paths.items()}
    base_hash = sha256(args.weights)
    old_manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8")) if args.resume else None
    if old_manifest and any((old_manifest["config"] != config, old_manifest["data_hashes"] != input_hashes, old_manifest["base_sha256"] != base_hash)):
        raise ValueError("Resume config, dataset, or base weights differ")
    seed_everything(config["seed"])
    torch.set_num_threads(4)
    model, tokenizer, loading = load_model(args.weights, args.device, config["dtype"])
    targets = inject_lora(model, tuple(config["targets"]), config["rank"], config["alpha"], config["dropout"])
    parameters = trainable_parameters(model)
    train_rows = load_rows(data_paths["train"])
    valid_rows = load_rows(data_paths["validation"])
    encoded = [encode_example(tokenizer, row, config["max_length"]) for row in train_rows]
    valid_encoded = [encode_example(tokenizer, row, config["max_length"]) for row in valid_rows]
    optimizer = torch.optim.AdamW(parameters, lr=config["learning_rate"], weight_decay=0.01)
    scaler = torch.amp.GradScaler("cuda", enabled=args.device.startswith("cuda") and config["dtype"] == "float16")
    micro_per_epoch = math.ceil(len(encoded) / config["batch_size"])
    total_steps = math.ceil(micro_per_epoch / config["accumulation_steps"]) * config["epochs"]
    start_epoch, global_step, best = 0, 0, math.inf
    history = []
    env = environment()
    training_sources = {k: v for k, v in env["source_hashes"].items()
                        if k.startswith("vendor/") or k in {"minimind_lab/training.py", "minimind_lab/runtime.py",
                            "minimind_lab/lora.py", "minimind_lab/data.py"}}
    if old_manifest and old_manifest["training_source_hashes"] != training_sources:
        raise ValueError("Source changed since checkpoint, create a separate experiment")
    identity = {"config": config, "data_hashes": input_hashes,
                "base_sha256": base_hash, "training_source_hashes": training_sources}
    manifest = {"schema_version": 1, "config": config, "data_hashes": input_hashes,
                "training_source_hashes": training_sources,
                "base_sha256": base_hash, "base_filename": Path(args.weights).name,
                "environment": env, "loading": loading, "data_audit": audit,
                "target_modules": targets, "trainable_parameters": sum(p.numel() for p in parameters),
                "total_parameters": sum(p.numel() for p in model.parameters()),
                "train_rows": len(encoded), "validation_rows": len(valid_encoded),
                "longest_train_tokens": max(len(e["input_ids"]) for e in encoded),
                "selection": "lowest validation answer+EOS token NLL, test never used",
                "resume_scope": "epoch boundaries only, optimizer/scaler/Python/Torch/CUDA RNG restored"}
    if args.resume:
        checkpoint = torch.load(output / "latest.pt", map_location="cpu", weights_only=True)
        if checkpoint.get("identity") != identity:
            raise ValueError("Checkpoint identity differs from this run's config, inputs, or source")
        published = json.loads((output / "adapter.json").read_text(encoding="utf-8"))
        if published.get("adapter_sha256") != sha256(output / "adapter.pt"):
            raise ValueError("Published best adapter digest mismatch")
        if published.get("config") != config or published.get("base_sha256") != base_hash or published.get("compatibility_hashes") != compatibility_hashes():
            raise ValueError("Published best adapter identity mismatch")
        if published.get("data_hashes") != input_hashes:
            raise ValueError("Published best adapter training data mismatch")
        if not isinstance(checkpoint.get("epoch"), int) or not 1 <= checkpoint["epoch"] <= config["epochs"]:
            raise ValueError("Invalid epoch-boundary checkpoint")
        if checkpoint.get("best") != published.get("validation_nll"):
            raise ValueError("Published best validation score differs from checkpoint")
        load_adapter_state_dict(model, checkpoint["adapter"])
        optimizer.load_state_dict(checkpoint["optimizer"])
        scaler.load_state_dict(checkpoint["scaler"])
        start_epoch, global_step, best = checkpoint["epoch"], checkpoint["global_step"], checkpoint["best"]
        history = checkpoint["history"]
        random.setstate(checkpoint["python_rng"])
        torch.set_rng_state(checkpoint["torch_rng"])
        if args.device.startswith("cuda"):
            torch.cuda.set_rng_state_all(checkpoint["cuda_rng"])
    else:
        write_json(output / "manifest.json", manifest)
        print(json.dumps({"name": config["name"], "trainable_parameters": manifest["trainable_parameters"],
                          "max_tokens": manifest["longest_train_tokens"]}), flush=True)
    if args.device.startswith("cuda"):
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.synchronize()
    started = time.perf_counter()
    for epoch in range(start_epoch, config["epochs"]):
        order = list(range(len(encoded)))
        random.Random(config["seed"] + epoch).shuffle(order)
        model.train()
        optimizer.zero_grad(set_to_none=True)
        epoch_loss, epoch_tokens, window_tokens = 0.0, 0, 0
        for micro, offset in enumerate(range(0, len(order), config["batch_size"])):
            examples = [encoded[i] for i in order[offset:offset + config["batch_size"]]]
            batch = {k: v.to(args.device) for k, v in collate_examples(examples, tokenizer.pad_token_id).items()}
            labels = batch.pop("labels")
            with autocast(args.device, config["dtype"]):
                loss, count = token_loss(model(**batch).logits, labels)
            if not bool(torch.isfinite(loss)):
                raise FloatingPointError("Nonfinite loss, run stopped without publishing an adapter")
            scaler.scale(loss).backward()
            epoch_loss += float(loss.detach())
            epoch_tokens += count
            window_tokens += count
            if (micro + 1) % config["accumulation_steps"] == 0 or micro + 1 == micro_per_epoch:
                scaler.unscale_(optimizer)
                normalize_gradients(parameters, window_tokens)
                grad_norm = torch.nn.utils.clip_grad_norm_(parameters, config["grad_clip"], error_if_nonfinite=True)
                lr = learning_rate(global_step, total_steps, config["learning_rate"], config["warmup_ratio"])
                for group in optimizer.param_groups:
                    group["lr"] = lr
                scaler.step(optimizer)
                scaler.update()
                optimizer.zero_grad(set_to_none=True)
                global_step += 1
                window_tokens = 0
        valid_loss = validation_loss(model, valid_encoded, tokenizer.pad_token_id, args.device, config["dtype"], config["batch_size"])
        event = {"epoch": epoch + 1, "optimizer_steps": global_step, "train_nll": epoch_loss / epoch_tokens,
                 "validation_nll": valid_loss, "last_lr": lr, "last_gradient_norm": float(grad_norm),
                 "supervised_tokens": epoch_tokens, "elapsed_seconds_this_invocation": time.perf_counter() - started}
        if args.device.startswith("cuda"):
            event["peak_allocated_bytes"] = torch.cuda.max_memory_allocated()
            event["peak_reserved_bytes"] = torch.cuda.max_memory_reserved()
        history.append(event)
        if valid_loss < best:
            best = valid_loss
            atomic_torch_save(output / "adapter.pt", adapter_state_dict(model))
            write_json(output / "adapter.json", {"config": config, "base_sha256": base_hash,
                       "data_hashes": input_hashes,
                       "compatibility_hashes": compatibility_hashes(),
                       "epoch": epoch + 1, "validation_nll": best, "targets": targets,
                       "adapter_sha256": sha256(output / "adapter.pt")})
        atomic_torch_save(output / "latest.pt", {"identity": identity, "adapter": adapter_state_dict(model),
                    "optimizer": optimizer.state_dict(), "scaler": scaler.state_dict(),
                    "epoch": epoch + 1, "global_step": global_step, "best": best,
                    "history": history, "python_rng": random.getstate(), "torch_rng": torch.get_rng_state(),
                    "cuda_rng": torch.cuda.get_rng_state_all() if args.device.startswith("cuda") else []})
        write_json(output / "history.json", history)
        print(json.dumps(event), flush=True)
        if args.stop_after_epoch and epoch + 1 >= args.stop_after_epoch:
            break
    write_json(output / "status.json", {"completed_epochs": len(history), "requested_epochs": config["epochs"],
               "best_validation_nll": best, "complete": len(history) == config["epochs"],
               "adapter_sha256": sha256(output / "adapter.pt")})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--data", default=str(ROOT / "data"))
    parser.add_argument("--output", required=True)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--stop-after-epoch", type=int)
    train(parser.parse_args())


if __name__ == "__main__":
    main()
