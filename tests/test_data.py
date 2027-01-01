"""CPU-only tests for the public data contract and adversarial bundle auditing."""

from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from minimind_lab.data import (DATA_DIR, LABELS, PAYLOAD_FILES, SPLITS, TOPICS,
                               audit_dataset, build_dataset, load_rows, render_prompt)


class DataTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix=".test-data-", dir=DATA_DIR)
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        for name in (*PAYLOAD_FILES, "manifest.json"):
            shutil.copyfile(DATA_DIR / name, self.directory / name)

    def rows(self, split="train"):
        return load_rows(self.directory / f"{split}.jsonl")

    def write_rows(self, rows, split="train"):
        (self.directory / f"{split}.jsonl").write_text(
            "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
            encoding="utf-8", newline="\n")

    def assert_audit_error(self, fragment):
        report = audit_dataset(self.directory)
        self.assertFalse(report["ok"], report)
        self.assertFalse(report["valid"])
        self.assertIn(fragment, "\n".join(report["errors"]))

    def test_committed_dataset_exact_counts_and_balanced_labels(self):
        report = audit_dataset(DATA_DIR)
        self.assertTrue(report["ok"], report["errors"])
        self.assertEqual(report["counts"], dict(train=168, validation=48, test=72))
        self.assertEqual(report["family_counts"], dict(train=56, validation=16, test=24))
        self.assertEqual(report["total_families"], 96)
        self.assertEqual(report["total_rows"], 288)
        for split, amount in (("train", 42), ("validation", 12), ("test", 18)):
            self.assertEqual(report["answer_counts"][split], dict.fromkeys(LABELS, amount))
            self.assertEqual(set(report["per_topic"]), set(TOPICS))
            for topic in TOPICS:
                answers = report["per_topic"][topic][split]["answers"].values()
                self.assertLessEqual(max(answers) - min(answers), 1)

    def test_group_split_and_distinct_variant_positions(self):
        all_families, questions = set(), set()
        for split in SPLITS:
            rows = self.rows(split)
            families = {row["family_id"] for row in rows}
            self.assertFalse(all_families & families)
            all_families.update(families)
            self.assertEqual(Counter(row["family_id"] for row in rows), dict.fromkeys(families, 3))
            for family_id in families:
                variants = [row for row in rows if row["family_id"] == family_id]
                self.assertEqual(len({row["answer"] for row in variants}), 3)
                self.assertEqual(len({row["choices"][row["answer"]] for row in variants}), 1)
            for row in rows:
                self.assertNotIn(row["question"], questions)
                questions.add(row["question"])

    def test_build_is_byte_reproducible_and_catalog_order_independent(self):
        first = self.directory / "first"
        manifest = build_dataset(first)
        for name in (*PAYLOAD_FILES, "manifest.json"):
            self.assertEqual((first / name).read_bytes(), (DATA_DIR / name).read_bytes(), name)
        self.assertEqual(manifest["seed"], 42)
        catalog = json.loads((first / "families.json").read_text(encoding="utf-8"))
        catalog["families"].reverse()
        (first / "families.json").write_text(json.dumps(catalog, ensure_ascii=False), encoding="utf-8")
        with patch("minimind_lab.data.DATA_DIR", first):
            build_dataset(self.directory / "second")
        for split in SPLITS:
            self.assertEqual((first / f"{split}.jsonl").read_bytes(),
                             (self.directory / "second" / f"{split}.jsonl").read_bytes())

    def test_manifest_hashes_and_provenance(self):
        manifest = json.loads((self.directory / "manifest.json").read_text(encoding="utf-8"))
        self.assertTrue(manifest["provenance"]["ai_authored"])
        self.assertFalse(manifest["provenance"]["human_independently_reviewed"])
        self.assertEqual(set(manifest["files"]), set(PAYLOAD_FILES))
        for name, record in manifest["files"].items():
            payload = (self.directory / name).read_bytes()
            self.assertEqual(record, dict(sha256=hashlib.sha256(payload).hexdigest(), bytes=len(payload)))

    def test_prompt_has_fixed_choice_order_and_excludes_review_fields(self):
        row = self.rows()[0]
        prompt = render_prompt(row)
        inference = {"question": row["question"], "choices": dict(reversed(list(row["choices"].items())))}
        self.assertEqual(prompt, render_prompt(inference))
        self.assertIn("仅输出一个大写字母", prompt)
        self.assertTrue(prompt.endswith("答案："))
        altered = dict(row, answer="SENTINEL_ANSWER", rationale="SENTINEL_RATIONALE",
                       family_id="SENTINEL_FAMILY", source_ids=["SENTINEL_SOURCE"], split="SENTINEL_SPLIT")
        self.assertEqual(prompt, render_prompt(altered))
        self.assertNotIn("SENTINEL", prompt)
        self.assertNotIn(row["rationale"], prompt)
        for label in LABELS:
            self.assertIn(f"{label}. {row['choices'][label]}", prompt)

    def test_load_rejects_missing_fields_and_wrong_types(self):
        valid = self.rows()[0]
        cases = []
        for field in valid:
            missing = deepcopy(valid)
            del missing[field]
            cases.append(missing)
        for field, value in (("id", 3), ("family_id", []), ("topic", {}),
                             ("question", " "), ("rationale", None), ("answer", ""),
                             ("answer", "AB"), ("answer", "a"), ("answer", ["A"]),
                             ("split", "dev"), ("split", []), ("source_ids", "source"),
                             ("source_ids", []), ("source_ids", [None]),
                             ("source_ids", ["same", "same"])):
            cases.append(dict(valid, **{field: value}))
        cases.extend([None, [], 7, "row"])
        for index, case in enumerate(cases):
            with self.subTest(index=index):
                self.write_rows([case])
                with self.assertRaisesRegex(ValueError, r"train.jsonl:1"):
                    self.rows()
                self.assertFalse(audit_dataset(self.directory)["ok"])

    def test_load_and_prompt_reject_malformed_choices(self):
        valid = self.rows()[0]
        cases = [None, [], dict(A="a", B="b", C="c"),
                 dict(A="a", B="b", C="c", D="d", E="e"),
                 dict(A="a", B="b", C="c", D=""),
                 dict(A="a", B="b", C="c", D=7),
                 dict(A="a", B="b", C="c", D=" Ａ。")]
        for choices in cases:
            with self.subTest(choices=choices):
                row = dict(valid, choices=choices)
                self.write_rows([row])
                with self.assertRaises(ValueError):
                    self.rows()
                with self.assertRaises(ValueError):
                    render_prompt(row)

    def test_bad_json_blank_lines_duplicate_keys_and_nonfinite_values(self):
        path = self.directory / "train.jsonl"
        for text in ("", "\n", "{broken}\n", '{"id":1,"id":2}\n',
                     '{"value":NaN}\n', '{"value":Infinity}\n', '[1,2]\n'):
            with self.subTest(text=text):
                path.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    self.rows()
                self.assertFalse(audit_dataset(self.directory)["ok"])

    def test_duplicate_ids_are_rejected_by_loader_and_audit(self):
        rows = self.rows()
        rows.append(deepcopy(rows[0]))
        self.write_rows(rows)
        with self.assertRaisesRegex(ValueError, "duplicate row id"):
            self.rows()
        self.assert_audit_error("duplicate row id")

    def test_cross_split_family_leakage(self):
        train, test = self.rows(), self.rows("test")
        moved = dict(train.pop(0), split="test")
        test.append(moved)
        self.write_rows(train)
        self.write_rows(test, "test")
        self.assert_audit_error("family leakage across splits")

    def test_topic_and_family_namespace_consistency(self):
        rows = self.rows()
        rows[0]["topic"] = "storage"
        self.write_rows(rows)
        self.assert_audit_error("family_id/topic")

    def test_unknown_topic_and_bad_variant_id(self):
        rows = self.rows()
        rows[0]["topic"] = "unlisted"
        rows[0]["id"] += ".extra"
        self.write_rows(rows)
        self.assert_audit_error("unknown topic")
        self.assert_audit_error("row id/family_id/variant")

    def test_split_field_and_missing_variant(self):
        rows = self.rows()
        rows[0]["split"] = "validation"
        rows.pop(1)
        self.write_rows(rows)
        self.assert_audit_error("split field disagrees")
        self.assert_audit_error("exactly variants")

    def test_normalized_question_leakage_across_different_families(self):
        train, test = self.rows(), self.rows("test")
        test[0]["question"] = "请分析以下实验情境。\n" + train[0]["question"] + "　。\n"
        self.write_rows(test, "test")
        self.assert_audit_error("duplicate question/scenario stem")

    def test_wrong_answer_and_source_detected_after_manifest_rehash(self):
        rows = self.rows()
        rows[0]["answer"] = LABELS[(LABELS.index(rows[0]["answer"]) + 1) % 4]
        rows[0]["source_ids"] = ["nonexistent-source"]
        self.write_rows(rows)
        path = self.directory / "train.jsonl"
        manifest_path = self.directory / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        payload = path.read_bytes()
        manifest["files"]["train.jsonl"] = dict(sha256=hashlib.sha256(payload).hexdigest(), bytes=len(payload))
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        self.assert_audit_error("differs from versioned family generation")
        self.assert_audit_error("inconsistent scenario/choices/correct answer")

    def test_missing_file_invalid_utf8_and_card_tamper(self):
        (self.directory / "test.jsonl").unlink()
        self.assert_audit_error("test.jsonl")
        (self.directory / "test.jsonl").write_bytes(b"\xff")
        self.assert_audit_error("test.jsonl")
        (self.directory / "DATA_CARD.md").write_text("changed", encoding="utf-8")
        self.assert_audit_error("manifest mismatch for files")

    def test_malformed_catalog_and_sources_do_not_crash_audit(self):
        original_catalog = (self.directory / "families.json").read_bytes()
        for value in (None, [], {}, dict(schema_version=1, families=[None])):
            with self.subTest(catalog=value):
                (self.directory / "families.json").write_text(json.dumps(value), encoding="utf-8")
                self.assertFalse(audit_dataset(self.directory)["ok"])
        (self.directory / "families.json").write_bytes(original_catalog)
        for value in (None, [], {}, dict(sources=[None]), dict(sources=[dict(id=[])])):
            with self.subTest(sources=value):
                (self.directory / "sources.json").write_text(json.dumps(value), encoding="utf-8")
                self.assertFalse(audit_dataset(self.directory)["ok"])

    def test_catalog_duplicate_stems_concepts_and_source_topic_mismatch(self):
        path = self.directory / "families.json"
        catalog = json.loads(path.read_text(encoding="utf-8"))
        catalog["families"][1]["question"] = catalog["families"][0]["question"]
        catalog["families"][1]["concept_id"] = catalog["families"][0]["concept_id"]
        catalog["families"][1]["source_ids"] = ["ostep-ssd"]
        path.write_text(json.dumps(catalog, ensure_ascii=False), encoding="utf-8")
        self.assert_audit_error("duplicate scenario stem")
        self.assert_audit_error("duplicate concept_id")
        self.assert_audit_error("does not cover topic")

    def test_selected_numerical_labels_with_independent_trace_simulation(self):
        catalog = json.loads((self.directory / "families.json").read_text(encoding="utf-8"))
        families = {family["family_id"]: family for family in catalog["families"]}
        def faults(sequence, capacity, lru=False):
            resident, misses = [], 0
            for page in sequence:
                if page not in resident:
                    misses += 1
                    if len(resident) == capacity:
                        resident.pop(0)
                    resident.append(page)
                elif lru:
                    resident.remove(page)
                    resident.append(page)
            return misses
        self.assertEqual(families["page_replacement.009"]["correct"],
                         f"{faults([2, 5, 2, 7, 8, 5], 3)}次")
        self.assertEqual(families["page_replacement.010"]["correct"],
                         f"{faults([4, 6, 4, 9, 6], 2, lru=True)}次")
        expected = {"scheduling.001": "10毫秒", "scheduling.004": "6毫秒",
                    "virtual_memory.002": "9241", "virtual_memory.005": "32KiB",
                    "virtual_memory.007": "3288字节", "cpu_cache.005": "5纳秒",
                    "cpu_cache.010": "4毫秒", "cpu_cache.011": "16周期",
                    "cpu_cache.012": "2.5纳秒", "storage.002": "4毫秒",
                    "storage.006": "8TB", "storage.012": "3"}
        for family_id, answer in expected.items():
            self.assertEqual(families[family_id]["correct"], answer, family_id)

    def test_cli_audit_exit_status(self):
        script = DATA_DIR.parent / "scripts" / "build_dataset.py"
        valid = subprocess.run([sys.executable, "-B", str(script), "--audit-only",
                                "--output", str(self.directory)], capture_output=True)
        self.assertEqual(valid.returncode, 0, valid.stderr.decode(errors="replace"))
        self.assertTrue(json.loads(valid.stdout)["ok"])
        (self.directory / "manifest.json").write_text("{}", encoding="utf-8")
        invalid = subprocess.run([sys.executable, "-B", str(script), "--audit-only",
                                  "--output", str(self.directory)], capture_output=True)
        self.assertEqual(invalid.returncode, 1)
        self.assertFalse(json.loads(invalid.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
