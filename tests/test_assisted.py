"""CPU-only tests for strict requests and fail-closed paging verification."""
from copy import deepcopy
from dataclasses import replace
from itertools import permutations, product
import json
from pathlib import Path
import random
import socket
import unittest
from unittest.mock import patch

from minimind_lab import assisted, paging
from minimind_lab.assisted import ToolVerificationError, solve_request

_DEFAULT_REFERENCES = object()


def request(algorithm="FIFO", frame_count=2, references=_DEFAULT_REFERENCES):
    return {"algorithm": algorithm, "frame_count": frame_count,
            "references": ([1, 2, 1, 3, 1, 2]
                           if references is _DEFAULT_REFERENCES else references)}


class AssistedRequestTests(unittest.TestCase):
    def test_schema_json_and_honest_provenance(self):
        for algorithm in ("FIFO", "LRU"):
            with self.subTest(algorithm=algorithm):
                payload = request(algorithm)
                result = solve_request(payload)
                self.assertEqual(set(result), {
                    "version", "mode", "algorithm", "frame_count", "references",
                    "faults", "hits", "steps", "explanation", "verification"})
                self.assertEqual(result["version"], "1.0.0")
                self.assertEqual(result["mode"], "verified-tool")
                for key, value in payload.items():
                    self.assertEqual(result[key], value)
                self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)
                self.assertEqual(result["faults"] + result["hits"], 6)
                self.assertIn("确定性", result["explanation"])
                self.assertIn("不代表模型自身的解题能力", result["explanation"])
                verification = result["verification"]
                self.assertIs(verification["passed"], True)
                self.assertEqual(verification["steps_checked"], 6)
                self.assertEqual(verification["solver"],
                                 "minimind_lab.paging.solve_paging")
                self.assertEqual(verification["reference"],
                                 "minimind_lab.paging.naive_reference")
                self.assertIn("共享输入校验和数据类", verification["details"])
                for step in result["steps"]:
                    self.assertEqual(set(step), {"index", "page", "hit", "evicted",
                                               "resident_pages", "policy_order"})
                    self.assertIs(type(step["hit"]), bool)
                    self.assertIs(type(step["resident_pages"]), list)
                    self.assertIs(type(step["policy_order"]), list)

    def test_both_existing_solvers_receive_the_explicit_request(self):
        for algorithm in ("FIFO", "LRU"):
            with self.subTest(algorithm=algorithm), patch.object(
                    paging, "solve_paging", wraps=paging.solve_paging) as solver, \
                    patch.object(paging, "naive_reference",
                                 wraps=paging.naive_reference) as reference:
                payload = request(algorithm)
                solve_request(payload)
                args = (tuple(payload["references"]), 2, algorithm)
                solver.assert_called_once_with(*args)
                reference.assert_called_once_with(*args)

    def test_fifo_hit_preserves_order_and_lru_hit_updates_order(self):
        fifo, lru = (solve_request(request(policy)) for policy in ("FIFO", "LRU"))
        self.assertEqual((fifo["faults"], fifo["hits"]), (5, 1))
        self.assertEqual((lru["faults"], lru["hits"]), (4, 2))
        self.assertEqual(fifo["steps"][2], {
            "index": 3, "page": 1, "hit": True, "evicted": None,
            "resident_pages": [1, 2], "policy_order": [1, 2]})
        self.assertEqual(lru["steps"][2], {
            "index": 3, "page": 1, "hit": True, "evicted": None,
            "resident_pages": [1, 2], "policy_order": [2, 1]})
        self.assertEqual((fifo["steps"][3]["evicted"],
                          lru["steps"][3]["evicted"]), (1, 2))

    def test_belady_classic_case(self):
        references = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
        for algorithm, expected in (("FIFO", [9, 10]), ("LRU", [10, 8])):
            with self.subTest(algorithm=algorithm):
                actual = [solve_request(request(algorithm, capacity, references))["faults"]
                          for capacity in (3, 4)]
                self.assertEqual(actual, expected)

    def test_all_small_traces_match_every_reference_field(self):
        for length in range(1, 5):
            for references in product(range(3), repeat=length):
                for algorithm in ("FIFO", "LRU"):
                    for capacity in range(1, 4):
                        with self.subTest(refs=references, algorithm=algorithm,
                                          capacity=capacity):
                            result = solve_request(request(algorithm, capacity,
                                                           list(references)))
                            expected = paging.naive_reference(references, capacity, algorithm)
                            self.assertEqual(result["faults"], expected.faults)
                            self.assertEqual(result["hits"], expected.hits)
                            self.assertEqual(result["steps"], [
                                {"index": step.index, "page": step.page, "hit": step.hit,
                                 "evicted": step.evicted,
                                 "resident_pages": list(step.resident_pages),
                                 "policy_order": list(step.policy_order)}
                                for step in expected.trace])

    def test_invariant_under_bijective_page_label_renaming(self):
        rng = random.Random(1729)
        mappings = [dict(zip(range(4), labels))
                    for labels in permutations((1_000_000, 0, 81, 7))]
        mappings.extend(dict(zip(range(4), rng.sample(range(1_000_001), 4)))
                        for _ in range(24))
        references = [0, 1, 0, 2, 3, 1, 0, 3, 2, 2, 0]
        for algorithm in ("FIFO", "LRU"):
            for capacity in range(1, 6):
                original = solve_request(request(algorithm, capacity, references))
                for mapping in mappings:
                    with self.subTest(algorithm=algorithm, capacity=capacity, mapping=mapping):
                        renamed = solve_request(request(algorithm, capacity,
                                                        [mapping[p] for p in references]))
                        self.assertEqual((original["faults"], original["hits"]),
                                         (renamed["faults"], renamed["hits"]))
                        expected_steps = []
                        for step in original["steps"]:
                            expected_steps.append({
                                **step, "page": mapping[step["page"]],
                                "evicted": (None if step["evicted"] is None
                                            else mapping[step["evicted"]]),
                                "resident_pages": sorted(mapping[p]
                                                         for p in step["resident_pages"]),
                                "policy_order": [mapping[p] for p in step["policy_order"]],
                            })
                        self.assertEqual(renamed["steps"], expected_steps)

    def test_inclusive_boundary_sizes_and_pages(self):
        for algorithm in ("FIFO", "LRU"):
            for capacity in (1, 32):
                for references in ([0], [1_000_000], [0] * 256,
                                   [0, 1_000_000] * 128,
                                   list(range(256)), list(range(32)) * 8):
                    with self.subTest(algorithm=algorithm, capacity=capacity,
                                      length=len(references), distinct=len(set(references))):
                        result = solve_request(request(algorithm, capacity, references))
                        self.assertEqual(len(result["steps"]), len(references))
                        self.assertEqual(result["verification"]["steps_checked"], len(references))
                        self.assertEqual(result["faults"] + result["hits"], len(references))
                        if len(set(references)) == 1:
                            self.assertEqual(result["faults"], 1)
                        elif len(set(references)) <= capacity:
                            self.assertEqual(result["faults"], len(set(references)))
                        else:
                            self.assertEqual(result["faults"], len(references))

    def test_no_file_network_dataset_or_model_access(self):
        import builtins

        original_import = builtins.__import__

        def checked_import(name, *args, **kwargs):
            forbidden = ("torch", "transformers", "requests", "httpx",
                         "minimind_lab.data", "minimind_lab.demo")
            if any(name == item or name.startswith(item + ".") for item in forbidden):
                raise AssertionError("禁止模型、数据集或网络依赖")
            return original_import(name, *args, **kwargs)

        with patch("builtins.open", side_effect=AssertionError("禁止文件读取")), \
                patch.object(Path, "open", side_effect=AssertionError("禁止路径读取")), \
                patch.object(socket, "socket", side_effect=AssertionError("禁止网络访问")), \
                patch.object(socket, "create_connection",
                             side_effect=AssertionError("禁止网络连接")), \
                patch("builtins.__import__", side_effect=checked_import):
            for algorithm in ("FIFO", "LRU"):
                self.assertTrue(solve_request(request(algorithm))["verification"]["passed"])


class AssistedValidationTests(unittest.TestCase):
    def assert_rejected_before_computation(self, payload):
        with patch.object(paging, "solve_paging") as solver, \
                patch.object(paging, "naive_reference") as reference:
            with self.assertRaisesRegex(ValueError, "[\u4e00-\u9fff]") as caught:
                solve_request(payload)
            self.assertNotIsInstance(caught.exception, ToolVerificationError)
            self.assertIs(type(caught.exception), ValueError)
            solver.assert_not_called()
            reference.assert_not_called()

    def test_only_exact_schema_and_structured_dict_accepted(self):
        class DictSubclass(dict):
            pass

        invalid = [None, True, 1, 1.0, [], (), "FIFO，2 个页框，访问 1、2、1",
                   json.dumps(request()), DictSubclass(request()), {}]
        invalid.extend({key: value for key, value in request().items() if key != missing}
                       for missing in request())
        invalid.extend({**request(), key: value} for key, value in (
            ("question", "按 LRU 求解"), ("answer", 4), ("algorithm_extra", "LRU"),
            ("version", "1.0.0"), ("mode", "verified-tool"), ("verification", True),
            ("dataset", "unused.jsonl"), (1, 0)))
        for payload in invalid:
            with self.subTest(payload=payload):
                self.assert_rejected_before_computation(payload)

    def test_algorithm_is_explicit_uppercase_fifo_or_lru(self):
        for algorithm in ("fifo", "lru", " FIFO", "LRU ", "OPT", "",
                          "FIFO|LRU", None, True, 0, 1.0, [], {}):
            with self.subTest(algorithm=algorithm):
                self.assert_rejected_before_computation(request(algorithm=algorithm))

    def test_frame_count_strict_integer_and_resource_limit(self):
        for capacity in (0, -1, 33, 10**100, True, False, 1.0, 32.0,
                         float("nan"), float("inf"), "2", None, [], {}):
            with self.subTest(capacity=capacity):
                self.assert_rejected_before_computation(request(frame_count=capacity))

    def test_references_require_bounded_nonempty_list(self):
        invalid = [[], [0] * 257, [0] * 100_000, None, True, 1, 1.0, "1,2,1",
                   (1, 2), {1, 2}, {"0": 1}, iter([1, 2])]
        for references in invalid:
            with self.subTest(kind=type(references).__name__,
                              length=len(references) if type(references) is list else None):
                self.assert_rejected_before_computation(request(references=references))

    def test_each_page_is_a_bounded_integer_excluding_bool_and_float(self):
        for page in (-1, 1_000_001, 10**100, True, False, 0.0, 1.0,
                     float("nan"), float("inf"), "1", None, [], {}):
            for references in ([page], [0, page], [0] * 255 + [page]):
                with self.subTest(page=page, length=len(references)):
                    self.assert_rejected_before_computation(request(references=references))

    def test_python_subclasses_do_not_bypass_json_types(self):
        class IntSubclass(int):
            pass

        class ListSubclass(list):
            pass

        class StringSubclass(str):
            pass

        for payload in (request(frame_count=IntSubclass(2)),
                        request(references=[IntSubclass(0)]),
                        request(references=ListSubclass([0])),
                        request(algorithm=StringSubclass("FIFO")),
                        {StringSubclass("algorithm"): "FIFO",
                         "frame_count": 2, "references": [0]}):
            with self.subTest(payload=payload):
                self.assert_rejected_before_computation(payload)


class AssistedVerificationTests(unittest.TestCase):
    def test_tool_verification_error_is_a_value_error_subclass(self):
        self.assertTrue(issubclass(ToolVerificationError, ValueError))

    def test_solver_and_reference_exceptions_never_return_results(self):
        for symbol in ("solve_paging", "naive_reference"):
            for error in (RuntimeError("broken"), ValueError("bad"),
                          TypeError("bad type"), AssertionError("bad trace")):
                with self.subTest(symbol=symbol, error=type(error).__name__), \
                        patch.object(paging, symbol, side_effect=error):
                    with self.assertRaisesRegex(ValueError, "核验失败") as caught:
                        solve_request(request())
                    self.assertIs(type(caught.exception), ToolVerificationError)
                    self.assertIs(caught.exception.__cause__, error)

    def test_every_result_and_step_field_is_checked(self):
        original = paging.solve_paging([1, 2, 1, 3, 1, 2], 2, "FIFO")
        corruptions = [
            replace(original, algorithm="LRU"),
            replace(original, frame_count=3),
            replace(original, references=(9,) + original.references[1:]),
            replace(original, faults=original.faults - 1),
            replace(original, trace=original.trace[:-1]),
        ]
        step = original.trace[3]
        for fields in ({"index": 3}, {"page": 9}, {"hit": True}, {"evicted": 7},
                       {"resident_pages": (3, 2)}, {"policy_order": (3, 2)}):
            corruptions.append(replace(original, trace=(original.trace[:3]
                                                       + (replace(step, **fields),)
                                                       + original.trace[4:])))
        for symbol in ("solve_paging", "naive_reference"):
            for corrupted in corruptions:
                with self.subTest(symbol=symbol, corrupted=corrupted), \
                        patch.object(paging, symbol, return_value=corrupted):
                    with self.assertRaisesRegex(ValueError, "核验") as caught:
                        solve_request(request())
                    self.assertIs(type(caught.exception), ToolVerificationError)

    def test_trace_only_disagreement_is_rejected_despite_equal_faults(self):
        original = paging.solve_paging([1, 2, 1, 3, 1, 2], 2, "FIFO")
        for offset in (2, len(original.trace) - 1):
            wrong_step = replace(original.trace[offset], policy_order=(2, 1))
            corrupted = replace(original, trace=original.trace[:offset] + (wrong_step,)
                                + original.trace[offset + 1:])
            self.assertEqual(corrupted.faults, original.faults)
            with self.subTest(offset=offset), patch.object(
                    paging, "naive_reference", return_value=corrupted):
                with self.assertRaisesRegex(ValueError, "全轨迹核验不一致") as caught:
                    solve_request(request())
                self.assertIs(type(caught.exception), ToolVerificationError)

    def test_missing_or_malformed_results_never_pass_even_if_both_agree(self):
        original = paging.solve_paging([1, 2, 1, 3, 1, 2], 2, "FIFO")
        malformed = [None, {}, True, replace(original, faults=5.0),
                     replace(original, frame_count=2.0),
                     replace(original, trace=list(original.trace)),
                     replace(original, references=[1, 2, 1, 3, 1, 2])]
        for fields in ({"index": True}, {"page": 1.0}, {"hit": 0},
                       {"evicted": False}, {"resident_pages": (True,)},
                       {"policy_order": (1.0,)}, {"resident_pages": []},
                       {"policy_order": (1, 1)}):
            malformed.append(replace(original, trace=(replace(original.trace[0], **fields),)
                                     + original.trace[1:]))
        malformed.append(replace(original, trace=(None,) + original.trace[1:]))
        for corrupted in malformed:
            with self.subTest(corrupted=corrupted), \
                    patch.object(paging, "solve_paging", return_value=corrupted), \
                    patch.object(paging, "naive_reference", return_value=corrupted):
                with self.assertRaisesRegex(ValueError, "核验失败") as caught:
                    solve_request(request())
                self.assertIs(type(caught.exception), ToolVerificationError)

    def test_input_output_and_separate_calls_are_mutation_isolated(self):
        for algorithm in ("FIFO", "LRU"):
            with self.subTest(algorithm=algorithm):
                payload = request(algorithm)
                original_payload = deepcopy(payload)
                first = solve_request(payload)
                saved_first = deepcopy(first)
                second = solve_request(payload)
                self.assertEqual(payload, original_payload)
                self.assertIsNot(first["references"], payload["references"])
                self.assertIsNot(first["references"], second["references"])
                payload["references"][0] = 99
                payload["algorithm"] = "changed"
                self.assertEqual(first, saved_first)
                payload = deepcopy(original_payload)
                first["references"].append(42)
                first["steps"][0]["resident_pages"].append(42)
                first["steps"][0]["policy_order"].append(43)
                first["verification"]["passed"] = False
                self.assertEqual(payload, original_payload)
                self.assertEqual(second, saved_first)
                self.assertEqual(solve_request(payload), saved_first)
                self.assertEqual(first["steps"][1], saved_first["steps"][1])
                self.assertEqual(first["steps"][0]["policy_order"], [1, 43])

    def test_returned_lists_cannot_mutate_reused_solver_dataclasses(self):
        original = paging.solve_paging([1, 2, 1, 3, 1, 2], 2, "FIFO")
        with patch.object(paging, "solve_paging", return_value=original), \
                patch.object(paging, "naive_reference", return_value=original):
            response = solve_request(request())
            response["references"].clear()
            response["steps"][0]["resident_pages"].clear()
            response["steps"][0]["policy_order"].clear()
            fresh = solve_request(request())
        self.assertEqual(original.references, (1, 2, 1, 3, 1, 2))
        self.assertEqual(original.trace[0].resident_pages, (1,))
        self.assertEqual(fresh["steps"][0]["policy_order"], [1])


if __name__ == "__main__":
    unittest.main()
