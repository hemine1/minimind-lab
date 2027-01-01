"""Oracle semantics, independent verification, and held-out bundle integrity."""
from collections import Counter, defaultdict
import importlib.util
import json
import os
from pathlib import Path
import random
import tempfile
import unittest

from minimind_lab.data import load_rows, render_prompt
from minimind_lab.paging import (
    DEFAULT_OUTPUT, ROOT, SEED, TOKEN_LIMIT, _main_overlap_snapshot, audit_challenge,
    canonical_family_id, canonical_references, generate_challenge,
    naive_reference, solve_fifo, solve_lru, solve_paging, validate_solvers,
)


class PagingSolverTests(unittest.TestCase):
    def test_hand_checked_hit_order_and_eviction(self):
        refs = [1, 2, 1, 3, 1, 2]
        fifo, lru = solve_fifo(refs, 2), solve_lru(refs, 2)
        self.assertEqual((fifo.faults, lru.faults), (5, 4))
        self.assertEqual(fifo.trace[2].policy_order, (1, 2))
        self.assertEqual(lru.trace[2].policy_order, (2, 1))
        self.assertEqual((fifo.trace[3].evicted, lru.trace[3].evicted), (1, 2))
        self.assertEqual([s.index for s in lru.trace if not s.hit], [1, 2, 4, 6])
        self.assertEqual(lru.trace[0].resident_pages, (1,))
        self.assertIsNone(lru.trace[0].evicted)

    def test_empty_repeated_single_frame_and_sufficient_capacity(self):
        for solver in (solve_fifo, solve_lru):
            self.assertEqual(solver([], 1).trace, ())
            self.assertEqual(solver([], 1).faults, 0)
            self.assertEqual(solver([4, 4, 4], 1).faults, 1)
            self.assertEqual(solver([0, 1, 0, 2], 1).faults, 4)
            self.assertEqual(solver([0, 1, 0, 2], 3).faults, 3)

    def test_fifo_belady_counterexample_does_not_impose_lru_property(self):
        refs = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
        self.assertEqual([solve_fifo(refs, k).faults for k in (3, 4)], [9, 10])
        self.assertLessEqual(solve_lru(refs, 4).faults, solve_lru(refs, 3).faults)

    def test_invalid_input_is_rejected(self):
        for frames in (0, -1, True, 1.5, "2", None):
            for solver in (solve_fifo, solve_lru):
                with self.subTest(frames=frames), self.assertRaises(ValueError):
                    solver([0], frames)
        for refs in ([True], [-1], [1.5], ["1"], None):
            with self.subTest(refs=refs), self.assertRaises(ValueError):
                solve_fifo(refs, 2)
        with self.assertRaises(ValueError):
            solve_paging([1], 2, "OPT")
        with self.assertRaises(ValueError):
            canonical_family_id([1], 2, "")
        with self.assertRaises(ValueError):
            validate_solvers(0)

    def test_fixed_seed_10000_cases_and_lru_monotonicity(self):
        report = validate_solvers(10_000, SEED)
        self.assertEqual(report["full_trace_comparisons"], 20_000)
        self.assertEqual(report["lru_capacity_comparisons"], 70_000)
        self.assertTrue(report["full_trace_agreement"])
        self.assertTrue(report["lru_monotonicity_passed"])

    def test_canonical_renaming_and_algorithm_grouping(self):
        self.assertEqual(canonical_references([9, 3, 9, 8, 3]), (0, 1, 0, 2, 1))
        first = canonical_family_id([9, 3, 9, 8, 3], 2, "FIFO")
        renamed = canonical_family_id([11, 0, 11, 4, 0], 2, "LRU")
        self.assertEqual(first, renamed)
        self.assertNotEqual(first, canonical_family_id([9, 3, 9, 8, 3], 3))
        self.assertNotEqual(first, canonical_family_id([9, 3, 8, 9, 3], 2))
        rng = random.Random(19)
        for _ in range(100):
            refs = [rng.randrange(7) for _ in range(16)]
            mapping = dict(zip(range(7), rng.sample(range(20, 100), 7)))
            renamed_refs = [mapping[value] for value in refs]
            for algorithm in ("FIFO", "LRU"):
                self.assertEqual(canonical_family_id(refs, 3, algorithm),
                                 canonical_family_id(renamed_refs, 3, algorithm))
                self.assertEqual(solve_paging(refs, 3, algorithm).faults,
                                 solve_paging(renamed_refs, 3, algorithm).faults)


class PagingChallengeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.families, cls.solutions = generate_challenge()

    def test_120_test_rows_60_families_and_answer_balance(self):
        self.assertEqual((len(self.rows), len(self.families)), (120, 60))
        self.assertEqual(len({row["id"] for row in self.rows}), 120)
        self.assertEqual(set(Counter(r["family_id"] for r in self.rows).values()), {2})
        self.assertEqual(Counter(r["answer"] for r in self.rows),
                         {label: 30 for label in "ABCD"})
        for row in self.rows:
            self.assertEqual(set(row), {"id", "family_id", "topic", "question",
                             "choices", "answer", "rationale", "source_ids", "split"})
            self.assertEqual(row["split"], "test")
            self.assertEqual(row["topic"], "page_replacement")
            self.assertIn("共发生几次缺页", row["question"])
            self.assertNotIn(row["rationale"], render_prompt(row))

    def test_unique_correct_decoys_replay_and_trace_invariants(self):
        policy_labels = defaultdict(Counter)
        for row, saved in zip(self.rows, self.solutions):
            result = solve_paging(saved["references"], saved["frame_count"], saved["algorithm"])
            self.assertEqual(row["id"], saved["id"])
            self.assertEqual(result, naive_reference(result.references, result.frame_count, result.algorithm))
            self.assertEqual(row["family_id"], canonical_family_id(
                result.references, result.frame_count, result.algorithm))
            values = [int(value.removesuffix("次")) for value in row["choices"].values()]
            self.assertEqual(len(set(values)), 4)
            self.assertEqual(values.count(result.faults), 1)
            self.assertEqual(row["choices"][row["answer"]], f"{result.faults}次")
            self.assertTrue(all(len(set(result.references)) <= n <= len(result.references) for n in values))
            policy_labels[result.algorithm][row["answer"]] += 1
            previous = set()
            for step in result.trace:
                self.assertLessEqual(len(step.resident_pages), result.frame_count)
                self.assertEqual(set(step.policy_order), set(step.resident_pages))
                self.assertIn(step.page, step.resident_pages)
                self.assertEqual(step.hit, step.page in previous)
                if step.evicted is not None:
                    self.assertFalse(step.hit)
                    self.assertIn(step.evicted, previous)
                    self.assertNotIn(step.evicted, step.resident_pages)
                previous = set(step.resident_pages)
        self.assertEqual(set(policy_labels), {"FIFO", "LRU"})
        for counts in policy_labels.values():
            self.assertEqual(counts, {label: 15 for label in "ABCD"})

    def test_option_variants_and_algorithm_pairs_share_canonical_families(self):
        by_id = {row["id"]: row for row in self.rows}
        kinds = Counter(f["variant_kind"] for f in self.families)
        self.assertEqual(kinds, {"option_permutation": 30,
                                "algorithm_pair_with_option_permutation": 30})
        seen = set()
        for family in self.families:
            key = (family["frame_count"], tuple(canonical_references(family["references"])))
            self.assertNotIn(key, seen)
            seen.add(key)
            first, second = [by_id[v["id"]] for v in family["variants"]]
            self.assertEqual(first["family_id"], second["family_id"])
            if family["variant_kind"] == "option_permutation":
                self.assertEqual(first["question"], second["question"])
                self.assertEqual(set(first["choices"].values()), set(second["choices"].values()))
                self.assertNotEqual(first["answer"], second["answer"])
            else:
                self.assertNotEqual(first["choices"][first["answer"]],
                                    second["choices"][second["answer"]])

    def test_deterministic_generation(self):
        self.assertEqual((self.rows, self.families, self.solutions), generate_challenge())
        self.assertNotEqual(self.rows, generate_challenge(SEED + 1)[0])

    def test_published_artifacts_match_generation_and_main_schema(self):
        self.assertEqual(load_rows(DEFAULT_OUTPUT / "test.jsonl"), self.rows)
        saved = [json.loads(line) for line in
                 (DEFAULT_OUTPUT / "solutions.jsonl").read_text(encoding="utf-8").splitlines()]
        # JSON turns immutable trace tuples into lists.
        self.assertEqual(saved, json.loads(json.dumps(self.solutions)))
        sources = json.loads((DEFAULT_OUTPUT / "sources.json").read_text(encoding="utf-8"))
        known = {source["id"] for source in sources["sources"]}
        self.assertTrue(all(set(row["source_ids"]) <= known for row in self.rows))

    def test_main_overlap_detects_renaming_and_algorithm_variants(self):
        family = self.families[0]
        refs = family["references"]
        renamed = {page: index + 20 for index, page in enumerate(set(refs))}
        sequence = "、".join(str(renamed[page]) for page in refs)
        catalog = {"families": [{"family_id": "test-main", "topic": "page_replacement",
                   "question": f"初始为空的{family['frame_count']}个页框使用精确LRU，"
                               f"访问顺序为{sequence}。整个序列共有几次缺页？"}]}
        with tempfile.TemporaryDirectory(prefix="test-overlap-", dir=DEFAULT_OUTPUT) as tmp:
            path = Path(tmp) / "families.json"
            path.write_text(json.dumps(catalog, ensure_ascii=False), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "overlaps main dataset"):
                _main_overlap_snapshot(self.rows, self.families, Path(tmp))

    def test_main_overlap_discloses_unrecognized_questions(self):
        catalog = {"families": [{"family_id": "conceptual", "topic": "page_replacement",
                   "question": "解释FIFO。"}]}
        with tempfile.TemporaryDirectory(prefix="test-overlap-", dir=DEFAULT_OUTPUT) as tmp:
            (Path(tmp) / "families.json").write_text(
                json.dumps(catalog, ensure_ascii=False), encoding="utf-8")
            report = _main_overlap_snapshot(self.rows, self.families, Path(tmp))
            self.assertEqual(report["unrecognized_paging_questions"], 1)
            self.assertEqual(report["recognized_numeric_scene_families"], 0)
            self.assertTrue(report["no_detected_overlap"])


@unittest.skipUnless(importlib.util.find_spec("transformers"),
                     "local transformers/tokenizer required for exact token tests")
class PagingTokenAndIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from transformers import AutoTokenizer
        cls.tokenizer_dir = ROOT / "vendor" / "minimind" / "model"
        cls.tokenizer = AutoTokenizer.from_pretrained(
            str(cls.tokenizer_dir), local_files_only=True, trust_remote_code=False)

    def test_all_chat_prefixes_fit_384_without_truncation(self):
        rows = load_rows(DEFAULT_OUTPUT / "test.jsonl")
        for row in rows:
            prefix = self.tokenizer.apply_chat_template(
                [{"role": "user", "content": render_prompt(row)}],
                tokenize=False, add_generation_prompt=True)
            length = len(self.tokenizer.encode(prefix, add_special_tokens=False))
            self.assertLessEqual(length, TOKEN_LIMIT, row["id"])

    def test_published_integrity_and_tampering_detection(self):
        report = audit_challenge(DEFAULT_OUTPUT, self.tokenizer, self.tokenizer_dir)
        self.assertTrue(report["ok"])
        with tempfile.TemporaryDirectory(prefix="test-integrity-", dir=DEFAULT_OUTPUT) as tmp:
            directory = Path(tmp)
            for source in DEFAULT_OUTPUT.iterdir():
                if source.is_file():
                    (directory / source.name).write_bytes(source.read_bytes())
            data = directory / "test.jsonl"
            data.write_bytes(data.read_bytes() + b" ")
            with self.assertRaisesRegex(ValueError, "integrity mismatch"):
                audit_challenge(directory, self.tokenizer, self.tokenizer_dir)


if __name__ == "__main__":
    unittest.main()
