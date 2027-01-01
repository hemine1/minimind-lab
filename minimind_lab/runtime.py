"""Explicit local model loading, tokenization, and provenance."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import platform
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "vendor" / "minimind" / "model"


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8", newline="\n")
    temporary.replace(path)


def write_jsonl(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n" for row in rows), encoding="utf-8", newline="\n")


def seed_everything(seed):
    import torch
    random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.benchmark = False
    # SDPA and CUDA reductions may still vary. Environment metadata states this.


def model_classes():
    spec = importlib.util.spec_from_file_location("cslab_vendor_minimind", VENDOR / "model_minimind.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.MiniMindConfig, module.MiniMindForCausalLM


def load_tokenizer():
    from transformers import AutoTokenizer
    return AutoTokenizer.from_pretrained(str(VENDOR), local_files_only=True, trust_remote_code=False)


def resolve_dtype(name, device):
    import torch
    if name not in {"float32", "float16", "bfloat16"}:
        raise ValueError("unsupported dtype")
    if device.startswith("cuda"):
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA requested but unavailable")
        if name == "bfloat16" and not torch.cuda.is_bf16_supported():
            raise RuntimeError("bfloat16 unsupported, select float16 or float32 explicitly")
    elif name != "float32":
        raise ValueError("CPU runtime requires float32")
    return getattr(torch, name)


def load_model(weights, device="cuda", dtype="bfloat16"):
    import torch
    weights = Path(weights)
    if not weights.is_file():
        raise FileNotFoundError("Pass an existing trusted MiniMind full_sft_768.pth with --weights")
    resolve_dtype(dtype, device)
    config_cls, model_cls = model_classes()
    config = config_cls(hidden_size=768, num_hidden_layers=8, use_moe=False)
    model = model_cls(config)
    state = torch.load(weights, map_location="cpu", weights_only=True)
    if not isinstance(state, dict) or not state:
        raise ValueError("Expected a nonempty state_dict")
    # Earlier upstream checkpoints saved nonpersistent rotary buffers. Their
    # exact recomputable names are the only tolerated extra state entries.
    removed = []
    for key in ("model.freqs_cos", "model.freqs_sin"):
        if key in state and key not in model.state_dict():
            removed.append(key)
            del state[key]
    model.load_state_dict(state, strict=True)
    del state
    model.to(device=device)  # Keep frozen weights fp32, use autocast explicitly.
    model.eval()
    return model, load_tokenizer(), {"ignored_recomputed_buffers": removed}


def chat_prefix(tokenizer, row):
    from .data import render_prompt
    text = tokenizer.apply_chat_template(
        [{"role": "user", "content": render_prompt(row)}],
        tokenize=False, add_generation_prompt=True,
    )
    return tokenizer.encode(text, add_special_tokens=False)


def encode_example(tokenizer, row, max_length):
    prefix = chat_prefix(tokenizer, row)
    target = tokenizer.encode(row["answer"], add_special_tokens=False) + [tokenizer.eos_token_id]
    ids = prefix + target
    if len(ids) > max_length:
        raise ValueError(f"{row['id']} needs {len(ids)} tokens, max_length={max_length}. Truncation is disabled.")
    return {"input_ids": ids, "labels": [-100] * len(prefix) + target}


def collate_examples(examples, pad_id):
    import torch
    if not examples:
        raise ValueError("empty batch")
    width = max(len(ex["input_ids"]) for ex in examples)
    ids, labels, masks = [], [], []
    for ex in examples:
        missing = width - len(ex["input_ids"])
        ids.append(ex["input_ids"] + [pad_id] * missing)
        labels.append(ex["labels"] + [-100] * missing)
        masks.append([1] * len(ex["input_ids"]) + [0] * missing)
    return {"input_ids": torch.tensor(ids), "labels": torch.tensor(labels),
            "attention_mask": torch.tensor(masks)}


def source_hashes():
    paths = list((ROOT / "minimind_lab").glob("*.py")) + list(VENDOR.glob("*"))
    return {str(p.relative_to(ROOT)).replace("\\", "/"): sha256(p) for p in sorted(paths) if p.is_file()}


def compatibility_hashes():
    return {name: digest for name, digest in source_hashes().items()
            if name.startswith("vendor/") or name == "minimind_lab/lora.py"}


def environment():
    import torch
    import transformers
    try:
        gpu = subprocess.run(["nvidia-smi", "--query-gpu=name,driver_version,memory.total",
                              "--format=csv,noheader"], capture_output=True, text=True, timeout=15).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        gpu = None
    return {"python": sys.version, "platform": platform.platform(),
            "torch": torch.__version__, "transformers": transformers.__version__,
            "cuda_runtime": torch.version.cuda, "cuda_available": torch.cuda.is_available(),
            "gpu": gpu, "cpu": platform.processor(),
            "cuda_determinism": "Seeded, bitwise determinism across hardware is not guaranteed",
            "threads": torch.get_num_threads(), "source_hashes": source_hashes()}


def autocast(device, dtype):
    from contextlib import nullcontext
    import torch
    return torch.autocast(device_type="cuda", dtype=resolve_dtype(dtype, device)) if device.startswith("cuda") and dtype != "float32" else nullcontext()
