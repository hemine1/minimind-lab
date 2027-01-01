"""Batch-one vendor inference with one shared prefill and unconstrained greedy decoding.

The result includes every field from evaluate.predict_one. ``latency_ms`` covers
the cached prefill and float32 full-vocabulary log-softmax ranking, including
validation and score transfer to the host. ``generation_latency_ms`` covers
incremental generation from those existing logits, including token selection,
EOS checks, cache validation, and host token transfer. It excludes the shared
prefill. ``total_latency_ms`` is the sum of these synchronized phases.
``tokens_per_second`` divides generated tokens, including EOS, by that sum.
Tokenization, input validation and placement, model loading, and text decoding
are excluded. Training mode is rejected without changing any module's mode.

This implementation targets the checked-in vendor's list of per-layer GQA K/V
pairs. It uses the public model forward and never reads row reference answers.
"""
from __future__ import annotations

from collections.abc import Sequence
from numbers import Integral
import time

import torch

from .evaluate import parse_generation
from .runtime import autocast, chat_prefix, resolve_dtype


def _integer(value, name, minimum, maximum):
    if isinstance(value, bool) or not isinstance(value, Integral):
        raise ValueError(f"{name} must be an integer between {minimum} and {maximum}")
    if not minimum <= value <= maximum:
        raise ValueError(f"{name} must be between {minimum} and {maximum}")
    return int(value)


def _token_ids(values, name, vocab_size):
    if not isinstance(values, Sequence) or isinstance(values, (str, bytes)):
        raise ValueError(f"{name} must be a sequence of token IDs")
    return [_integer(value, name, 0, vocab_size - 1) for value in values]


def _device(device, dtype):
    if not isinstance(device, (str, torch.device)):
        raise ValueError("device must be a CPU or CUDA device")
    try:
        target = torch.device(device)
    except (RuntimeError, ValueError) as exc:
        raise ValueError("device must be a CPU or CUDA device") from exc
    if target.type not in {"cpu", "cuda"}:
        raise ValueError("Only CPU and CUDA devices are supported")
    if not isinstance(dtype, str) or dtype not in {"float32", "float16", "bfloat16"}:
        raise ValueError("dtype must be float32, float16, or bfloat16")
    if target.type == "cpu":
        if target.index not in (None, 0):
            raise ValueError("CPU device index must be omitted or zero")
        target = torch.device("cpu")
    elif not torch.cuda.is_available():
        raise RuntimeError("CUDA requested but unavailable")
    else:
        index = target.index if target.index is not None else torch.cuda.current_device()
        if index >= torch.cuda.device_count():
            raise ValueError("CUDA device index is out of range")
        target = torch.device("cuda", index)
    # Match runtime's precision policy. Check bfloat16 on the requested GPU.
    if target.type == "cuda":
        with torch.cuda.device(target):
            resolve_dtype(dtype, str(target))
    else:
        resolve_dtype(dtype, str(target))
    return target


def _synchronize(device):
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def _model_layout(model, device, dtype):
    if not isinstance(model, torch.nn.Module):
        raise ValueError("model must be a torch.nn.Module with the vendor forward interface")
    if any(module.training for module in model.modules()):
        raise ValueError("Training mode is unsupported. Call model.eval() before inference")
    for tensor in (*model.parameters(), *model.buffers()):
        if tensor.device != device:
            raise ValueError("Model parameters and buffers must be on the requested device")
        if tensor.is_floating_point() and dtype == "float32" and tensor.dtype != torch.float32:
            raise ValueError("float32 inference requires float32 model parameters and buffers")
    config = getattr(model, "config", None)
    names = ("vocab_size", "max_position_embeddings", "num_hidden_layers",
             "num_attention_heads", "head_dim")
    values = {}
    for name in names:
        value = getattr(config, name, None)
        if isinstance(value, bool) or not isinstance(value, Integral) or value <= 0:
            raise ValueError(f"model.config.{name} must be a positive integer")
        values[name] = int(value)
    heads = getattr(config, "num_key_value_heads", None)
    heads = values["num_attention_heads"] if heads is None else heads
    if (isinstance(heads, bool) or not isinstance(heads, Integral) or heads <= 0
            or values["num_attention_heads"] % heads):
        raise ValueError("Invalid model.config.num_key_value_heads for GQA")
    values["num_key_value_heads"] = int(heads)
    return values


def _forward(model, ids, past, length, layout):
    outputs = model(input_ids=ids, past_key_values=past, use_cache=True, logits_to_keep=1)
    logits = getattr(outputs, "logits", None)
    if (not isinstance(logits, torch.Tensor) or not logits.is_floating_point()
            or logits.shape != (1, 1, layout["vocab_size"]) or logits.device != ids.device):
        raise ValueError("forward must return floating logits shaped (1, 1, vocab_size) on device")
    cache = getattr(outputs, "past_key_values", None)
    if not isinstance(cache, (list, tuple)) or len(cache) != layout["num_hidden_layers"]:
        raise ValueError("forward must return one vendor KV cache pair per layer")
    shape = (1, length, layout["num_key_value_heads"], layout["head_dim"])
    for pair in cache:
        if (not isinstance(pair, (list, tuple)) or len(pair) != 2
                or any(not isinstance(value, torch.Tensor) or value.shape != shape
                       or value.device != ids.device or not value.is_floating_point()
                       for value in pair)):
            raise ValueError("Invalid vendor GQA KV cache shape, length, or device")
    return logits[0, -1], cache


def predict_one(model, tokenizer, row, device, dtype, greedy_tokens=6):
    """Score ABCD and optionally generate over the entire vocabulary.

    ``greedy_tokens`` is an integer in [0, 32], with the reference default of 6.
    EOS is included in the budget and token count, even when decoding hides it.
    Zero disables generation. No model mode, weight, or persistent cache is
    changed. Errors reject malformed inputs, unsupported caches and nonfinite
    logits. CPU requires float32, following the existing runtime policy.
    """
    greedy_tokens = _integer(greedy_tokens, "greedy_tokens", 0, 32)
    target = _device(device, dtype)
    layout = _model_layout(model, target, dtype)
    vocab_size = layout["vocab_size"]
    prefix = _token_ids(chat_prefix(tokenizer, row), "Prompt token ID", vocab_size)
    if not prefix or len(prefix) + max(greedy_tokens, 1) > 512:
        raise ValueError("Prompt exceeds the supported 512-token experiment window")
    # The final sampled token is returned without another forward, as in generate.
    if len(prefix) + max(greedy_tokens - 1, 0) > layout["max_position_embeddings"]:
        raise ValueError("Prompt and decode exceed model.config.max_position_embeddings")
    option_ids = [_token_ids(tokenizer.encode(letter, add_special_tokens=False),
                             "Answer letter token ID", vocab_size) for letter in "ABCD"]
    if any(len(ids) != 1 for ids in option_ids):
        raise ValueError("Likelihood ranking requires each answer letter to be one token")
    if len({ids[0] for ids in option_ids}) != 4:
        raise ValueError("Answer letters must have distinct token IDs")
    eos = tokenizer.eos_token_id
    if eos is not None:
        eos = _integer(eos, "eos_token_id", 0, vocab_size - 1)
    ids = torch.tensor([prefix], dtype=torch.long, device=target)
    options = torch.tensor([ids[0] for ids in option_ids], dtype=torch.long, device=target)

    with torch.inference_mode(), autocast(str(target), dtype):
        _synchronize(target)
        started = time.perf_counter()
        logits, past = _forward(model, ids, None, len(prefix), layout)
        scores = logits.float().log_softmax(-1)
        # One host transfer covers the four scores and a full-vocabulary check.
        ranked = torch.cat((scores[options], scores.isfinite().all().float().reshape(1))).tolist()
        if not ranked[-1]:
            raise ValueError("Nonfinite prefill logits or log_softmax scores")
        option_scores = dict(zip("ABCD", ranked[:4]))
        _synchronize(target)
        likelihood_ms = (time.perf_counter() - started) * 1000

        new_ids = []
        generation_ms = 0.0
        if greedy_tokens:
            _synchronize(target)
            started = time.perf_counter()
            for step in range(greedy_tokens):
                # Argmax is over original full-vocabulary logits, exactly as
                # vendor.generate(do_sample=False), including lowest-ID ties.
                next_ids = logits.argmax().reshape(1, 1)
                if step:
                    token, finite = torch.stack((next_ids[0, 0], logits.isfinite().all().long())).tolist()
                    if not finite:
                        raise ValueError("Nonfinite greedy decode logits")
                else:
                    # The full-vocabulary log-softmax check already validated
                    # prefill. Keep the argmax tensor on device for the next call.
                    token = next_ids.item()
                new_ids.append(token)
                if token == eos or step + 1 == greedy_tokens:
                    break
                logits, past = _forward(model, next_ids, past, len(prefix) + len(new_ids), layout)
            _synchronize(target)
            generation_ms = (time.perf_counter() - started) * 1000

    output = tokenizer.decode(new_ids, skip_special_tokens=True) if greedy_tokens else ""
    count = len(new_ids)
    total_ms = likelihood_ms + generation_ms
    return {
        "prediction": max(option_scores, key=option_scores.get),
        "option_scores": option_scores,
        "output": output,
        "generation_prediction": parse_generation(output) if greedy_tokens else "DISABLED",
        "token_count": count,
        "latency_ms": likelihood_ms,
        "generation_latency_ms": generation_ms,
        "prompt_tokens": len(prefix),
        "implementation": "shared_prefill_kv_v1",
        "generation_mode": "unconstrained_greedy" if greedy_tokens else "disabled",
        "total_latency_ms": total_ms,
        "tokens_per_second": count * 1000 / total_ms if count and total_ms > 0 else 0.0,
        "timing_scope": {
            "latency_ms": "synchronized shared cached prefill plus float32 ranking and host score transfer",
            "generation_latency_ms": "synchronized incremental greedy generation from shared logits, excludes prefill",
            "total_latency_ms": "sum of the two phases, excludes loading, tokenization, input validation/placement and text decoding",
            "tokens_per_second": "generated tokens including EOS divided by total_latency_ms in seconds, zero when disabled",
        },
    }
