"""Standard-library release regressions against the published snapshot.

Run with python -B -m unittest discover -s tests -p test_release_verification.py -v.
The baseline regenerates every report with the real implementation. Mutation
cases reuse the published reports to avoid repeated bootstrap calculations.
All snapshot changes and generated files remain in memory. Artifact digests
are recalculated for each mutation, so a matching file hash cannot conceal an
inconsistent identity. No verifier identity or scoring function is mocked.
"""

from contextlib import ExitStack, contextmanager, nullcontext
from copy import deepcopy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "experiments" / "local-3060-v1"
NAMES = ("qo-r4", "qo-r8", "qkvo-r8")
SPLITS = ("validation", "test", "challenge")
OTHER_HASH = "0" * 64
PATH_OPEN = Path.open
PATH_IS_FILE = Path.is_file
PATH_EXISTS = Path.exists
PATH_ITERDIR = Path.iterdir
PATH_GLOB = Path.glob
PATH_RGLOB = Path.rglob


class _WritableBuffer(io.BytesIO):
    def __init__(self, save):
        super().__init__()
        self.save = save

    def close(self):
        if not self.closed:
            self.save(self.getvalue())
        super().close()


class _SnapshotCase:
    """A read-only real checkout with a mutable, in-memory release overlay."""

    def __init__(self, verifier, published):
        self.verifier = verifier
        self.files = dict(published)
        self.output_root = ROOT / "__release_verification_memory_only__"
        self.outputs = {}
        self.report_calls = []

    def path(self, relative):
        return SNAPSHOT / relative

    def read_json(self, relative):
        return json.loads(self.files[self.path(relative)].decode("utf-8-sig"))

    def put_json(self, relative, value):
        self.files[self.path(relative)] = (
            json.dumps(value, ensure_ascii=False, allow_nan=True, indent=2) + "\n"
        ).encode("utf-8")

    def change(self, relative, keys, value):
        document = self.read_json(relative)
        target = document
        for key in keys[:-1]:
            target = target[key]
        target[keys[-1]] = value
        self.put_json(relative, document)

    def edit_rows(self, relative, edit):
        rows = [json.loads(line) for line in self.files[self.path(relative)].decode("utf-8-sig").splitlines() if line.strip()]
        edit(rows)
        self.files[self.path(relative)] = (
            "".join(json.dumps(row, ensure_ascii=False, allow_nan=True) + "\n" for row in rows)
        ).encode("utf-8")

    def rehash(self):
        manifest = self.read_json("artifact-manifest.json")
        manifest["files"] = {
            path.relative_to(SNAPSHOT).as_posix(): hashlib.sha256(content).hexdigest()
            for path, content in sorted(self.files.items())
            if path != self.path("artifact-manifest.json")
        }
        self.put_json("artifact-manifest.json", manifest)

    def is_file(self, path):
        if path.is_relative_to(SNAPSHOT):
            return path in self.files
        if path.is_relative_to(self.output_root):
            return path in self.outputs
        return PATH_IS_FILE(path)

    def exists(self, path):
        if path.is_relative_to(SNAPSHOT):
            return path in self.files or any(p.is_relative_to(path) for p in self.files)
        if path.is_relative_to(self.output_root):
            return path == self.output_root or path in self.outputs or any(p.is_relative_to(path) for p in self.outputs)
        return PATH_EXISTS(path)

    def open(self, path, mode="r", buffering=-1, encoding=None, errors=None, newline=None):
        writing = any(flag in mode for flag in "wax+")
        if writing:
            if not path.is_relative_to(self.output_root):
                raise AssertionError(f"Test attempted an on-disk write to {path}")
            if mode not in ("w", "wb"):
                raise AssertionError(f"Unsupported in-memory output mode {mode!r}")
            raw = _WritableBuffer(lambda content: self.outputs.__setitem__(path, content))
        elif path.is_relative_to(SNAPSHOT) or path.is_relative_to(self.output_root):
            contents = self.outputs if path.is_relative_to(self.output_root) else self.files
            if path not in contents:
                raise FileNotFoundError(str(path))
            raw = io.BytesIO(contents[path])
        else:
            return PATH_OPEN(path, mode, buffering, encoding, errors, newline)
        if "b" in mode:
            return raw
        return io.TextIOWrapper(raw, encoding=encoding, errors=errors, newline=newline)

    def iterdir(self, path):
        if not path.is_relative_to(SNAPSHOT):
            return PATH_ITERDIR(path)
        children = set()
        for leaf in self.files:
            if leaf != path and leaf.is_relative_to(path):
                children.add(path / leaf.relative_to(path).parts[0])
        return iter(sorted(children))

    def glob(self, path, pattern, recursive=False, **kwargs):
        original = PATH_RGLOB if recursive else PATH_GLOB
        if not path.is_relative_to(SNAPSHOT):
            return original(path, pattern, **kwargs)
        # The verifier uses '*' for the inventory and '*.jsonl' for split files.
        found = {p for p in original(path, pattern, **kwargs) if self.exists(p)}
        for leaf in self.files:
            if leaf == path or not leaf.is_relative_to(path):
                continue
            relative = leaf.relative_to(path)
            if (recursive or len(relative.parts) == 1) and relative.match(pattern):
                found.add(leaf)
        return iter(sorted(found))

    @contextmanager
    def installed(self, *, real_reports=False):
        real_write_report = self.verifier.write_report

        def report(rows, output_dir, *, csv_export=False):
            split = Path(output_dir).name
            self.report_calls.append(split)
            if real_reports:
                return real_write_report(rows, output_dir, csv_export=csv_export)
            # Only report generation is cached. Metadata, rows, scoring, source
            # fingerprints, and all other verifier checks execute unchanged.
            published = SNAPSHOT / f"{split}-report"
            for filename in ("index.html", "summary.json", "summary.md", "predictions.csv"):
                (Path(output_dir) / filename).write_bytes(self.files[published / filename])
            return deepcopy(json.loads(self.files[published / "summary.json"].decode("utf-8-sig")))

        def mkdir(path, *args, **kwargs):
            if path.is_relative_to(self.output_root):
                return None
            raise AssertionError(f"Test attempted an on-disk mkdir at {path}")

        with ExitStack() as stack:
            stack.enter_context(patch.object(Path, "open", new=lambda path, *a, **k: self.open(path, *a, **k)))
            stack.enter_context(patch.object(Path, "is_file", new=lambda path: self.is_file(path)))
            stack.enter_context(patch.object(Path, "exists", new=lambda path: self.exists(path)))
            stack.enter_context(patch.object(Path, "iterdir", new=lambda path: self.iterdir(path)))
            stack.enter_context(patch.object(Path, "glob", new=lambda path, pattern, **k: self.glob(path, pattern, **k)))
            stack.enter_context(patch.object(Path, "rglob", new=lambda path, pattern, **k: self.glob(path, pattern, recursive=True, **k)))
            stack.enter_context(patch.object(Path, "mkdir", new=mkdir))
            stack.enter_context(patch.object(self.verifier.tempfile, "TemporaryDirectory", side_effect=lambda *a, **k: nullcontext(str(self.output_root))))
            stack.enter_context(patch.object(self.verifier, "write_report", side_effect=report))
            yield


class ReleaseVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("release_verifier_under_test", ROOT / "scripts" / "verify_release.py")
        cls.verifier = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.verifier)
        cls.published = {path: path.read_bytes() for path in SNAPSHOT.rglob("*") if path.is_file()}

    def case(self):
        return _SnapshotCase(self.verifier, self.published)

    def assert_rejected(self, case, message):
        case.rehash()
        # Check the fixture independently before invoking the production API.
        for relative, digest in case.read_json("artifact-manifest.json")["files"].items():
            self.assertEqual(hashlib.sha256(case.files[case.path(relative)]).hexdigest(), digest)
        with case.installed():
            with self.assertRaisesRegex(ValueError, message) as raised:
                self.verifier.verify(SNAPSHOT)
        self.assertNotRegex(str(raised.exception), r"Published artifact digest mismatch|Statistical regeneration mismatch|Report regeneration mismatch|Broken local Markdown link")

    def reject_change(self, relative, keys, value, message):
        case = self.case()
        case.change(relative, keys, value)
        self.assert_rejected(case, message)

    def test_01_published_baseline_runs_all_real_checks_and_reports(self):
        case = self.case()
        # No rehash here. Validate the original published manifest verbatim.
        with case.installed(real_reports=True):
            result = self.verifier.verify(SNAPSHOT)
        self.assertIs(result["ok"], True)
        self.assertIs(result["requires_gpu"], False)
        self.assertEqual(result["selected"], "qkvo-r8")
        self.assertEqual(result["published_artifacts"], 53)
        self.assertEqual(result["regenerated_reports"], 3)
        self.assertEqual(case.report_calls, list(SPLITS))
        self.assertEqual(len(case.outputs), 12)
        self.assertEqual(result["dataset_rows"], {"train": 168, "validation": 48, "test": 72})
        self.assertEqual(len(result["prediction_counts"]), 15)
        self.assertEqual(sum(item["rows"] for item in result["prediction_counts"].values()), 1128)
        for name, elapsed in {"qo-r4": 40.44931330002146, "qo-r8": 38.64253039995674, "qkvo-r8": 46.07282529998396}.items():
            self.assertAlmostEqual(result["training_loop_seconds"][name], elapsed, places=5)
        for path, contents in self.published.items():
            self.assertEqual(path.read_bytes(), contents, str(path))

    def test_02_training_manifest_and_common_base_identity(self):
        self.reject_change("training/qo-r4/manifest.json", ["base_sha256"], OTHER_HASH, "Training base identity")
        case = self.case()
        for filename in ("manifest", "adapter"):
            case.change(f"training/qo-r4/{filename}.json", ["base_sha256"], OTHER_HASH)
        self.assert_rejected(case, "Candidates use different base")

    def test_03_training_adapter_base_identity(self):
        for name in NAMES:
            with self.subTest(candidate=name):
                self.reject_change(f"training/{name}/adapter.json", ["base_sha256"], OTHER_HASH, "Training base identity")

    def test_04_evaluation_base_identity_in_every_metadata_file(self):
        for split in SPLITS:
            names = ("base", "qkvo-r8") if split == "challenge" else ("base", *NAMES)
            for name in names:
                with self.subTest(split=split, name=name):
                    self.reject_change(f"{split}/{name}-metadata.json", ["base_sha256"], OTHER_HASH, "Evaluation metadata.*base_sha256")

    def test_05_evaluation_adapter_identity_including_bare_base(self):
        for split in SPLITS:
            names = ("base", "qkvo-r8") if split == "challenge" else ("base", *NAMES)
            for name in names:
                with self.subTest(split=split, name=name):
                    value = OTHER_HASH if name == "base" else None
                    self.reject_change(f"{split}/{name}-metadata.json", ["adapter_sha256"], value, "Evaluation metadata.*adapter_sha256")

    def test_06_evaluation_name_split_kind_and_data_identity(self):
        for split in SPLITS:
            for field, value in (("name", "wrong-model"), ("split", "train"), ("dataset_kind", "wrong-dataset"), ("data_sha256", OTHER_HASH)):
                with self.subTest(split=split, field=field):
                    self.reject_change(f"{split}/base-metadata.json", [field], value, f"Evaluation metadata.*{field}")

    def test_07_decoding_seed_precision_and_metadata_summaries(self):
        changes = [(["seed"], 43, "Evaluation metadata.*seed"),
                   (["dtype"], "float32", "Evaluation metadata.*dtype"),
                   (["device"], "cpu", "Evaluation metadata.*device"),
                   (["decoding", "do_sample"], True, "Decoding mismatch"),
                   (["decoding", "use_cache"], False, "Decoding mismatch"),
                   (["decoding", "max_new_tokens"], 7, "Decoding mismatch"),
                   (["summaries", "likelihood", "accuracy"], 0.99, "Metadata summary mismatch"),
                   (["summaries", "likelihood", "count"], 999, "Metadata summary mismatch"),
                   (["summaries"], {}, "Metadata summary modes mismatch")]
        for split in SPLITS:
            for keys, value, message in changes:
                with self.subTest(split=split, field=keys):
                    self.reject_change(f"{split}/base-metadata.json", keys, value, message)

    def test_08_evaluation_source_identity_and_required_fingerprints(self):
        sources = ("minimind_lab/evaluate.py", "minimind_lab/runtime.py", "minimind_lab/data.py", "minimind_lab/lora.py", "minimind_lab/metrics.py", "minimind_lab/report.py", "vendor/minimind/model/__init__.py", "vendor/minimind/model/model_minimind.py", "vendor/minimind/model/tokenizer.json", "vendor/minimind/model/tokenizer_config.json")
        for source in sources:
            with self.subTest(source=source):
                self.reject_change("test/qkvo-r8-metadata.json", ["environment", "source_hashes", source], OTHER_HASH, "Evaluation source mismatch")
        for split in SPLITS:
            with self.subTest(split=split, missing_sources=True):
                self.reject_change(f"{split}/base-metadata.json", ["environment", "source_hashes"], {}, "Evaluation source mismatch")

    def test_09_solver_data_source_role_and_summary_identity(self):
        for keys, value, message in [(["data_sha256"], OTHER_HASH, "Solver data identity"),
                                     (["implementation_sha256"], OTHER_HASH, "Solver source"),
                                     (["language_model"], True, "Solver role"),
                                     (["uses_reference_labels_for_prediction"], True, "Solver role"),
                                     (["summary", "accuracy"], 0.5, "Solver summary mismatch")]:
            with self.subTest(field=keys):
                self.reject_change("challenge/reference-solver-metadata.json", keys, value, message)

    def test_10_checkpoint_epoch_nll_and_invocation_boundaries(self):
        changes = [("adapter", ["epoch"], 2, "Best epoch mismatch"),
                   ("adapter", ["validation_nll"], 0.1, "Best NLL mismatch"),
                   ("status", ["best_validation_nll"], 0.1, "Best NLL mismatch"),
                   ("status", ["requested_epochs"], 4, "Epoch count mismatch"),
                   ("history", [1, "epoch"], 1, "History epoch order mismatch"),
                   ("history", [1, "validation_nll"], float("inf"), "Non-finite validation history"),
                   ("history", [2, "elapsed_seconds_this_invocation"], -1, "Invalid invocation timing")]
        for filename, keys, value, message in changes:
            with self.subTest(file=filename, field=keys):
                self.reject_change(f"training/qo-r4/{filename}.json", keys, value, message)
        self.reject_change("selection.json", ["candidates", "qo-r4", "epoch"], 2, "Best epoch mismatch")
        self.reject_change("selection.json", ["candidates", "qo-r4", "validation_nll"], float("nan"), "Non-finite selection NLL")
        self.reject_change("selection.json", ["selected"], "qo-r8", "Selection differs from its criterion")
        case = self.case()
        history = case.read_json("training/qo-r4/history.json")
        history[1]["validation_nll"] = history[2]["validation_nll"]
        case.put_json("training/qo-r4/history.json", history)
        self.assert_rejected(case, "Best epoch mismatch")
        for ends in ([], [1, 1, 3], [1, 2], [0, 3]):
            with self.subTest(boundaries=ends):
                self.reject_change("execution.json", ["training_invocation_end_epochs", "qo-r4"], ends, "Invalid invocation boundaries")

    def test_11_prediction_rows_reference_scoring_parser_and_coverage(self):
        for relative in ("test/base-likelihood.jsonl", "challenge/reference-solver.jsonl"):
            for field, value in (("family_id", "wrong-family"), ("topic", "wrong-topic"), ("answer", "B"), ("question", "wrong question"), ("choices", dict.fromkeys("ABCD", "wrong choice"))):
                with self.subTest(file=relative, field=field):
                    case = self.case()
                    case.edit_rows(relative, lambda rows, f=field, v=value: rows[0].__setitem__(f, v))
                    self.assert_rejected(case, "Prediction reference mismatch")
        edits = [("test/base-likelihood.jsonl", lambda rows: rows[0].__setitem__("prediction", "A"), "Option argmax mismatch"),
                 ("test/base-likelihood.jsonl", lambda rows: rows[0]["option_scores"].__setitem__("A", float("inf")), "non-finite JSON constant"),
                 ("test/base-likelihood.jsonl", lambda rows: rows[0]["option_scores"].pop("A"), "option_scores must map A, B, C, and D to finite numbers"),
                 ("test/base-generation.jsonl", lambda rows: rows[0].__setitem__("output", "A"), "Generation parser mismatch"),
                 ("test/base-generation.jsonl", lambda rows: rows[0].__setitem__("token_count", 7), "Invalid generation budget"),
                 ("test/base-generation.jsonl", lambda rows: rows[0].__setitem__("token_count", True), "token_count must be a nonnegative integer"),
                 ("test/base-likelihood.jsonl", lambda rows: rows[0].__setitem__("id", "unknown-id"), "Unknown prediction ID"),
                 ("test/base-likelihood.jsonl", lambda rows: rows.pop(), "Prediction ID coverage mismatch"),
                 ("test/base-likelihood.jsonl", lambda rows: rows.append(deepcopy(rows[0])), "Prediction ID coverage mismatch"),
                 ("test/base-likelihood.jsonl", lambda rows: [row.__setitem__("mode", "unknown-mode") for row in rows], "Unexpected evaluation modes")]
        for relative, edit, message in edits:
            with self.subTest(file=relative, check=message):
                case = self.case()
                case.edit_rows(relative, edit)
                self.assert_rejected(case, message)
        case = self.case()
        a, b = (case.path(f"test/{name}-likelihood.jsonl") for name in ("qo-r4", "qo-r8"))
        case.files[a], case.files[b] = case.files[b], case.files[a]
        self.assert_rejected(case, "Prediction filename/mode mismatch")

    def test_12_required_candidates_files_modes_and_training_identity_maps(self):
        case = self.case()
        decision = case.read_json("selection.json")
        del decision["candidates"]["qo-r4"]
        case.put_json("selection.json", decision)
        self.assert_rejected(case, "Candidate set differs")
        for relative in ("test/qo-r4-generation.jsonl", "challenge/reference-solver.jsonl"):
            with self.subTest(missing_file=relative):
                case = self.case()
                del case.files[case.path(relative)]
                self.assert_rejected(case, "Unexpected or missing evaluation files")
        case = self.case()
        case.files[case.path("test/extra.jsonl")] = case.files[case.path("test/base-likelihood.jsonl")]
        self.assert_rejected(case, "Unexpected or missing evaluation files")
        # Required identity maps must not become vacuously valid when cleared.
        for field in ("data_hashes", "training_source_hashes", "compatibility_hashes"):
            with self.subTest(empty_training_identity_map=field):
                case = self.case()
                if field == "data_hashes":
                    for filename in ("manifest", "adapter"):
                        case.change(f"training/qo-r4/{filename}.json", [field], {})
                else:
                    filename = "adapter" if field == "compatibility_hashes" else "manifest"
                    case.change(f"training/qo-r4/{filename}.json", [field], {})
                self.assert_rejected(case, "(?i)(training|adapter|source|data|compatibility).*(identity|coverage|source|hash|fingerprint|mismatch|missing)")


if __name__ == "__main__":
    unittest.main()
