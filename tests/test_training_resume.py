import argparse
import copy
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import torch

from minimind_lab.training import train


class TinyLM(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = torch.nn.Embedding(16, 8)
        self.q_proj = torch.nn.Linear(8, 16, bias=False)

    def forward(self, input_ids, attention_mask=None):
        return SimpleNamespace(logits=self.q_proj(self.embedding(input_ids)))


class ResumeTests(unittest.TestCase):
    def test_epoch_resume_matches_uninterrupted_with_dropout_and_tail(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            weights = root / "base.pth"
            weights.write_bytes(b"test fixture, patched loader")
            for split in ("train", "validation", "test"):
                (root / f"{split}.jsonl").write_text("{}\n", encoding="utf-8")
            config = {"name": "fixture", "seed": 42, "rank": 2, "alpha": 4.0,
                      "targets": ["q_proj"], "dropout": 0.15, "epochs": 2,
                      "batch_size": 1, "accumulation_steps": 3, "max_length": 16,
                      "learning_rate": 0.01, "warmup_ratio": 0.1, "grad_clip": 1.0, "dtype": "float32"}
            config_path = root / "config.json"
            config_path.write_text(json.dumps(config), encoding="utf-8")
            rows = [{"input_ids": [1, 2 + i, 3, 4], "labels": [-100, -100, 3, 4]} for i in range(5)]

            def loader(*args, **kwargs):
                return TinyLM(), SimpleNamespace(pad_token_id=0), {}

            def arguments(output, resume=False, stop=None):
                return argparse.Namespace(weights=str(weights), config=str(config_path), data=str(root),
                                          output=str(root / output), device="cpu", resume=resume, stop_after_epoch=stop)

            with patch("minimind_lab.training.load_model", side_effect=loader), \
                    patch("minimind_lab.training.encode_example", side_effect=lambda tokenizer, row, length: row), \
                    patch("minimind_lab.training.environment", return_value={"source_hashes": {}}), \
                    patch("minimind_lab.data.audit_dataset", return_value={"ok": True}), \
                    patch("minimind_lab.data.load_rows", return_value=rows):
                train(arguments("whole"))
                train(arguments("resumed", stop=1))
                train(arguments("resumed", resume=True))
            whole = torch.load(root / "whole" / "latest.pt", weights_only=True)
            resumed = torch.load(root / "resumed" / "latest.pt", weights_only=True)
            self.assertEqual(whole["global_step"], 4)
            self.assertEqual(whole["global_step"], resumed["global_step"])
            for key in whole["adapter"]:
                self.assertTrue(torch.equal(whole["adapter"][key], resumed["adapter"][key]), key)
            self.assertEqual(whole["best"], resumed["best"])


if __name__ == "__main__":
    unittest.main()
