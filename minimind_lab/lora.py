"""LoRA adapters for explicitly selected linear projections.

Adapter checkpoints contain detached CPU copies named ``<module>.A`` and
``<module>.B``. Recreate the same targets, rank, alpha and dropout before
loading them. Loading permits floating point dtype/device conversion.

Injection freezes every existing parameter, including biases and parameters
outside the selected projections. Merge is terminal for that model object. It
folds each update into its base weight and replaces wrappers with frozen linear
layers, so ordinary model state dictionaries contain the merged weights.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from numbers import Integral, Real

import torch
from torch import Tensor, nn
from torch.nn import functional as F

__all__ = [
    "LoRALinear",
    "inject_lora",
    "adapter_state_dict",
    "load_adapter_state_dict",
    "merge_lora",
    "trainable_parameters",
]

_MERGED_ATTRIBUTE = "_minimind_lab_lora_merged"


def _validate_options(rank: int, alpha: float, dropout: float) -> None:
    if isinstance(rank, bool) or not isinstance(rank, Integral):
        raise TypeError("rank must be a positive integer")
    if rank <= 0:
        raise ValueError("rank must be a positive integer")
    for name, value in (("alpha", alpha), ("dropout", dropout)):
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(f"{name} must be a finite real number")
        if not math.isfinite(value):
            raise ValueError(f"{name} must be finite")
    if alpha <= 0:
        raise ValueError("alpha must be positive")
    if not 0 <= dropout <= 1:
        raise ValueError("dropout must be between zero and one")


def _validate_base(base: nn.Linear) -> None:
    if not isinstance(base, nn.Linear):
        raise TypeError("base must be an nn.Linear")
    if not base.weight.is_floating_point():
        raise TypeError("base weight must have a floating point dtype")
    if base.weight.is_meta or base.weight.layout != torch.strided:
        raise ValueError("base weight must be a materialized dense tensor")


class LoRALinear(nn.Module):
    """Compute ``base(x) + (alpha / rank) * B(A(dropout(x)))``.

    A has shape (rank, in_features), B has shape (out_features, rank).
    Both are registered parameters using the base weight's device and dtype.
    Only B is zero initialized, allowing B to learn on the first backward pass.
    """

    def __init__(
        self, base: nn.Linear, rank: int, alpha: float, dropout: float = 0.0
    ) -> None:
        super().__init__()
        _validate_options(rank, alpha, dropout)
        _validate_base(base)
        self.base = base
        self.rank = int(rank)
        self.alpha = float(alpha)
        self.scaling = self.alpha / self.rank
        self.in_features = base.in_features
        self.out_features = base.out_features
        self.dropout = nn.Dropout(float(dropout))
        self.A = nn.Parameter(base.weight.new_empty((self.rank, self.in_features)))
        self.B = nn.Parameter(base.weight.new_zeros((self.out_features, self.rank)))
        nn.init.kaiming_uniform_(self.A, a=math.sqrt(5))
        for parameter in self.base.parameters():
            parameter.requires_grad_(False)
            parameter.grad = None
        self.train(base.training)

    def forward(self, x: Tensor) -> Tensor:
        update = F.linear(F.linear(self.dropout(x), self.A), self.B)
        return self.base(x) + update * self.scaling


def _adapters(model: nn.Module) -> list[tuple[str, LoRALinear]]:
    return [
        (name, module)
        for name, module in model.named_modules()
        if isinstance(module, LoRALinear)
    ]


def _parameters(model: nn.Module) -> dict[str, nn.Parameter]:
    return {
        f"{name}.{letter}" if name else letter: getattr(module, letter)
        for name, module in _adapters(model)
        for letter in ("A", "B")
    }


def inject_lora(
    model: nn.Module,
    targets: tuple[str, ...],
    rank: int,
    alpha: float,
    dropout: float = 0.0,
) -> list[str]:
    """Replace named Linear children selected by whole path suffixes.

    ``k_proj`` matches ``layers.0.self_attn.k_proj`` and excludes
    ``other_k_proj``. Every suffix must match and matches must be unambiguous.
    Aliased modules are rejected to avoid adapting only one use of a layer.
    Configuration and targeting errors are checked before changing the model.
    A second injection, including after merge, raises RuntimeError.
    """
    _validate_options(rank, alpha, dropout)
    if not isinstance(targets, tuple):
        raise TypeError("targets must be a nonempty tuple of module suffixes")
    if not targets:
        raise ValueError("targets must be nonempty")
    if any(not isinstance(target, str) for target in targets):
        raise TypeError("each target must be a string")
    if any(
        not target or target != target.strip() or any(not part for part in target.split("."))
        for target in targets
    ):
        raise ValueError("each target must be a nonempty module path suffix")
    if len(set(targets)) != len(targets):
        raise ValueError("duplicate targets are not allowed")
    if _adapters(model) or getattr(model, _MERGED_ATTRIBUTE, False):
        raise RuntimeError("LoRA injection has already occurred on this model")

    modules = list(model.named_modules(remove_duplicate=False))
    matched = {target: 0 for target in targets}
    aliases: dict[int, list[str]] = {}
    selected: list[tuple[str, nn.Linear]] = []
    for name, module in modules:
        aliases.setdefault(id(module), []).append(name)
        if not name:
            continue
        suffixes = [
            target for target in targets if name == target or name.endswith("." + target)
        ]
        if not suffixes:
            continue
        if len(suffixes) > 1:
            raise ValueError(f"overlapping targets match module {name!r}")
        if not isinstance(module, nn.Linear):
            raise ValueError(f"target {suffixes[0]!r} matches non-Linear module {name!r}")
        _validate_base(module)
        matched[suffixes[0]] += 1
        selected.append((name, module))
    missing = [target for target, count in matched.items() if not count]
    if missing:
        raise ValueError(f"targets matched no Linear modules: {missing}")
    for name, module in selected:
        if len(aliases[id(module)]) != 1:
            raise ValueError(f"target module {name!r} is shared at {aliases[id(module)]}")
        if any(other.startswith(name + ".") for other, _ in selected):
            raise ValueError(f"nested targeted Linear modules under {name!r} are unsupported")

    replacements = [
        (name, LoRALinear(module, rank, alpha, dropout)) for name, module in selected
    ]
    for parameter in model.parameters():
        parameter.requires_grad_(False)
        parameter.grad = None
    for name, wrapper in replacements:
        parent_name, _, child_name = name.rpartition(".")
        model.get_submodule(parent_name).add_module(child_name, wrapper)
    return [name for name, _ in replacements]


def adapter_state_dict(model: nn.Module) -> dict[str, Tensor]:
    """Return independent CPU copies of A/B, preserving their dtypes.

    An unadapted model yields an empty dictionary. A merged model raises, so
    accidentally saving an empty checkpoint after merge is detected.
    """
    if getattr(model, _MERGED_ATTRIBUTE, False):
        raise RuntimeError("cannot save adapters after merge")
    return {name: parameter.detach().cpu().clone() for name, parameter in _parameters(model).items()}


def load_adapter_state_dict(model: nn.Module, state: Mapping[str, Tensor]) -> None:
    """Strictly validate a complete adapter checkpoint, then copy its values.

    Keys and shapes must match exactly. Values must be dense, materialized,
    finite floating point tensors and remain finite after dtype conversion.
    Validation and conversion finish before any adapter parameter is changed.
    """
    if getattr(model, _MERGED_ATTRIBUTE, False):
        raise RuntimeError("cannot load adapters after merge")
    parameters = _parameters(model)
    if not parameters:
        raise ValueError("model has no LoRA adapters")
    if not isinstance(state, Mapping):
        raise TypeError("adapter state must be a mapping of string keys to tensors")
    if any(not isinstance(key, str) for key in state):
        raise TypeError("adapter state keys must be strings")
    missing = sorted(parameters.keys() - state.keys())
    unexpected = sorted(state.keys() - parameters.keys())
    if missing or unexpected:
        raise ValueError(f"adapter key mismatch: missing={missing}, unexpected={unexpected}")

    prepared: list[tuple[nn.Parameter, Tensor]] = []
    for name, parameter in parameters.items():
        value = state[name]
        if not isinstance(value, Tensor):
            raise TypeError(f"adapter {name!r} must be a tensor")
        if value.shape != parameter.shape:
            raise ValueError(
                f"adapter {name!r} shape mismatch: expected {tuple(parameter.shape)}, "
                f"got {tuple(value.shape)}"
            )
        if not value.is_floating_point():
            raise TypeError(f"adapter {name!r} must have a floating point dtype")
        if value.is_meta or value.layout != torch.strided:
            raise ValueError(f"adapter {name!r} must be a materialized dense tensor")
        if not torch.isfinite(value).all().item():
            raise ValueError(f"adapter {name!r} contains nonfinite values")
        converted = value.detach().to(device=parameter.device, dtype=parameter.dtype).clone()
        if not torch.isfinite(converted).all().item():
            raise ValueError(f"adapter {name!r} overflows the destination dtype")
        prepared.append((parameter, converted))
    with torch.no_grad():
        for parameter, value in prepared:
            parameter.copy_(value)
            parameter.grad = None


def merge_lora(model: nn.Module) -> None:
    """Fold adapters into base weights and remove their wrappers once.

    Active training dropout, tied base weight storage, nonfinite results,
    repeated merge and models without adapters raise before any weights change.
    Use eval() before merging adapters with nonzero dropout. Half precision
    updates accumulate in float32 and are rounded once to the base dtype.
    """
    adapters = _adapters(model)
    if not adapters or getattr(model, _MERGED_ATTRIBUTE, False):
        raise RuntimeError("model has no unmerged LoRA adapters")
    if any(not name for name, _ in adapters):
        raise ValueError("merge_lora requires a model containing named LoRA children")
    storage_uses: dict[tuple[torch.device, int], list[str]] = {}
    for name, parameter in model.named_parameters(remove_duplicate=False):
        if parameter.numel() and not parameter.is_meta and parameter.layout == torch.strided:
            key = (parameter.device, parameter.untyped_storage().data_ptr())
            storage_uses.setdefault(key, []).append(name)

    prepared: list[tuple[str, LoRALinear, Tensor]] = []
    with torch.no_grad():
        for name, module in adapters:
            if module.training and module.dropout.p:
                raise RuntimeError(f"adapter {name!r} has active dropout; call model.eval() before merge")
            weight = module.base.weight
            key = (weight.device, weight.untyped_storage().data_ptr())
            if len(storage_uses.get(key, [])) > 1:
                raise ValueError(f"cannot merge shared base weight storage for {name!r}")
            dtype = torch.float32 if weight.dtype in (torch.float16, torch.bfloat16) else weight.dtype
            with torch.autocast(device_type=weight.device.type, enabled=False):
                delta = (module.B.to(dtype) @ module.A.to(dtype)) * module.scaling
                merged_weight = (weight.to(dtype) + delta).to(weight.dtype)
            if not torch.isfinite(merged_weight).all().item():
                raise ValueError(f"merged weight for {name!r} contains nonfinite values")
            prepared.append((name, module, merged_weight))
        for name, module, merged_weight in prepared:
            module.base.weight.copy_(merged_weight)
            for parameter in module.parameters():
                parameter.requires_grad_(False)
                parameter.grad = None
            parent_name, _, child_name = name.rpartition(".")
            model.get_submodule(parent_name).add_module(child_name, module.base)
    setattr(model, _MERGED_ATTRIBUTE, True)


def trainable_parameters(model: nn.Module) -> list[nn.Parameter]:
    """Return each parameter requiring gradients once, for optimizers/counts."""
    return [parameter for parameter in model.parameters() if parameter.requires_grad]
