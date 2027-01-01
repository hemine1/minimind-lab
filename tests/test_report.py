"""Offline report and command-line integration tests using temporary files."""

import csv
import html
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser

from minimind_lab.report import build_report, load_experiments, write_report


def row(identifier="one", mode="base_likelihood", **extra):
    return {"id": identifier, "family_id": "family-one", "topic": "os", "answer": "A",
            "prediction": "A", "mode": mode, "latency_ms": 1.5, **extra}


class TagRecorder(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.attributes = []

    def handle_starttag(self, tag, attributes):
        self.tags.append(tag)
        self.attributes.extend(attributes)


class ReportTests(unittest.TestCase):
    def test_standalone_html_escapes_every_raw_field_and_retains_review(self):
        malicious = """<script>alert("x")</script><img src=x onerror=alert(1)>& 'quoted'"""
        rows = [row(identifier=malicious, mode="base_likelihood" + malicious, topic=malicious,
                    family_id=malicious, prediction=malicious, output=malicious,
                    question=malicious, choices={"A": malicious},
                    option_scores={"A": -1, "B": -2, "C": -3, "D": -4})]
        with tempfile.TemporaryDirectory() as directory:
            result = write_report(rows, directory)
            output = Path(directory)
            document = (output / "index.html").read_text(encoding="utf-8")
            self.assertNotIn(malicious, document)
            self.assertIn(html.escape(malicious, quote=True), document)
            tags = TagRecorder()
            tags.feed(document)
            self.assertNotIn("script", tags.tags)
            self.assertNotIn("img", tags.tags)
            self.assertFalse(any(key.startswith("on") for key, _ in tags.attributes))
            self.assertIn("default-src 'none'", document)
            self.assertEqual(json.loads((output / "summary.json").read_text(encoding="utf-8")), result)
            review = result["predictions"][0]
            for key, value in rows[0].items():
                self.assertEqual(review[key], value)
            self.assertFalse(review["correct"])
            self.assertTrue(review["invalid"])
            markdown = (output / "summary.md").read_text(encoding="utf-8")
            for text in (document, markdown):
                for required in ("small synthetic", "No statistical significance claims", "family",
                                 "Likelihood ranking", "Greedy generation", "Prediction review", "training contamination"):
                    self.assertIn(required.lower(), text.lower())
            self.assertFalse((output / "predictions.csv").exists())

    def test_multi_mode_measurements_delta_and_procedure_labels(self):
        rows = [row("a", mode="base_likelihood", family_id="a", prediction="B"),
                row("b", mode="base_likelihood", family_id="b"),
                row("a", mode="adapter_greedy", family_id="a"),
                row("b", mode="adapter_greedy", family_id="b")]
        with tempfile.TemporaryDirectory() as directory:
            result = write_report(rows, directory)
            self.assertEqual(set(result["summaries"]), {"base_likelihood", "adapter_greedy"})
            self.assertIn("Likelihood ranking", result["procedures"]["base_likelihood"])
            self.assertIn("generation", result["procedures"]["adapter_greedy"])
            comparison = result["comparisons"][0]
            # Modes sort alphabetically, and the displayed direction is explicit.
            self.assertEqual(comparison["mode_a"], "adapter_greedy")
            self.assertEqual(comparison["mode_b"], "base_likelihood")
            self.assertEqual(comparison["accuracy_delta"], -0.5)
            self.assertEqual(comparison["paired_count"], 2)
            document = (Path(directory) / "index.html").read_text(encoding="utf-8")
            for text in ("Delta B minus A", "-50.00 pp", "95% paired family CI", "Families", "Invalid rate", "50.00%"):
                self.assertIn(text, document)

    def test_all_pairs_and_deterministic_mode_order(self):
        rows = [row(mode=mode) for mode in ("c", "a", "b")]
        result = build_report(rows)
        self.assertEqual(result, build_report(reversed(rows)))
        self.assertEqual(len(result["comparisons"]), 3)
        self.assertEqual(list(result["summaries"]), ["a", "b", "c"])

    def test_any_pair_mismatch_fails_before_creating_output(self):
        for change in ({"id": "different"}, {"family_id": "different"},
                       {"topic": "different"}, {"answer": "B"}):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as directory:
                destination = Path(directory) / "report"
                invalid = row(mode="adapter_greedy")
                invalid.update(change)
                with self.assertRaisesRegex(ValueError, "identical ids|mismatch"):
                    write_report([row(), invalid], destination)
                self.assertFalse(destination.exists())

    def test_duplicate_id_in_one_mode_fails_across_files(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = [Path(directory) / name for name in ("one.jsonl", "two.jsonl")]
            for path in paths:
                path.write_text(json.dumps(row()) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate id"):
                build_report(load_experiments(paths))

    def test_strict_jsonl_errors_include_path_and_line(self):
        cases = [
            ('{"mode": NaN}', "non-finite"),
            ('{"mode": Infinity}', "non-finite"),
            ('{"mode": 1, "mode": 2}', "duplicate JSON key"),
            ('[]', "JSON object"),
            ('{broken}', "Expecting"),
            (json.dumps(row(latency_ms=1e300)).replace('1e+300', '1e9999'), "finite"),
            (json.dumps(row()).replace('1.5', '-1'), "nonnegative"),
            ('{}', "missing required"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.jsonl"
            for content, message in cases:
                with self.subTest(content=content):
                    path.write_text("\n" + content + "\n", encoding="utf-8")
                    with self.assertRaises(ValueError) as caught:
                        load_experiments([path])
                    self.assertIn("bad.jsonl line 2", str(caught.exception))
                    self.assertIn(message, str(caught.exception))

    def test_empty_input_and_files_fail(self):
        with self.assertRaises(ValueError):
            build_report([])
        with self.assertRaises(ValueError):
            load_experiments([])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.jsonl"
            path.write_text("\n \n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "no experiment rows"):
                load_experiments([path])

    def test_bom_unicode_optional_fields_and_csv_formula_protection(self):
        rows = [row(identifier="=1+1", topic="操作系统", output="\t=HYPERLINK(\"evil\")",
                    token_count=2, metadata={"note": "完整保留"})]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "unicode.jsonl"
            path.write_text(json.dumps(rows[0], ensure_ascii=False) + "\n\n", encoding="utf-8-sig")
            result = write_report(load_experiments([path]), Path(directory) / "out", csv_export=True)
            with (Path(directory) / "out" / "predictions.csv").open(encoding="utf-8-sig", newline="") as source:
                exported = list(csv.DictReader(source))
            self.assertEqual(exported[0]["id"], "'=1+1")
            self.assertTrue(exported[0]["output"].startswith("'\t="))
            self.assertEqual(exported[0]["topic"], "操作系统")
            self.assertEqual(json.loads(exported[0]["metadata"]), rows[0]["metadata"])
            self.assertEqual(result["predictions"][0]["id"], "=1+1")

    def test_cli_multiple_inputs_and_failure_is_loud(self):
        root = Path(__file__).resolve().parents[1]
        environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / "first.jsonl"
            second = Path(directory) / "second.jsonl"
            first.write_text(json.dumps(row()) + "\n", encoding="utf-8")
            second.write_text(json.dumps(row(mode="adapter_greedy")) + "\n", encoding="utf-8")
            output = Path(directory) / "report"
            command = [sys.executable, "-B", "-m", "minimind_lab.report", "--input", str(first),
                       "--input", str(second), "--output", str(output), "--csv"]
            completed = subprocess.run(command, cwd=root, capture_output=True, text=True, env=environment, timeout=30)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual({path.name for path in output.iterdir()},
                             {"index.html", "summary.json", "summary.md", "predictions.csv"})
            second.write_text(json.dumps(row(identifier="missing", mode="adapter_greedy")) + "\n", encoding="utf-8")
            failed_output = Path(directory) / "failed-report"
            command[command.index("--output") + 1] = str(failed_output)
            failed = subprocess.run(command, cwd=root, capture_output=True, text=True, env=environment, timeout=30)
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("identical ids", failed.stderr)
            self.assertFalse(failed_output.exists())


if __name__ == "__main__":
    unittest.main()
