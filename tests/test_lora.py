"""Deterministic CPU LoRA tests. Run with unittest, without pytest."""

from __future__ import annotations

import copy
import io
import unittest

import torch
from torch import nn
from torch.nn import functional as F

from minimind_lab.lora import (
    LoRALinear,
    adapter_state_dict,
    inject_lora,
    load_adapter_state_dict,
    merge_lora,
    trainable_parameters,
)


class GQAAttention(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.q_proj = nn.Linear(8, 8, bias=True, device="cpu")
        self.k_proj = nn.Linear(8, 4, bias=True, device="cpu")
        self.v_proj = nn.Linear(8, 4, bias=False, device="cpu")
        self.o_proj = nn.Linear(8, 8, bias=False, device="cpu")

    def forward(self, x):
        return self.o_proj(self.q_proj(x) + torch.cat((self.k_proj(x), self.v_proj(x)), dim=-1))


class TinyModel(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.embedding = nn.Embedding(19, 8, device="cpu")
        self.offset = nn.Parameter(torch.zeros(8, device="cpu"))
        self.layers = nn.ModuleList([GQAAttention(), GQAAttention()])
        self.norm = nn.LayerNorm(8, device="cpu")
        self.head = nn.Linear(8, 3, device="cpu")
        self.other_k_proj = nn.Linear(8, 4, device="cpu")

    def forward(self, tokens):
        x = self.embedding(tokens) + self.offset
        for layer in self.layers:
            x = x + layer(x)
        return self.head(self.norm(x))


class LoRATest(unittest.TestCase):
    def setUp(self) -> None:
        torch.manual_seed(1949)
        self.tokens = torch.tensor([[1, 3, 5], [2, 4, 6]], device="cpu")

    def assertTensorEqual(self, actual, expected):
        torch.testing.assert_close(actual, expected, rtol=0, atol=0)

    def make_adapted(self, *, dtype=torch.float64, dropout=0.0):
        model = TinyModel().to(dtype=dtype)
        paths = inject_lora(model, ("k_proj", "v_proj"), rank=2, alpha=6.0, dropout=dropout)
        return model, paths

    def fill_adapters(self, model):
        with torch.no_grad():
            for module in model.modules():
                if isinstance(module, LoRALinear):
                    module.A.copy_(torch.randn_like(module.A) * 0.2)
                    module.B.copy_(torch.randn_like(module.B) * 0.2)

    def assertStateEqual(self, model, expected):
        actual = model.state_dict()
        self.assertEqual(set(actual), set(expected))
        for name in actual:
            self.assertTensorEqual(actual[name], expected[name])

    def test_zero_initialization_preserves_model_outputs(self):
        for training in (True, False):
            with self.subTest(training=training):
                model = TinyModel().double().train(training)
                expected = model(self.tokens).detach()
                original = model.layers[0].k_proj
                paths = inject_lora(model, ("q_proj", "k_proj", "v_proj"), 3, 9.0, 0.65)
                self.assertEqual(len(paths), 6)
                self.assertIsInstance(model.layers[0].k_proj, nn.Module)
                self.assertIs(model.layers[0].k_proj.base, original)
                self.assertTensorEqual(model(self.tokens), expected)
                for path in paths:
                    module = model.get_submodule(path)
                    self.assertEqual(module.training, training)
                    self.assertEqual(module.dropout.training, training)
                    self.assertGreater(torch.count_nonzero(module.A).item(), 0)
                    self.assertEqual(torch.count_nonzero(module.B).item(), 0)
                    self.assertIsInstance(module.A, nn.Parameter)
                    self.assertIsInstance(module.B, nn.Parameter)

    def test_explicit_suffixes_return_full_paths_and_respect_boundaries(self):
        model, paths = self.make_adapted()
        self.assertEqual(paths, [
            "layers.0.k_proj", "layers.0.v_proj",
            "layers.1.k_proj", "layers.1.v_proj",
        ])
        self.assertIsInstance(model.other_k_proj, nn.Linear)
        self.assertIsInstance(model.layers[0].q_proj, nn.Linear)
        narrow = TinyModel()
        self.assertEqual(inject_lora(narrow, ("0.k_proj",), 2, 4), ["layers.0.k_proj"])
        self.assertIsInstance(narrow.layers[1].k_proj, nn.Linear)

    def test_rectangular_update_matches_hand_computed_values(self):
        model = nn.Module()
        model.k_proj = nn.Linear(3, 2, bias=True, device="cpu", dtype=torch.float64)
        model.v_proj = nn.Linear(3, 1, bias=False, device="cpu", dtype=torch.float64)
        with torch.no_grad():
            model.k_proj.weight.copy_(torch.tensor([[1., 0., -1.], [0., 2., 1.]], dtype=torch.float64))
            model.k_proj.bias.copy_(torch.tensor([0.5, -0.5], dtype=torch.float64))
            model.v_proj.weight.fill_(1.0)
        inject_lora(model, ("k_proj", "v_proj"), 2, 6.0)
        with torch.no_grad():
            model.k_proj.A.copy_(torch.tensor([[1., 2., 0.], [0., 1., -1.]], dtype=torch.float64))
            model.k_proj.B.copy_(torch.tensor([[2., -1.], [1., 3.]], dtype=torch.float64))
            model.v_proj.A.copy_(model.k_proj.A)
            model.v_proj.B.copy_(torch.tensor([[1., -2.]], dtype=torch.float64))
        x = torch.tensor([[[1., 2., 3.], [-1., 0., 2.]]], dtype=torch.float64, device="cpu")
        # Ax = [[5, -1], [-1, -2]], scale = 3.
        self.assertTensorEqual(model.k_proj(x), torch.tensor([[[31.5, 12.5], [-2.5, -19.5]]], dtype=torch.float64))
        self.assertTensorEqual(model.v_proj(x), torch.tensor([[[27.], [10.]]], dtype=torch.float64))
        self.assertEqual(tuple(model.k_proj.A.shape), (2, 3))
        self.assertEqual(tuple(model.k_proj.B.shape), (2, 2))
        self.assertEqual(tuple(model.v_proj.B.shape), (1, 2))

    def test_freezes_all_base_parameters_and_clears_existing_gradients(self):
        model = TinyModel()
        originals = list(model.parameters())
        for parameter in originals:
            parameter.grad = torch.ones_like(parameter)
        inject_lora(model, ("k_proj", "v_proj"), 2, 4.0)
        for parameter in originals:
            self.assertFalse(parameter.requires_grad)
            self.assertIsNone(parameter.grad)
        for name, parameter in model.named_parameters():
            self.assertEqual(parameter.requires_grad, name.endswith((".A", ".B")), name)

    def test_gradients_and_optimizer_updates_are_isolated_to_adapters(self):
        model, _ = self.make_adapted()
        self.fill_adapters(model)
        before = {name: p.detach().clone() for name, p in model.named_parameters()}
        optimizer = torch.optim.SGD(trainable_parameters(model), lr=0.05)
        prediction = model(self.tokens)
        target = torch.linspace(-1, 1, prediction.numel(), dtype=prediction.dtype).reshape_as(prediction)
        F.mse_loss(prediction, target).backward()
        for name, parameter in model.named_parameters():
            if parameter.requires_grad:
                self.assertIsNotNone(parameter.grad, name)
                self.assertTrue(torch.isfinite(parameter.grad).all().item(), name)
                self.assertGreater(parameter.grad.abs().sum().item(), 0, name)
            else:
                self.assertIsNone(parameter.grad, name)
        optimizer.step()
        for name, parameter in model.named_parameters():
            if parameter.requires_grad:
                self.assertFalse(torch.equal(parameter, before[name]), name)
            else:
                self.assertTensorEqual(parameter, before[name])

    def test_zero_B_initialization_has_expected_first_step_gradients(self):
        layer = LoRALinear(nn.Linear(3, 2, device="cpu", dtype=torch.float64), 2, 4)
        x = torch.tensor([[1., 2., 3.], [3., 4., 5.]], dtype=torch.float64, requires_grad=True)
        layer(x).square().sum().backward()
        self.assertTensorEqual(layer.A.grad, torch.zeros_like(layer.A))
        self.assertGreater(layer.B.grad.abs().sum().item(), 0)
        self.assertGreater(x.grad.abs().sum().item(), 0)
        self.assertIsNone(layer.base.weight.grad)
        self.assertIsNone(layer.base.bias.grad)

    def test_parameter_count_includes_both_rectangular_factors_once(self):
        model = TinyModel()
        base_count = sum(parameter.numel() for parameter in model.parameters())
        paths = inject_lora(model, ("q_proj", "k_proj", "v_proj"), 3, 9)
        parameters = trainable_parameters(model)
        expected = 2 * 3 * ((8 + 8) + (8 + 4) + (8 + 4))
        self.assertIsInstance(parameters, list)
        self.assertEqual(len(parameters), 2 * len(paths))
        self.assertEqual(len({id(p) for p in parameters}), len(parameters))
        self.assertEqual(sum(p.numel() for p in parameters), expected)
        self.assertEqual(sum(p.numel() for p in model.parameters()), base_count + expected)
        model.alias_A = model.layers[0].k_proj.A
        self.assertEqual(sum(p.numel() for p in trainable_parameters(model)), expected)

    def test_adapter_dtype_and_device_follow_each_base_weight(self):
        for dtype in (torch.float16, torch.bfloat16, torch.float32, torch.float64):
            with self.subTest(dtype=dtype):
                model = nn.Sequential(nn.Linear(5, 3, device="cpu", dtype=dtype))
                model.eval()
                inject_lora(model, ("0",), 2, 5.0)
                layer = model[0]
                for parameter in (layer.A, layer.B):
                    self.assertEqual(parameter.dtype, dtype)
                    self.assertEqual(parameter.device, layer.base.weight.device)
                x = torch.randn(2, 5, device="cpu", dtype=dtype)
                self.assertTensorEqual(model(x), layer.base(x))
                self.assertEqual(model(x).dtype, dtype)
                self.assertFalse(layer.training)
        mixed = nn.Module()
        mixed.k_proj = nn.Linear(5, 3, device="cpu", dtype=torch.float32)
        mixed.v_proj = nn.Linear(5, 3, device="cpu", dtype=torch.float64)
        inject_lora(mixed, ("k_proj", "v_proj"), 2, 4)
        self.assertEqual(mixed.k_proj.A.dtype, torch.float32)
        self.assertEqual(mixed.v_proj.A.dtype, torch.float64)

    def test_module_dtype_conversion_includes_adapters_and_base(self):
        model, _ = self.make_adapted(dtype=torch.float32)
        model.double()
        for parameter in model.parameters():
            self.assertEqual(parameter.dtype, torch.float64)
        self.assertEqual(model(self.tokens).dtype, torch.float64)

    def test_dropout_applies_only_to_adapter_input_and_respects_eval(self):
        base = nn.Linear(8, 4, bias=True, device="cpu", dtype=torch.float64)
        layer = LoRALinear(base, 3, 6, dropout=0.5)
        with torch.no_grad():
            layer.A.fill_(0.25)
            layer.B.fill_(0.5)
        x = torch.ones(32, 8, dtype=torch.float64, device="cpu")
        torch.manual_seed(10)
        dropped = F.dropout(x, p=0.5, training=True)
        expected = base(x) + ((dropped @ layer.A.T) @ layer.B.T) * 2
        torch.manual_seed(10)
        actual = layer(x)
        self.assertTensorEqual(actual, expected)
        self.assertFalse(torch.equal(actual, layer(x)))
        layer.eval()
        expected_eval = base(x) + ((x @ layer.A.T) @ layer.B.T) * 2
        self.assertTensorEqual(layer(x), expected_eval)
        self.assertTensorEqual(layer(x), layer(x))
        layer.dropout.p = 1.0
        layer.train()
        self.assertTensorEqual(layer(x), base(x))

    def test_serialization_roundtrip_preserves_values_outputs_and_base(self):
        base = TinyModel().double()
        source, restored = copy.deepcopy(base), copy.deepcopy(base)
        for model in (source, restored):
            inject_lora(model, ("k_proj", "v_proj"), 2, 6.0, 0.3)
            model.eval()
        self.fill_adapters(source)
        target_base = {name: p.detach().clone() for name, p in restored.named_parameters() if not p.requires_grad}
        checkpoint = adapter_state_dict(source)
        self.assertEqual(set(checkpoint), {
            f"layers.{i}.{projection}.{letter}"
            for i in (0, 1) for projection in ("k_proj", "v_proj") for letter in ("A", "B")
        })
        for value in checkpoint.values():
            self.assertEqual(value.device.type, "cpu")
            self.assertEqual(value.dtype, torch.float64)
            self.assertFalse(value.requires_grad)
        stream = io.BytesIO()
        torch.save(checkpoint, stream)
        stream.seek(0)
        loaded = torch.load(stream, map_location="cpu", weights_only=True)
        self.assertIsNone(load_adapter_state_dict(restored, loaded))
        self.assertTensorEqual(restored(self.tokens), source(self.tokens))
        for name, parameter in restored.named_parameters():
            if name in target_base:
                self.assertTensorEqual(parameter, target_base[name])
        for key, value in adapter_state_dict(restored).items():
            self.assertTensorEqual(value, checkpoint[key])

    def test_adapter_checkpoint_is_an_independent_snapshot(self):
        model, _ = self.make_adapted()
        self.fill_adapters(model)
        saved = adapter_state_dict(model)
        first = next(iter(saved))
        original = saved[first].clone()
        with torch.no_grad():
            dict(model.named_parameters())[first].add_(1)
        self.assertTensorEqual(saved[first], original)
        saved[first].zero_()
        self.assertFalse(torch.equal(saved[first], dict(model.named_parameters())[first]))

    def test_load_rejects_missing_extra_prefixed_and_base_keys_atomically(self):
        model, _ = self.make_adapted()
        self.fill_adapters(model)
        good = adapter_state_dict(model)
        missing = dict(good)
        missing.pop(next(iter(missing)))
        extra = dict(good, surprise=torch.zeros(1))
        prefixed = {"module." + key: value for key, value in good.items()}
        base_key = dict(good)
        base_key["layers.0.k_proj.base.weight"] = model.layers[0].k_proj.base.weight.detach().clone()
        for state in (missing, extra, prefixed, base_key, {}):
            with self.subTest(keys=list(state)):
                before = copy.deepcopy(model.state_dict())
                with self.assertRaisesRegex(ValueError, "key mismatch"):
                    load_adapter_state_dict(model, state)
                self.assertStateEqual(model, before)

    def test_load_rejects_bad_shapes_without_partial_copy(self):
        model, _ = self.make_adapted()
        good = adapter_state_dict(model)
        last = next(reversed(good))
        for shape in ((4, 3), (2, 4), (8,), (1, 4, 2)):
            with self.subTest(shape=shape):
                bad = {name: torch.full_like(value, 17) for name, value in good.items()}
                bad[last] = torch.zeros(shape, dtype=torch.float64)
                before = copy.deepcopy(model.state_dict())
                with self.assertRaisesRegex(ValueError, "shape mismatch"):
                    load_adapter_state_dict(model, bad)
                self.assertStateEqual(model, before)

    def test_load_rejects_invalid_tensor_types_layouts_and_values(self):
        model, _ = self.make_adapted()
        good = adapter_state_dict(model)
        last = next(reversed(good))
        shape = good[last].shape
        values = [
            (None, TypeError),
            (good[last].tolist(), TypeError),
            (torch.zeros(shape, dtype=torch.int64), TypeError),
            (torch.zeros(shape, dtype=torch.complex64), TypeError),
            (torch.full(shape, float("nan")), ValueError),
            (torch.full(shape, float("inf")), ValueError),
            (torch.full(shape, -float("inf")), ValueError),
            (torch.empty(shape, device="meta"), ValueError),
            (torch.zeros(shape).to_sparse(), ValueError),
        ]
        for value, error in values:
            with self.subTest(value_type=type(value), error=error):
                bad = {name: torch.full_like(tensor, 17) for name, tensor in good.items()}
                bad[last] = value
                before = copy.deepcopy(model.state_dict())
                with self.assertRaises(error):
                    load_adapter_state_dict(model, bad)
                self.assertStateEqual(model, before)

    def test_load_rejects_non_mapping_and_non_string_keys(self):
        model, _ = self.make_adapted()
        for state in (None, [], [("A", torch.zeros(1))], {1: torch.zeros(1)}):
            with self.subTest(state_type=type(state)):
                before = copy.deepcopy(model.state_dict())
                with self.assertRaises(TypeError):
                    load_adapter_state_dict(model, state)
                self.assertStateEqual(model, before)

    def test_load_converts_floating_dtypes_and_rejects_conversion_overflow(self):
        model, _ = self.make_adapted(dtype=torch.float16)
        state = {name: torch.full(value.shape, 0.125, dtype=torch.float64)
                 for name, value in adapter_state_dict(model).items()}
        load_adapter_state_dict(model, state)
        for value in adapter_state_dict(model).values():
            self.assertEqual(value.dtype, torch.float16)
            self.assertTensorEqual(value, torch.full_like(value, 0.125))
        bad = {name: value.clone() for name, value in state.items()}
        bad[next(reversed(bad))].fill_(1e100)
        before = copy.deepcopy(model.state_dict())
        with self.assertRaisesRegex(ValueError, "overflows"):
            load_adapter_state_dict(model, bad)
        self.assertStateEqual(model, before)

    def test_loading_takes_ownership_of_values_without_aliasing_checkpoint(self):
        model, _ = self.make_adapted()
        state = {name: torch.full_like(value, 0.25) for name, value in adapter_state_dict(model).items()}
        load_adapter_state_dict(model, state)
        for value in state.values():
            value.zero_()
        for value in adapter_state_dict(model).values():
            self.assertTensorEqual(value, torch.full_like(value, 0.25))

    def test_merge_preserves_outputs_and_restores_plain_linear_state(self):
        model, paths = self.make_adapted(dropout=0.4)
        self.fill_adapters(model)
        model.eval()
        expected = model(self.tokens).detach()
        checkpoint = adapter_state_dict(model)
        originals = {path: model.get_submodule(path).base for path in paths}
        old_weights = {path: module.weight.detach().clone() for path, module in originals.items()}
        old_biases = {path: module.bias.detach().clone() if module.bias is not None else None
                      for path, module in originals.items()}
        self.assertIsNone(merge_lora(model))
        torch.testing.assert_close(model(self.tokens), expected, rtol=1e-12, atol=1e-12)
        self.assertEqual(trainable_parameters(model), [])
        self.assertFalse(any(isinstance(module, LoRALinear) for module in model.modules()))
        for path in paths:
            layer = model.get_submodule(path)
            self.assertIs(layer, originals[path])
            delta = checkpoint[path + ".B"] @ checkpoint[path + ".A"] * 3
            self.assertTensorEqual(layer.weight, old_weights[path] + delta)
            if old_biases[path] is not None:
                self.assertTensorEqual(layer.bias, old_biases[path])
        # A normal frozen model can load the merged state without adapters.
        plain = TinyModel().double().eval()
        plain.load_state_dict(model.state_dict(), strict=True)
        self.assertTensorEqual(plain(self.tokens), model(self.tokens))

    def test_repeated_merge_and_post_merge_adapter_operations_fail_safely(self):
        model, _ = self.make_adapted()
        self.fill_adapters(model)
        model.eval()
        checkpoint = adapter_state_dict(model)
        merge_lora(model)
        before = copy.deepcopy(model.state_dict())
        for operation in (
            lambda: merge_lora(model),
            lambda: inject_lora(model, ("k_proj",), 2, 6),
            lambda: load_adapter_state_dict(model, checkpoint),
            lambda: adapter_state_dict(model),
        ):
            with self.subTest(operation=operation):
                with self.assertRaises(RuntimeError):
                    operation()
                self.assertStateEqual(model, before)

    def test_active_dropout_merge_rejects_before_any_weight_changes(self):
        model, paths = self.make_adapted(dropout=0.5)
        self.fill_adapters(model)
        # A later invalid adapter must not cause earlier adapters to be merged.
        for path in paths[:-1]:
            model.get_submodule(path).eval()
        before = copy.deepcopy(model.state_dict())
        with self.assertRaisesRegex(RuntimeError, "eval"):
            merge_lora(model)
        self.assertStateEqual(model, before)
        self.assertTrue(all(isinstance(model.get_submodule(path), LoRALinear) for path in paths))
        model.eval()
        merge_lora(model)

    def test_training_mode_merge_is_safe_when_dropout_is_zero(self):
        model, _ = self.make_adapted()
        self.fill_adapters(model)
        expected = model(self.tokens).detach()
        merge_lora(model)
        torch.testing.assert_close(model(self.tokens), expected, rtol=1e-12, atol=1e-12)

    def test_merge_rejects_tied_base_weights_without_changing_either_use(self):
        for share_storage in (False, True):
            with self.subTest(share_storage=share_storage):
                model = nn.Module()
                model.k_proj = nn.Linear(3, 2, bias=False, device="cpu")
                model.untargeted = nn.Linear(3, 2, bias=False, device="cpu")
                if share_storage:
                    model.untargeted.weight = nn.Parameter(model.k_proj.weight.detach())
                else:
                    model.untargeted.weight = model.k_proj.weight
                inject_lora(model, ("k_proj",), 1, 1)
                self.fill_adapters(model)
                before = copy.deepcopy(model.state_dict())
                with self.assertRaisesRegex(ValueError, "shared"):
                    merge_lora(model)
                self.assertStateEqual(model, before)

    def test_merge_rejects_nonfinite_and_overflow_results_atomically(self):
        for invalid in (float("nan"), float("inf"), 65504.0):
            with self.subTest(invalid=invalid):
                model, paths = self.make_adapted(dtype=torch.float16)
                self.fill_adapters(model)
                with torch.no_grad():
                    model.get_submodule(paths[-1]).A.fill_(invalid)
                    model.get_submodule(paths[-1]).B.fill_(invalid)
                weights = {path: model.get_submodule(path).base.weight.detach().clone() for path in paths}
                with self.assertRaisesRegex(ValueError, "nonfinite"):
                    merge_lora(model)
                for path in paths:
                    self.assertIsInstance(model.get_submodule(path), LoRALinear)
                    self.assertTensorEqual(model.get_submodule(path).base.weight, weights[path])

    def test_half_precision_merge_accumulates_in_float32_even_under_autocast(self):
        for dtype in (torch.float16, torch.bfloat16):
            with self.subTest(dtype=dtype):
                model = nn.Sequential(nn.Linear(3, 2, bias=True, device="cpu", dtype=dtype))
                inject_lora(model, ("0",), 2, 3.0)
                self.fill_adapters(model)
                layer = model[0]
                expected = (layer.base.weight.float() + layer.B.float() @ layer.A.float() * 1.5).to(dtype)
                x = torch.randn(4, 3, dtype=dtype, device="cpu")
                before = model(x).detach()
                with torch.autocast(device_type="cpu", dtype=torch.bfloat16):
                    merge_lora(model)
                self.assertTensorEqual(model[0].weight, expected)
                self.assertEqual(model[0].weight.dtype, dtype)
                torch.testing.assert_close(model(x), before, rtol=0.02, atol=0.02)

    def test_invalid_rank_alpha_and_dropout_do_not_mutate_model(self):
        cases = [
            ({"rank": 0}, ValueError), ({"rank": -1}, ValueError),
            ({"rank": True}, TypeError), ({"rank": 1.5}, TypeError),
            ({"rank": "2"}, TypeError), ({"alpha": 0}, ValueError),
            ({"alpha": -2}, ValueError), ({"alpha": float("nan")}, ValueError),
            ({"alpha": float("inf")}, ValueError), ({"alpha": -float("inf")}, ValueError),
            ({"alpha": True}, TypeError), ({"alpha": "4"}, TypeError),
            ({"dropout": -0.1}, ValueError), ({"dropout": 1.01}, ValueError),
            ({"dropout": float("nan")}, ValueError), ({"dropout": float("inf")}, ValueError),
            ({"dropout": True}, TypeError), ({"dropout": None}, TypeError),
        ]
        for override, error in cases:
            with self.subTest(override=override):
                model = TinyModel()
                before = copy.deepcopy(model.state_dict())
                parameter_ids = [id(p) for p in model.parameters()]
                options = dict(rank=2, alpha=4.0, dropout=0.0)
                options.update(override)
                with self.assertRaises(error):
                    inject_lora(model, ("k_proj",), **options)
                self.assertStateEqual(model, before)
                self.assertEqual([id(p) for p in model.parameters()], parameter_ids)
                self.assertTrue(all(p.requires_grad for p in model.parameters()))

    def test_invalid_targets_are_rejected_before_freezing_or_replacement(self):
        cases = [
            ("k_proj", TypeError), (["k_proj"], TypeError), ((), ValueError),
            ((None,), TypeError), (("",), ValueError), ((".k_proj",), ValueError),
            (("layers..k_proj",), ValueError), (("k_proj.",), ValueError),
            ((" k_proj",), ValueError), (("k_proj", "k_proj"), ValueError),
            (("missing",), ValueError), (("k_proj", "missing"), ValueError),
            (("proj",), ValueError), (("layers",), ValueError),
            (("k_proj", "0.k_proj"), ValueError),
        ]
        for targets, error in cases:
            with self.subTest(targets=targets):
                model = TinyModel()
                original = model.layers[0].k_proj
                before = copy.deepcopy(model.state_dict())
                with self.assertRaises(error):
                    inject_lora(model, targets, 2, 4.0)
                self.assertIs(model.layers[0].k_proj, original)
                self.assertStateEqual(model, before)
                self.assertTrue(all(p.requires_grad for p in model.parameters()))

    def test_repeated_and_disjoint_injection_fail_without_mutation(self):
        model, _ = self.make_adapted()
        self.fill_adapters(model)
        before = copy.deepcopy(model.state_dict())
        identities = [id(p) for p in model.parameters()]
        for targets in (("k_proj", "v_proj"), ("q_proj",), ("k_proj.base",)):
            with self.subTest(targets=targets):
                with self.assertRaisesRegex(RuntimeError, "already"):
                    inject_lora(model, targets, 2, 4.0)
                self.assertStateEqual(model, before)
                self.assertEqual([id(p) for p in model.parameters()], identities)

    def test_shared_target_module_is_rejected_without_partial_injection(self):
        for shared_parent in (False, True):
            with self.subTest(shared_parent=shared_parent):
                model = TinyModel()
                if shared_parent:
                    model.layers[1] = model.layers[0]
                else:
                    model.alias = model.layers[0].k_proj
                before = copy.deepcopy(model.state_dict())
                with self.assertRaisesRegex(ValueError, "shared"):
                    inject_lora(model, ("k_proj",), 2, 4)
                self.assertStateEqual(model, before)
                self.assertTrue(all(p.requires_grad for p in model.parameters()))

    def test_invalid_base_and_meta_weights_fail_before_freezing_other_layers(self):
        with self.assertRaises(TypeError):
            LoRALinear(nn.ReLU(), 2, 4)
        model = TinyModel()
        model.layers[-1].k_proj = nn.Linear(8, 4, device="meta")
        original = model.layers[0].k_proj
        with self.assertRaisesRegex(ValueError, "materialized"):
            inject_lora(model, ("k_proj",), 2, 4)
        self.assertIs(model.layers[0].k_proj, original)
        self.assertTrue(all(p.requires_grad for p in model.parameters()))
        integer_base = nn.Linear(3, 2, device="cpu")
        integer_base.weight = nn.Parameter(torch.zeros(2, 3, dtype=torch.int64), requires_grad=False)
        with self.assertRaisesRegex(TypeError, "floating"):
            LoRALinear(integer_base, 1, 2)

    def test_no_adapter_operations_and_root_wrapper_merge_are_explicit(self):
        model = TinyModel()
        self.assertEqual(adapter_state_dict(model), {})
        with self.assertRaisesRegex(ValueError, "no LoRA"):
            load_adapter_state_dict(model, {})
        with self.assertRaisesRegex(RuntimeError, "no unmerged"):
            merge_lora(model)
        wrapper = LoRALinear(nn.Linear(3, 2, device="cpu"), 1, 2)
        self.assertEqual(set(adapter_state_dict(wrapper)), {"A", "B"})
        with self.assertRaisesRegex(ValueError, "named"):
            merge_lora(wrapper)


if __name__ == "__main__":
    unittest.main()
