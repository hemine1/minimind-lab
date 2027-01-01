"""CPU acceptance checks for checkpoint provenance and experiment selection.

Model loading and dataset auditing are isolated from external assets.
Regressions assert the required behavior without skips or expected failures.
"""

import argparse
import contextlib
import copy
import importlib.util
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import torch

from minimind_lab import evaluate, training
from minimind_lab.lora import adapter_state_dict, inject_lora
from minimind_lab.runtime import collate_examples, compatibility_hashes, sha256


ROOT = Path(__file__).resolve().parents[1]
NAMES = ("qo-r4", "qo-r8", "qkvo-r8")


class TinyLM(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = torch.nn.Embedding(16, 8)
        self.q_proj = torch.nn.Linear(8, 16, bias=False)

    def forward(self, input_ids, attention_mask=None, logits_to_keep=0):
        logits = self.q_proj(self.embedding(input_ids))
        if logits_to_keep:
            logits = logits[:, -logits_to_keep:]
        return SimpleNamespace(logits=logits)


class AcceptanceRegressions(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.weights = self.root / "base.pth"
        self.weights.write_bytes(b"isolated loader fixture")
        for split in ("train", "validation", "test"):
            (self.root / f"{split}.jsonl").write_text("{}\n", encoding="utf-8")
        self.config = {
            "name": "acceptance-fixture", "seed": 42, "rank": 2, "alpha": 4.0,
            "targets": ["q_proj"], "dropout": 0.15, "epochs": 2,
            "batch_size": 1, "accumulation_steps": 3, "max_length": 16,
            "learning_rate": 0.01, "warmup_ratio": 0.1, "grad_clip": 1.0,
            "dtype": "float32",
        }
        self.config_path = self.root / "config.json"
        self.rows = [
            {"input_ids": [1, 2 + i, 3, 4], "labels": [-100, -100, 3, 4]}
            for i in range(5)
        ]

    def arguments(self, name, *, resume=False, stop=None):
        return argparse.Namespace(
            weights=str(self.weights), config=str(self.config_path), data=str(self.root),
            output=str(self.root / name), device="cpu", resume=resume, stop_after_epoch=stop,
        )

    @contextlib.contextmanager
    def training_fixture(self):
        with contextlib.ExitStack() as stack:
            stack.enter_context(patch.object(
                training, "load_model",
                side_effect=lambda *a, **k: (TinyLM(), SimpleNamespace(pad_token_id=0), {}),
            ))
            stack.enter_context(patch.object(
                training, "encode_example", side_effect=lambda tokenizer, row, length: row,
            ))
            stack.enter_context(patch.object(training, "environment", return_value={"source_hashes": {}}))
            stack.enter_context(patch("minimind_lab.data.audit_dataset", return_value={"ok": True}))
            stack.enter_context(patch("minimind_lab.data.load_rows", return_value=self.rows))
            stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            yield

    def run_training(self, name, *, config=None, resume=False, stop=None):
        self.config_path.write_text(json.dumps(config or self.config), encoding="utf-8")
        training.train(self.arguments(name, resume=resume, stop=stop))

    def matrix(self):
        spec = importlib.util.spec_from_file_location("acceptance_matrix", ROOT / "scripts/run_experiments.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.ROOT = self.root
        return module

    def prepare_candidates(self, *, complete):
        (self.root / "data").mkdir(exist_ok=True)
        (self.root / "configs").mkdir(exist_ok=True)
        data_hashes = {}
        for split in ("train", "validation", "test"):
            path = self.root / "data" / f"{split}.jsonl"
            path.write_text(f"{split} control-flow fixture\n", encoding="utf-8")
            data_hashes[split] = sha256(path)
        for index, name in enumerate(NAMES):
            target = self.root / name
            target.mkdir()
            config = json.loads((ROOT / "configs" / f"{name}.json").read_text(encoding="utf-8-sig"))
            (self.root / "configs" / f"{name}.json").write_text(json.dumps(config), encoding="utf-8")
            (target / "adapter.pt").write_bytes(f"{name} control-flow fixture".encode())
            digest = sha256(target / "adapter.pt")
            metadata = {"validation_nll": index + 0.1, "epoch": 1, "adapter_sha256": digest,
                        "config": config, "base_sha256": sha256(self.weights)}
            (target / "adapter.json").write_text(json.dumps(metadata), encoding="utf-8")
            status = {"complete": complete, "completed_epochs": config["epochs"] if complete else 1,
                      "requested_epochs": config["epochs"], "adapter_sha256": digest,
                      "best_validation_nll": index + 0.1}
            (target / "status.json").write_text(json.dumps(status), encoding="utf-8")
            manifest = {"config": config, "base_sha256": sha256(self.weights), "data_hashes": data_hashes}
            (target / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

    def matrix_arguments(self):
        return ["run_experiments.py", "--weights", str(self.weights),
                "--output", str(self.root), "--phase", "evaluate", "--device", "cpu"]

    def test_resume_rejects_checkpoint_from_different_config(self):
        with self.training_fixture():
            self.run_training("run-a", stop=1)
            other = {**self.config, "seed": 123}
            self.run_training("run-b", config=other, stop=1)
            shutil.copyfile(self.root / "run-b/latest.pt", self.root / "run-a/latest.pt")
            with self.assertRaises(ValueError, msg="resume accepted a checkpoint from another seed"):
                self.run_training("run-a", resume=True)

    def test_completed_resume_verifies_published_adapter_digest(self):
        config = {**self.config, "epochs": 1}
        with self.training_fixture():
            self.run_training("run-a", config=config)
            (self.root / "run-a/adapter.pt").write_bytes(b"corrupted published adapter")
            with self.assertRaises(ValueError, msg="completed resume blessed a corrupted adapter"):
                self.run_training("run-a", config=config, resume=True)

    def test_matrix_rejects_incomplete_candidates_before_selection(self):
        self.prepare_candidates(complete=False)
        matrix = self.matrix()
        with patch.object(sys, "argv", self.matrix_arguments()), \
                patch.object(matrix, "execute") as execute:
            with self.assertRaisesRegex(ValueError, "Incomplete"):
                matrix.main()
        self.assertFalse((self.root / "selection.json").exists(),
                         "incomplete candidates were recorded as a final selection")
        execute.assert_not_called()

    def test_matrix_preserves_selection_when_test_predictions_exist(self):
        self.prepare_candidates(complete=True)
        original = {"selected": "qkvo-r8", "test_used_for_selection": False}
        selection = self.root / "selection.json"
        selection.write_text(json.dumps(original), encoding="utf-8")
        before = selection.read_bytes()
        (self.root / "test").mkdir()
        (self.root / "test/base-likelihood.jsonl").write_text("already measured\n", encoding="utf-8")
        matrix = self.matrix()
        with patch.object(sys, "argv", self.matrix_arguments()), \
                patch.object(matrix, "execute") as execute:
            with self.assertRaises(FileExistsError):
                matrix.main()
        self.assertEqual(selection.read_bytes(), before,
                         "selection changed before existing prediction files caused rejection")
        execute.assert_not_called()

    def test_matrix_preflights_each_evidence_directory(self):
        self.prepare_candidates(complete=True)
        matrix = self.matrix()
        for name in ("validation", "test", "validation-report", "test-report"):
            with self.subTest(existing=name):
                evidence = self.root / name
                evidence.mkdir()
                with patch.object(sys, "argv", self.matrix_arguments()), \
                        patch.object(matrix, "execute") as execute:
                    with self.assertRaises(FileExistsError):
                        matrix.main()
                self.assertFalse((self.root / "selection.json").exists())
                execute.assert_not_called()
                evidence.rmdir()

    def test_matrix_verifies_config_base_data_adapter_status_and_score(self):
        self.prepare_candidates(complete=True)
        matrix = self.matrix()
        target = self.root / NAMES[0]
        config_path = self.root / "configs" / f"{NAMES[0]}.json"
        base_hash = sha256(self.weights)
        paths = {name: target / f"{name}.json" for name in ("manifest", "adapter", "status")}
        original = {name: json.loads(path.read_text(encoding="utf-8")) for name, path in paths.items()}
        self.assertEqual(matrix.verify_completed_run(target, config_path, base_hash), original["adapter"])
        cases = [
            ("manifest", ("config", "seed"), 999),
            ("adapter", ("config", "alpha"), 999),
            ("manifest", ("base_sha256",), "wrong"),
            ("adapter", ("base_sha256",), "wrong"),
            *(("manifest", ("data_hashes", split), "wrong") for split in ("train", "validation", "test")),
            ("adapter", ("adapter_sha256",), "wrong"),
            ("status", ("adapter_sha256",), "wrong"),
            ("status", ("complete",), False),
            ("status", ("completed_epochs",), 0),
            ("status", ("requested_epochs",), 99),
            ("adapter", ("validation_nll",), float("inf")),
            ("adapter", ("validation_nll",), float("nan")),
        ]
        for name, keys, value in cases:
            with self.subTest(file=name, keys=keys, value=value):
                records = copy.deepcopy(original)
                changed = records[name]
                for key in keys[:-1]:
                    changed = changed[key]
                changed[keys[-1]] = value
                for record_name, record in records.items():
                    paths[record_name].write_text(json.dumps(record), encoding="utf-8")
                with self.assertRaises(ValueError):
                    matrix.verify_completed_run(target, config_path, base_hash)

    def test_evaluation_rejects_conflicting_adapter_and_run_configs(self):
        run = self.root / "run"
        run.mkdir()
        model = TinyLM()
        targets = inject_lora(model, ("q_proj",), 2, 4.0, 0.15)
        adapter = run / "adapter.pt"
        torch.save(adapter_state_dict(model), adapter)
        metadata = {
            "config": {**self.config, "seed": 123}, "base_sha256": sha256(self.weights),
            "targets": targets, "adapter_sha256": sha256(adapter),
            "epoch": 1, "validation_nll": 1.0,
            "compatibility_hashes": compatibility_hashes(),
            "data_hashes": {split: sha256(self.root / f"{split}.jsonl")
                            for split in ("train", "validation", "test")},
        }
        adapter.with_suffix(".json").write_text(json.dumps(metadata), encoding="utf-8")
        manifest = {"config": self.config, "base_sha256": sha256(self.weights),
                    "data_hashes": metadata["data_hashes"]}
        (run / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        row = {"id": "fixture", "family_id": "fixture", "topic": "scheduling",
               "question": "fixture question", "choices": dict(zip("ABCD", ("one", "two", "three", "four"))),
               "answer": "A", "split": "test"}
        args = argparse.Namespace(data=str(self.root), split="test", output=str(self.root / "evaluation"),
                                  weights=str(self.weights), experiment=[f"fixture={adapter}"],
                                  device="cpu", dtype="float32", greedy_tokens=0)
        prediction = {"prediction": "A", "option_scores": dict(zip("ABCD", (0.0, -1.0, -2.0, -3.0))),
                      "latency_ms": 1.0, "prompt_tokens": 3}
        with patch("minimind_lab.data.audit_dataset", return_value={"ok": True}), \
                patch("minimind_lab.data.load_rows", return_value=[row]), \
                patch.object(evaluate, "environment", return_value={}), \
                patch.object(evaluate, "load_model", return_value=(TinyLM(), object(), {})) as loader, \
                patch.object(evaluate, "predict_one", return_value=prediction), \
                contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(ValueError, "conflicts.*manifest"):
                evaluate.evaluate(args)
        loader.assert_not_called()

    def test_validation_loss_weights_tokens_across_batches(self):
        torch.manual_seed(7)
        model = TinyLM()
        examples = [
            {"input_ids": [1, 2, 3, 4], "labels": [-100, 2, 3, 4]},
            {"input_ids": [1, 5], "labels": [-100, 5]},
        ]
        batch = collate_examples(examples, 0)
        labels = batch.pop("labels")
        with torch.inference_mode():
            loss, count = training.token_loss(model(**batch).logits, labels)
        expected = float(loss) / count
        for batch_size in (1, 2):
            actual = training.validation_loss(model, examples, 0, "cpu", "float32", batch_size)
            self.assertAlmostEqual(actual, expected, places=6)

    def test_training_updates_only_adapter_parameters(self):
        captured = []

        def loader(*args, **kwargs):
            model = TinyLM()
            captured.append((model, copy.deepcopy(model.state_dict())))
            return model, SimpleNamespace(pad_token_id=0), {}

        with self.training_fixture(), patch.object(training, "load_model", side_effect=loader):
            self.run_training("frozen")
        model, before = captured[0]
        self.assertTrue(torch.equal(model.embedding.weight, before["embedding.weight"]))
        self.assertTrue(torch.equal(model.q_proj.base.weight, before["q_proj.weight"]))
        self.assertTrue(model.q_proj.A.requires_grad)
        self.assertTrue(model.q_proj.B.requires_grad)
        self.assertFalse(model.q_proj.base.weight.requires_grad)
        self.assertGreater(int(torch.count_nonzero(model.q_proj.B)), 0)


if __name__ == "__main__":
    unittest.main()
