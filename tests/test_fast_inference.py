"""CPU equivalence and error handling using the actual checked-in vendor model."""
from contextlib import contextmanager
import copy
import math
import unittest
from unittest.mock import patch

import torch

from minimind_lab import fast_inference
from minimind_lab.evaluate import predict_one as reference_predict_one
from minimind_lab.runtime import model_classes


class FakeTokenizer:
    def __init__(self, prefix=None, eos_token_id=2):
        self.prefix = [1, 4, 7, 8] if prefix is None else prefix
        self.eos_token_id = eos_token_id
        self.letters = {letter: [10 + index] for index, letter in enumerate("ABCD")}
        self.messages = []
        self.decoded = []

    def apply_chat_template(self, messages, **kwargs):
        self.messages.append(copy.deepcopy(messages))
        return messages[0]["content"]

    def encode(self, text, **kwargs):
        return self.letters[text] if text in self.letters else self.prefix

    def decode(self, ids, skip_special_tokens=True):
        self.decoded.append(list(ids))
        letters = {ids[0]: letter for letter, ids in self.letters.items() if len(ids) == 1}
        special = {0, 1, self.eos_token_id} if skip_special_tokens else set()
        return "".join(letters.get(token, f"<{token}>") for token in ids if token not in special)


class FastInferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original_threads = torch.get_num_threads()
        torch.set_num_threads(1)
        cls.config_class, cls.model_class = model_classes()

    @classmethod
    def tearDownClass(cls):
        torch.set_num_threads(cls.original_threads)

    def setUp(self):
        self.row = {"question": "Which fixture option applies?",
                    "choices": dict(zip("ABCD", ("alpha", "beta", "gamma", "delta")))}
        self.tokenizer = FakeTokenizer()
        self.model = self.make_model()

    def make_model(self, **overrides):
        settings = dict(hidden_size=32, num_hidden_layers=2, num_attention_heads=4,
                        num_key_value_heads=2, vocab_size=32, max_position_embeddings=512,
                        head_dim=8, intermediate_size=64, flash_attn=False, dropout=0.0)
        settings.update(overrides)
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(17)
            model = self.model_class(self.config_class(**settings))
        return model.cpu().eval()

    @contextmanager
    def recording(self, model=None, transform=None):
        model = self.model if model is None else model
        original = model.forward
        records = []

        def forward(*args, **kwargs):
            ids = kwargs.get("input_ids", args[0] if args else None)
            past = kwargs.get("past_key_values", args[2] if len(args) > 2 else None)
            outputs = original(*args, **kwargs)
            if transform is not None:
                transform(outputs, past)
            records.append({"ids": ids.clone(), "past": past,
                            "returned_past": outputs.past_key_values,
                            "last_logits": outputs.logits[0, -1].clone(),
                            "use_cache": kwargs.get("use_cache"),
                            "logits_to_keep": kwargs.get("logits_to_keep"),
                            "grad_enabled": torch.is_grad_enabled(),
                            "inference_mode": torch.is_inference_mode_enabled()})
            return outputs

        with patch.object(model, "forward", side_effect=forward):
            yield records

    def script(self, tokens, prefix_length=None):
        prefix_length = len(self.tokenizer.prefix) if prefix_length is None else prefix_length

        def transform(outputs, past):
            step = past[0][0].shape[1] - prefix_length + 1 if past else 0
            outputs.logits[:, -1, :] = -4
            outputs.logits[:, -1, 10:14] = torch.tensor([0.0, 1.0, 3.0, 2.0])
            outputs.logits[:, -1, tokens[min(step, len(tokens) - 1)]] = 8

        return transform

    def compare(self, budget=6, transform=None, model=None, tokenizer=None):
        model = self.model if model is None else model
        tokenizer = self.tokenizer if tokenizer is None else tokenizer
        with self.recording(model, transform) as baseline_calls:
            baseline = reference_predict_one(model, tokenizer, self.row, "cpu", "float32", budget)
        baseline_ids = list(tokenizer.decoded[-1]) if budget else []
        with self.recording(model, transform) as fast_calls:
            result = fast_inference.predict_one(model, tokenizer, self.row, "cpu", "float32", budget)
        self.assertTrue(set(baseline).issubset(result))
        for key in ("prediction", "output", "generation_prediction", "token_count", "prompt_tokens"):
            self.assertEqual(result[key], baseline[key], key)
        for letter in "ABCD":
            self.assertAlmostEqual(result["option_scores"][letter],
                                   baseline["option_scores"][letter], delta=1e-6)
        if budget:
            self.assertEqual(tokenizer.decoded[-1], baseline_ids)
        torch.testing.assert_close(fast_calls[0]["last_logits"],
                                   baseline_calls[0]["last_logits"], atol=1e-6, rtol=1e-6)
        for fast_call, baseline_call in zip(fast_calls, baseline_calls[1:] if budget else baseline_calls):
            torch.testing.assert_close(fast_call["last_logits"], baseline_call["last_logits"],
                                       atol=1e-6, rtol=1e-6)
        self.assertEqual(len(fast_calls), max(result["token_count"], 1))
        self.assertEqual(len(baseline_calls), len(fast_calls) + bool(budget))
        self.assertTrue(all(call["logits_to_keep"] == 1 for call in fast_calls))
        return result, fast_calls

    def test_real_vendor_logits_and_raw_tokens_match_reference(self):
        for flash_attn, use_moe, kv_heads in ((False, False, 2), (True, False, 1),
                                              (False, True, 2), (False, False, None)):
            with self.subTest(flash_attn=flash_attn, use_moe=use_moe, kv_heads=kv_heads):
                model = self.make_model(flash_attn=flash_attn, use_moe=use_moe,
                                        num_key_value_heads=kv_heads)
                self.compare(model=model)

    def test_default_budget_and_public_forward_without_generate(self):
        with self.recording(transform=self.script([21])) as calls:
            with patch.object(self.model, "generate", side_effect=AssertionError("must use forward")):
                result = fast_inference.predict_one(self.model, self.tokenizer, self.row,
                                                     "cpu", "float32")
        self.assertEqual(result["token_count"], 6)
        self.assertEqual(len(calls), 6)

    def test_cache_objects_are_reused_and_only_one_prefill_occurs(self):
        result, calls = self.compare(transform=self.script([21]))
        self.assertEqual(result["token_count"], 6)
        self.assertEqual(calls[0]["ids"].tolist(), [self.tokenizer.prefix])
        self.assertIsNone(calls[0]["past"])
        for index, call in enumerate(calls):
            self.assertTrue(call["use_cache"])
            self.assertFalse(call["grad_enabled"])
            self.assertTrue(call["inference_mode"])
            if index:
                self.assertEqual(call["ids"].shape, (1, 1))
                self.assertIs(call["past"], calls[index - 1]["returned_past"])
            for key, value in call["returned_past"]:
                self.assertEqual(key.shape, (1, len(self.tokenizer.prefix) + index, 2, 8))
                self.assertEqual(value.shape, key.shape)

    def test_greedy_argmax_is_unconstrained_and_ranking_is_full_vocab_log_softmax(self):
        result, calls = self.compare(transform=self.script([21]))
        self.assertEqual(result["prediction"], "C")
        self.assertEqual(result["generation_prediction"], "INVALID")
        self.assertEqual(self.tokenizer.decoded[-1], [21] * 6)
        logits = calls[0]["last_logits"]
        expected = logits.float().log_softmax(-1)
        for index, letter in enumerate("ABCD"):
            self.assertEqual(result["option_scores"][letter], expected[10 + index].item())
        self.assertLess(sum(math.exp(score) for score in result["option_scores"].values()), 0.1)

    def test_eos_immediately_stops_and_counts_hidden_token(self):
        result, calls = self.compare(transform=self.script([2]))
        self.assertEqual(result["token_count"], 1)
        self.assertEqual(self.tokenizer.decoded[-1], [2])
        self.assertEqual(result["output"], "")
        self.assertEqual(result["generation_prediction"], "INVALID")
        self.assertEqual(len(calls), 1)

    def test_eos_later_and_exactly_at_budget(self):
        for tokens in ([10, 2], [10, 11, 12, 13, 21, 2]):
            with self.subTest(tokens=tokens):
                result, _ = self.compare(transform=self.script(tokens))
                self.assertEqual(result["token_count"], len(tokens))
                self.assertEqual(self.tokenizer.decoded[-1], tokens)

    def test_eos_in_prompt_does_not_stop_new_generation(self):
        tokenizer = FakeTokenizer(prefix=[1, 2])
        result, _ = self.compare(tokenizer=tokenizer, transform=self.script([21], prefix_length=2))
        self.assertEqual(result["token_count"], 6)

    def test_absent_eos_and_budget_boundaries(self):
        tokenizer = FakeTokenizer(eos_token_id=None)
        for budget in (1, 6, 32):
            with self.subTest(budget=budget):
                result, _ = self.compare(budget, tokenizer=tokenizer, transform=self.script([2]))
                self.assertEqual(result["token_count"], budget)
                self.assertEqual(tokenizer.decoded[-1], [2] * budget)

    def test_argmax_and_letter_ranking_ties_preserve_reference_order(self):
        def tie(outputs, past):
            outputs.logits.zero_()

        result, _ = self.compare(transform=tie)
        self.assertEqual(result["prediction"], "A")
        self.assertEqual(self.tokenizer.decoded[-1], [0] * 6)

    def test_generation_disabled_has_one_forward_and_no_decode(self):
        result, calls = self.compare(0)
        self.assertEqual(len(calls), 1)
        self.assertEqual(self.tokenizer.decoded, [])
        for key in ("token_count", "generation_latency_ms", "tokens_per_second"):
            self.assertEqual(result[key], 0)
        self.assertEqual(result["generation_prediction"], "DISABLED")
        self.assertEqual(result["total_latency_ms"], result["latency_ms"])

    def test_experiment_window_boundaries_match_reference(self):
        for budget in (0, 1, 6, 32):
            with self.subTest(budget=budget):
                length = 512 - max(budget, 1)
                tokenizer = FakeTokenizer(prefix=[4] * length)
                result, _ = self.compare(budget, tokenizer=tokenizer,
                                         transform=self.script([2], prefix_length=length))
                self.assertEqual(result["prompt_tokens"], length)
                tokenizer.prefix.append(4)
                for predict in (reference_predict_one, fast_inference.predict_one):
                    with self.assertRaisesRegex(ValueError, "512-token"):
                        predict(self.model, tokenizer, self.row, "cpu", "float32", budget)
        self.tokenizer.prefix = []
        with self.assertRaisesRegex(ValueError, "512-token"):
            fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32")

    def test_model_context_limit_uses_actual_forward_positions(self):
        model = self.make_model(max_position_embeddings=5)
        self.compare(2, model=model, transform=self.script([21]))
        with self.assertRaisesRegex(ValueError, "max_position_embeddings"):
            fast_inference.predict_one(model, self.tokenizer, self.row, "cpu", "float32", 3)
        tokenizer = FakeTokenizer(prefix=[4] * 5)
        self.compare(0, model=model, tokenizer=tokenizer)

    def test_training_mode_is_rejected_without_mutation(self):
        for mixed in (False, True):
            with self.subTest(mixed=mixed):
                self.model.eval()
                if mixed:
                    self.model.model.layers[0].self_attn.attn_dropout.train()
                else:
                    self.model.train()
                modes = [module.training for module in self.model.modules()]
                with patch.object(self.model, "forward") as forward:
                    with self.assertRaisesRegex(ValueError, "model.eval"):
                        fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32")
                    forward.assert_not_called()
                self.assertEqual([module.training for module in self.model.modules()], modes)

    def test_eval_mode_weights_and_grad_state_are_preserved(self):
        state = {key: value.clone() for key, value in self.model.state_dict().items()}
        with torch.enable_grad():
            self.compare()
            self.assertTrue(torch.is_grad_enabled())
        self.assertTrue(all(not module.training for module in self.model.modules()))
        for key, value in self.model.state_dict().items():
            self.assertTrue(torch.equal(value, state[key]))
        self.assertTrue(all(parameter.grad is None for parameter in self.model.parameters()))

    def test_prefill_and_decode_nonfinite_values_are_rejected(self):
        for phase in ("prefill", "decode"):
            for value in (float("nan"), float("inf"), -float("inf")):
                with self.subTest(phase=phase, value=value):
                    scripted = self.script([21])

                    def corrupt(outputs, past):
                        scripted(outputs, past)
                        if (past is None) == (phase == "prefill"):
                            outputs.logits[0, -1, 31] = value

                    with self.recording(transform=corrupt):
                        with self.assertRaisesRegex(ValueError, "Nonfinite"):
                            fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32")
                    self.assertFalse(self.model.training)

    def test_float_log_softmax_overflow_is_rejected(self):
        def extreme(outputs, past):
            outputs.logits.fill_(-torch.finfo(torch.float32).max)
            outputs.logits[0, -1, 21] = torch.finfo(torch.float32).max

        with self.recording(transform=extreme):
            with self.assertRaisesRegex(ValueError, "Nonfinite"):
                fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32", 0)

    def test_invalid_budgets_fail_before_forward(self):
        for budget in (-1, 33, True, False, 1.0, 1.5, "6", None, float("nan")):
            with self.subTest(budget=budget), patch.object(self.model, "forward") as forward:
                with self.assertRaisesRegex(ValueError, "greedy_tokens"):
                    fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32", budget)
                forward.assert_not_called()

    def test_invalid_device_dtype_and_model_placement(self):
        for device, dtype in (("bad-device", "float32"), ("meta", "float32"),
                              ("cpu:2", "float32"), (None, "float32"),
                              ("cpu", "float16"), ("cpu", "bfloat16"),
                              ("cpu", "double"), ("cpu", None),
                              ("cpu", torch.float32)):
            with self.subTest(device=device, dtype=dtype):
                with self.assertRaises(ValueError):
                    fast_inference.predict_one(self.model, self.tokenizer, self.row, device, dtype)
        with self.assertRaisesRegex(ValueError, "float32 inference"):
            fast_inference.predict_one(self.model.double(), self.tokenizer, self.row, "cpu", "float32")
        with self.assertRaisesRegex(ValueError, "requested device"):
            fast_inference.predict_one(self.make_model().to("meta"), self.tokenizer,
                                         self.row, "cpu", "float32")

    def test_invalid_prompt_and_letter_token_ids(self):
        for prefix in ([32], [-1], [True], [1.0], "1", None):
            tokenizer = FakeTokenizer()
            tokenizer.prefix = prefix
            with self.subTest(prefix=prefix), self.assertRaisesRegex(ValueError, "Prompt token ID"):
                fast_inference.predict_one(self.model, tokenizer, self.row, "cpu", "float32")
        for encoded in ([], [10, 11], [32], [-1], [False], [10.0], "A"):
            tokenizer = FakeTokenizer()
            tokenizer.letters["A"] = encoded
            with self.subTest(encoded=encoded), self.assertRaisesRegex(ValueError, "token|integer"):
                fast_inference.predict_one(self.model, tokenizer, self.row, "cpu", "float32")
        self.tokenizer.letters["B"] = [10]
        with self.assertRaisesRegex(ValueError, "distinct"):
            fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32")

    def test_invalid_eos_and_row_are_rejected(self):
        for eos in (-1, 32, True, 2.0, [2], "2"):
            with self.subTest(eos=eos), self.assertRaisesRegex(ValueError, "eos_token_id"):
                fast_inference.predict_one(self.model, FakeTokenizer(eos_token_id=eos),
                                             self.row, "cpu", "float32")
        for row in (None, {}, {"question": "x", "choices": {"A": "a"}}):
            with self.subTest(row=row), self.assertRaises(ValueError):
                fast_inference.predict_one(self.model, self.tokenizer, row, "cpu", "float32")

    def test_malformed_or_missing_cache_is_rejected(self):
        for corruption in ("missing", "layers", "pair", "length", "expanded_heads", "type"):
            with self.subTest(corruption=corruption):
                def corrupt(outputs, past):
                    cache = outputs.past_key_values
                    if corruption == "missing":
                        outputs.past_key_values = None
                    elif corruption == "layers":
                        outputs.past_key_values = cache[:1]
                    elif corruption == "pair":
                        cache[0] = (cache[0][0],)
                    elif corruption == "length":
                        cache[0] = tuple(value[:, :-1] for value in cache[0])
                    elif corruption == "expanded_heads":
                        cache[0] = tuple(value.repeat(1, 1, 2, 1) for value in cache[0])
                    else:
                        cache[0] = (None, None)

                with self.recording(transform=corrupt):
                    with self.assertRaisesRegex(ValueError, "cache"):
                        fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32")

    def test_malformed_logits_and_config_are_rejected(self):
        for invalid in (None, torch.zeros(1, 1, 31), torch.zeros(1, 1, 32, dtype=torch.long)):
            def corrupt(outputs, past):
                outputs.logits = invalid

            original = self.model.forward

            def forward(*args, **kwargs):
                outputs = original(*args, **kwargs)
                corrupt(outputs, None)
                return outputs

            with self.subTest(logits=type(invalid)), patch.object(self.model, "forward", side_effect=forward):
                with self.assertRaisesRegex(ValueError, "floating logits"):
                    fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32")
        for name, invalid in (("vocab_size", 0), ("num_hidden_layers", True),
                              ("max_position_embeddings", None), ("num_key_value_heads", 3)):
            with self.subTest(name=name), patch.object(self.model.config, name, invalid):
                with self.assertRaisesRegex(ValueError, "config"):
                    fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu", "float32")

    def test_no_reference_metadata_is_read_or_inserted_into_prompt(self):
        class InferenceOnlyRow(dict):
            def __getitem__(self, key):
                if key not in {"question", "choices"}:
                    raise AssertionError(f"Unexpected reference field access {key}")
                return super().__getitem__(key)

        self.row = InferenceOnlyRow(self.row)
        result, _ = self.compare(transform=self.script([10, 2]))
        self.assertEqual(result["output"], "A")
        messages = copy.deepcopy(self.tokenizer.messages)
        self.row.update(answer=object(), rationale=object(), split=object())
        self.compare(transform=self.script([10, 2]))
        self.assertEqual(self.tokenizer.messages[-2:], messages[-2:])

    def test_timing_and_throughput_scope(self):
        with self.recording(transform=self.script([21])):
            with patch.object(fast_inference.time, "perf_counter",
                              side_effect=[10.0, 10.01, 20.0, 20.02]) as clock:
                original_decode = self.tokenizer.decode

                def decode(*args, **kwargs):
                    self.assertEqual(clock.call_count, 4)
                    return original_decode(*args, **kwargs)

                with patch.object(self.tokenizer, "decode", side_effect=decode):
                    with patch.object(fast_inference, "_synchronize") as synchronize:
                        result = fast_inference.predict_one(self.model, self.tokenizer, self.row,
                                                             torch.device("cpu"), "float32")
        self.assertAlmostEqual(result["latency_ms"], 10.0)
        self.assertAlmostEqual(result["generation_latency_ms"], 20.0)
        self.assertAlmostEqual(result["total_latency_ms"], 30.0)
        self.assertAlmostEqual(result["tokens_per_second"], 200.0)
        self.assertEqual(synchronize.call_count, 4)
        self.assertTrue(all(call.args == (torch.device("cpu"),) for call in synchronize.call_args_list))
        self.assertIn("excludes prefill", result["timing_scope"]["generation_latency_ms"])
        self.assertIn("including EOS", result["timing_scope"]["tokens_per_second"])

    def test_synchronization_targets_explicit_device_without_running_cuda(self):
        # Mocked synchronization only. No CUDA initialization or model execution.
        with patch.object(torch.cuda, "synchronize") as synchronize:
            fast_inference._synchronize(torch.device("cpu"))
            synchronize.assert_not_called()
            target = torch.device("cuda:3")
            fast_inference._synchronize(target)
            synchronize.assert_called_once_with(target)

    def test_cpu_prediction_never_checks_or_initializes_cuda(self):
        with patch.object(torch.cuda, "is_available", side_effect=AssertionError("CPU only")):
            with patch.object(torch.cuda, "synchronize", side_effect=AssertionError("CPU only")):
                fast_inference.predict_one(self.model, self.tokenizer, self.row, "cpu:0", "float32")


if __name__ == "__main__":
    unittest.main()
