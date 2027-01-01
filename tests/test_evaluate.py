import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import torch

from minimind_lab.evaluate import load_experiment_model, parse_generation, predict_one
from minimind_lab.runtime import chat_prefix, compatibility_hashes, sha256


class FakeTokenizer:
    eos_token_id = 2

    def apply_chat_template(self, messages, **kwargs):
        return messages[0]["content"]

    def encode(self, text, **kwargs):
        return [ord(text)] if text in "ABCD" else [1, 3, 4]

    def decode(self, ids, **kwargs):
        return "A"


class FakeModel:
    def __call__(self, ids, **kwargs):
        logits = torch.zeros(1, 1, 80)
        logits[0, 0, ord("B")] = 5
        return SimpleNamespace(logits=logits)

    def generate(self, ids, **kwargs):
        return torch.cat((ids, torch.tensor([[65, 2]])), dim=1)


class EvaluateTests(unittest.TestCase):
    def test_generation_parser_rejects_explanations(self):
        for text in ("A", " B。 ", "C!", "D！"):
            self.assertIn(parse_generation(text), "ABCD")
        for text in ("答案A", "A因为", "A B", "", "a"):
            self.assertEqual(parse_generation(text), "INVALID")

    def test_scoring_and_generation_are_separate(self):
        row = {"id": "fixture", "question": "哪一项成立？",
               "choices": dict(zip("ABCD", ("甲", "乙", "丙", "丁"))),
               "answer": "D", "rationale": "secret reference"}
        result = predict_one(FakeModel(), FakeTokenizer(), row, "cpu", "float32", 6)
        self.assertEqual(result["prediction"], "B")
        self.assertEqual(result["generation_prediction"], "A")
        self.assertEqual(result["token_count"], 2)
        self.assertGreaterEqual(result["latency_ms"], 0)
        changed = {**row, "answer": "A", "rationale": "different secret"}
        self.assertEqual(chat_prefix(FakeTokenizer(), row), chat_prefix(FakeTokenizer(), changed))

    def test_adapter_identity_checked_before_model_loading(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            weights, adapter = root / "base.pth", root / "adapter.pt"
            weights.write_bytes(b"base")
            adapter.write_bytes(b"adapter")
            metadata = {"base_sha256": sha256(weights), "adapter_sha256": sha256(adapter),
                        "compatibility_hashes": {"wrong_tokenizer": "mismatch"}}
            adapter.with_suffix(".json").write_text(json.dumps(metadata), encoding="utf-8")
            with patch("minimind_lab.evaluate.load_model") as loader:
                with self.assertRaisesRegex(ValueError, "tokenizer"):
                    load_experiment_model(weights, adapter, "cpu", "float32")
                loader.assert_not_called()


if __name__ == "__main__":
    unittest.main()
