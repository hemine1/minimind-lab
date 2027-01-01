"""Original synthetic MCQs, deterministic family splits, and offline integrity audit.

Only the standard library is required. Audit returns diagnostics instead of raising
for invalid datasets. load_rows and build_dataset raise ValueError on invalid input.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Mapping
import hashlib
import json
from pathlib import Path
import re
import unicodedata

SEED = 42
DATASET_VERSION = "1.0.0"
SCHEMA_VERSION = 1
LABELS = "ABCD"
SPLITS = ("train", "validation", "test")
TOPICS = (
    "scheduling", "processes_threads", "synchronization_deadlock",
    "virtual_memory", "page_replacement", "files_io", "cpu_cache", "storage",
)
FAMILY_SPLIT_COUNTS = {"train": 7, "validation": 2, "test": 3}
TEMPLATES = ("{question}", "请分析以下实验情境。\n{question}",
             "阅读下面的系统运行记录，再选择符合条件的一项。\n{question}")
REQUIRED_FIELDS = {"id", "family_id", "topic", "question", "choices",
                   "answer", "rationale", "source_ids", "split"}
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
PAYLOAD_FILES = ("families.json", "sources.json", "DATA_CARD.md",
                 "train.jsonl", "validation.jsonl", "test.jsonl")


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def _json(text):
    return json.loads(text, object_pairs_hook=_object,
                      parse_constant=lambda value: _reject(f"invalid JSON constant {value}"))


def _reject(message):
    raise ValueError(message)


def _read_json(path):
    try:
        return _json(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _normal(value):
    value = unicodedata.normalize("NFKC", value).casefold()
    return "".join(char for char in value
                   if unicodedata.category(char)[0] not in "PZC")


def _stem(question):
    for template in TEMPLATES[1:]:
        prefix = template.split("{question}")[0]
        if question.startswith(prefix):
            return question[len(prefix):]
    return question


def _choice_errors(row):
    errors = []
    if not _text(row.get("question")):
        errors.append("question must be a nonempty string")
    choices = row.get("choices")
    if not isinstance(choices, Mapping) or set(choices) != set(LABELS):
        errors.append("choices must contain exactly A/B/C/D")
    elif not all(_text(choices[label]) for label in LABELS):
        errors.append("each choice must be a nonempty string")
    elif len({_normal(value) for value in choices.values()}) != 4:
        errors.append("choices must be distinct after normalization")
    return errors


def _row_errors(row):
    if not isinstance(row, dict):
        return ["row must be a JSON object"]
    errors = []
    missing = REQUIRED_FIELDS - row.keys()
    if missing:
        errors.append(f"missing required fields {sorted(missing)}")
    for key in ("id", "family_id", "topic", "rationale"):
        if not _text(row.get(key)):
            errors.append(f"{key} must be a nonempty string")
    errors.extend(_choice_errors(row))
    if not isinstance(row.get("answer"), str) or row["answer"] not in tuple(LABELS):
        errors.append("answer must be one of A/B/C/D")
    if not isinstance(row.get("split"), str) or row["split"] not in SPLITS:
        errors.append("split must be train/validation/test")
    source_ids = row.get("source_ids")
    if (not isinstance(source_ids, list) or not source_ids
            or not all(_text(value) for value in source_ids)):
        errors.append("source_ids must be a nonempty list of source ID strings")
    elif len(set(source_ids)) != len(source_ids):
        errors.append("source_ids must be unique")
    return errors


def _scan_rows(path):
    rows, errors = [], []
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        return [], [f"{path}: {exc}"]
    if not lines:
        errors.append(f"{path}: empty JSONL file")
    for line_number, line in enumerate(lines, 1):
        location = f"{path}:{line_number}"
        try:
            row = _json(line)
        except ValueError as exc:
            errors.append(f"{location}: invalid JSON ({exc})")
            continue
        problems = _row_errors(row)
        errors.extend(f"{location}: {problem}" for problem in problems)
        if not problems:
            rows.append(row)
    return rows, errors


def load_rows(path):
    """Load UTF-8 JSONL, validating required fields and types with line numbers."""
    rows, errors = _scan_rows(path)
    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)):
        errors.append(f"{path}: duplicate row id")
    if errors:
        raise ValueError("\n".join(errors))
    return rows


def render_prompt(row):
    """Render question and choices only. Never includes label or review metadata.

    Callers append the answer and EOS for training and mask prompt/padding tokens.
    An inference row only needs question and choices.
    """
    if not isinstance(row, Mapping):
        raise ValueError("prompt row must be an object")
    errors = _choice_errors(row)
    if errors:
        raise ValueError("\n".join(errors))
    choices = "\n".join(f"{label}. {row['choices'][label]}" for label in LABELS)
    return ("请回答下面的计算机系统单项选择题，仅输出一个大写字母（A、B、C 或 D）。\n\n"
            f"{row['question']}\n{choices}\n答案：")


def _rank(namespace, value):
    return hashlib.sha256(f"{SEED}:{namespace}:{value}".encode("utf-8")).digest()


def _catalog_errors(catalog, sources):
    errors = []
    if not isinstance(catalog, dict) or not isinstance(sources, dict):
        return ["families.json and sources.json must be objects"]
    if catalog.get("schema_version") != SCHEMA_VERSION or catalog.get("dataset_version") != DATASET_VERSION:
        errors.append("unsupported family catalog version")
    if type(catalog.get("seed")) is not int or catalog["seed"] != SEED:
        errors.append("family catalog seed must be 42")
    if catalog.get("templates") != list(TEMPLATES):
        errors.append("family catalog templates differ from versioned generator")
    provenance = catalog.get("provenance", {})
    if (not isinstance(provenance, dict) or provenance.get("ai_authored") is not True
            or provenance.get("human_independently_reviewed") is not False):
        errors.append("catalog must disclose AI authorship and no independent human review")
    entries = sources.get("sources")
    if not isinstance(entries, list) or not entries:
        return errors + ["sources.json must contain a nonempty sources list"]
    source_map = {}
    for index, entry in enumerate(entries):
        if (not isinstance(entry, dict)
                or not all(_text(entry.get(key)) for key in
                           ("id", "title", "url", "publisher", "verification_scope"))
                or not isinstance(entry.get("topics"), list) or not entry["topics"]
                or not all(isinstance(topic, str) and topic in TOPICS for topic in entry["topics"])):
            errors.append(f"malformed source entry {index}")
            continue
        if not entry["url"].startswith("https://"):
            errors.append(f"source {entry['id']} needs an HTTPS reference")
        if entry["id"] in source_map:
            errors.append(f"duplicate source id {entry['id']}")
        source_map[entry["id"]] = entry
    families = catalog.get("families")
    if not isinstance(families, list):
        return errors + ["families must be a list"]
    seen, concepts, stems = set(), set(), {}
    topic_counts = Counter()
    for index, family in enumerate(families):
        if not isinstance(family, dict):
            errors.append(f"family {index} must be an object")
            continue
        family_id, topic = family.get("family_id"), family.get("topic")
        location = f"family {family_id!r}"
        if not _text(family_id) or not isinstance(topic, str) or topic not in TOPICS:
            errors.append(f"{location}: invalid family_id/topic")
            continue
        if not re.fullmatch(re.escape(topic) + r"\.[0-9]{3}", family_id):
            errors.append(f"{location}: family_id/topic namespace mismatch")
        if family_id in seen:
            errors.append(f"{location}: duplicate family_id")
        seen.add(family_id)
        topic_counts[topic] += 1
        concept = family.get("concept_id")
        if not _text(concept):
            errors.append(f"{location}: missing concept_id")
        elif (topic, concept) in concepts:
            errors.append(f"{location}: duplicate concept_id within topic")
        else:
            concepts.add((topic, concept))
        for key in ("question", "correct", "rationale"):
            if not _text(family.get(key)):
                errors.append(f"{location}: {key} must be nonempty text")
        distractors = family.get("distractors")
        if (not isinstance(distractors, list) or len(distractors) != 3
                or not all(_text(value) for value in distractors)):
            errors.append(f"{location}: exactly three text distractors required")
        elif _text(family.get("correct")) and len({_normal(value) for value in [family["correct"], *distractors]}) != 4:
            errors.append(f"{location}: duplicate choices")
        refs = family.get("source_ids")
        if not isinstance(refs, list) or not refs or not all(_text(ref) for ref in refs):
            errors.append(f"{location}: nonempty source_ids required")
        else:
            if len(refs) != len(set(refs)):
                errors.append(f"{location}: duplicate source reference")
            for ref in refs:
                if ref not in source_map:
                    errors.append(f"{location}: unknown source {ref}")
                elif topic not in source_map[ref]["topics"]:
                    errors.append(f"{location}: source {ref} does not cover topic {topic}")
        if _text(family.get("question")):
            stem = _normal(_stem(family["question"]))
            if stem in stems:
                errors.append(f"{location}: duplicate scenario stem with {stems[stem]}")
            stems[stem] = family_id
    if dict(topic_counts) != {topic: 12 for topic in TOPICS}:
        errors.append(f"catalog requires 12 independent families per topic, got {dict(topic_counts)}")
    return errors


def _generate(catalog):
    rows = {split: [] for split in SPLITS}
    for topic_index, topic in enumerate(TOPICS):
        families = sorted((family for family in catalog["families"] if family["topic"] == topic),
                          key=lambda family: _rank("split", family["family_id"]))
        offset = 0
        for split, count in FAMILY_SPLIT_COUNTS.items():
            for family_index, family in enumerate(families[offset:offset + count]):
                for variant, template in enumerate(TEMPLATES):
                    answer_index = (topic_index + 3 * family_index + variant) % 4
                    row_id = f"{family['family_id']}.v{variant + 1}"
                    wrong = iter(sorted(family["distractors"], key=lambda value: _rank(row_id, value)))
                    choices = {label: family["correct"] if index == answer_index else next(wrong)
                               for index, label in enumerate(LABELS)}
                    rows[split].append({
                        "id": row_id, "family_id": family["family_id"], "topic": topic,
                        "question": template.format(question=family["question"]),
                        "choices": choices, "answer": LABELS[answer_index],
                        "rationale": family["rationale"], "source_ids": family["source_ids"],
                        "split": split,
                    })
            offset += count
    return rows


def _stats(rows_by_split):
    return {
        "counts": {split: len(rows) for split, rows in rows_by_split.items()},
        "family_counts": {split: len({row["family_id"] for row in rows})
                          for split, rows in rows_by_split.items()},
        "answer_counts": {split: {label: sum(row["answer"] == label for row in rows) for label in LABELS}
                          for split, rows in rows_by_split.items()},
        "per_topic": {topic: {split: {
            "rows": sum(row["topic"] == topic for row in rows),
            "families": len({row["family_id"] for row in rows if row["topic"] == topic}),
            "answers": {label: sum(row["topic"] == topic and row["answer"] == label for row in rows)
                        for label in LABELS},
        } for split, rows in rows_by_split.items()} for topic in TOPICS},
    }


def _dump(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def _file_record(payload):
    return {"sha256": hashlib.sha256(payload).hexdigest(), "bytes": len(payload)}


def _manifest(rows, payloads):
    return {
        "schema_version": SCHEMA_VERSION, "dataset_version": DATASET_VERSION, "seed": SEED,
        "statistical_unit": "family", "variants_per_family": 3,
        "split_method": "SHA256 rank of UTF-8 '42:split:{family_id}', ascending within topic",
        "family_split_per_topic": FAMILY_SPLIT_COUNTS,
        "total_rows": sum(len(values) for values in rows.values()),
        "total_families": len({row["family_id"] for values in rows.values() for row in values}),
        **_stats(rows),
        "provenance": {"ai_authored": True, "synthetic": True,
                       "human_independently_reviewed": False,
                       "sources_are_conceptual_references": True},
        "generator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "files": {name: _file_record(payloads[name]) for name in PAYLOAD_FILES},
    }


def build_dataset(output_dir):
    """Regenerate from the adjacent versioned data catalog, using seed 42.

    Copies catalog, sources and card into output_dir for a standalone audited bundle.
    Returns the manifest. Existing split files and manifest are replaced.
    """
    payloads = {name: (DATA_DIR / name).read_bytes()
                for name in ("families.json", "sources.json", "DATA_CARD.md")}
    catalog = _json(payloads["families.json"].decode("utf-8"))
    sources = _json(payloads["sources.json"].decode("utf-8"))
    errors = _catalog_errors(catalog, sources)
    if errors:
        raise ValueError("\n".join(errors))
    rows = _generate(catalog)
    for split in SPLITS:
        payloads[f"{split}.jsonl"] = "".join(
            json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n" for row in rows[split]).encode("utf-8")
    manifest = _manifest(rows, payloads)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, payload in payloads.items():
        (output_dir / name).write_bytes(payload)
    (output_dir / "manifest.json").write_bytes(_dump(manifest))
    report = audit_dataset(output_dir)
    if not report["ok"]:
        raise ValueError("generated dataset failed audit\n" + "\n".join(report["errors"]))
    return manifest


def audit_dataset(data_dir):
    """Audit row schema, family leakage, canonical stems, references and SHA256.

    Diagnostics also compare every row with regeneration, so a rewritten manifest
    alone cannot conceal a changed label or missing/extra variant. Similarity
    warnings are heuristic and cannot certify semantic independence.
    """
    data_dir = Path(data_dir)
    errors, warnings = [], []
    catalog = sources = manifest = None
    for name in ("families.json", "sources.json", "manifest.json"):
        try:
            value = _read_json(data_dir / name)
            if name == "families.json":
                catalog = value
            elif name == "sources.json":
                sources = value
            else:
                manifest = value
        except ValueError as exc:
            errors.append(str(exc))
    catalog_problems = _catalog_errors(catalog, sources)
    errors.extend(catalog_problems)
    rows_by_split = {}
    ids, families, stems = {}, defaultdict(list), {}
    for split in SPLITS:
        rows, problems = _scan_rows(data_dir / f"{split}.jsonl")
        errors.extend(problems)
        rows_by_split[split] = rows
        for row in rows:
            row_id = row["id"]
            if row_id in ids:
                errors.append(f"duplicate row id {row_id!r} in {split} and {ids[row_id]}")
            ids[row_id] = split
            if row["split"] != split:
                errors.append(f"{row_id}: split field disagrees with {split}.jsonl")
            if row["topic"] not in TOPICS:
                errors.append(f"{row_id}: unknown topic {row['topic']!r}")
            if not re.fullmatch(re.escape(row["topic"]) + r"\.[0-9]{3}", row["family_id"]):
                errors.append(f"{row_id}: family_id/topic namespace mismatch")
            if not re.fullmatch(re.escape(row["family_id"]) + r"\.v[123]", row_id):
                errors.append(f"{row_id}: row id/family_id/variant mismatch")
            families[row["family_id"]].append((split, row))
            stem = _normal(_stem(row["question"]))
            if stem in stems:
                prior_split, prior_family = stems[stem]
                if prior_split != split or prior_family != row["family_id"]:
                    errors.append(f"duplicate question/scenario stem across families or splits: {row_id}")
            else:
                stems[stem] = (split, row["family_id"])
    for family_id, entries in families.items():
        family_rows = [row for _, row in entries]
        if len({split for split, _ in entries}) != 1:
            errors.append(f"family leakage across splits: {family_id}")
        if len({row["topic"] for row in family_rows}) != 1:
            errors.append(f"family_id/topic inconsistency: {family_id}")
        if len(entries) != 3 or {row["id"] for row in family_rows} != {f"{family_id}.v{i}" for i in (1, 2, 3)}:
            errors.append(f"family {family_id} must have exactly variants v1/v2/v3")
        signatures = {(
            _normal(_stem(row["question"])), tuple(sorted(row["choices"].values())),
            row["choices"][row["answer"]], row["rationale"], tuple(row["source_ids"]),
        ) for row in family_rows}
        if len(signatures) != 1:
            errors.append(f"inconsistent scenario/choices/correct answer/rationale/sources in family {family_id}")
    stats = _stats(rows_by_split)
    for split in SPLITS:
        answers = list(stats["answer_counts"][split].values())
        if max(answers) - min(answers) > 1:
            errors.append(f"answer imbalance in {split}: {stats['answer_counts'][split]}")
        for topic in TOPICS:
            counts = list(stats["per_topic"][topic][split]["answers"].values())
            if max(counts) - min(counts) > 1:
                errors.append(f"answer imbalance in {topic}/{split}")
    payloads = {}
    for name in PAYLOAD_FILES:
        try:
            payloads[name] = (data_dir / name).read_bytes()
        except OSError as exc:
            errors.append(f"missing/unreadable payload {name}: {exc}")
    if not catalog_problems:
        expected = _generate(catalog)
        expected_map = {row["id"]: row for values in expected.values() for row in values}
        for split, rows in rows_by_split.items():
            for row in rows:
                if row != expected_map.get(row["id"]):
                    errors.append(f"{row['id']}: differs from versioned family generation (including source references)")
            if {row["id"] for row in rows} != {row["id"] for row in expected[split]}:
                errors.append(f"{split}: missing, extra or incorrectly split row ids")
        # Compare independent base scenarios only, never the three dependent variants.
        family_splits = {row["family_id"]: split for split, values in expected.items() for row in values}
        base = [(family["family_id"], _normal(family["question"])) for family in catalog["families"]]
        grams = [(family_id, {question[i:i + 4] for i in range(max(1, len(question) - 3))})
                 for family_id, question in base]
        for index, (first_id, first) in enumerate(grams):
            for second_id, second in grams[index + 1:]:
                if family_splits[first_id] != family_splits[second_id]:
                    similarity = len(first & second) / max(1, len(first | second))
                    if similarity >= 0.8:
                        warnings.append(f"possible cross-split paraphrase {first_id}/{second_id}, 4-gram Jaccard={similarity:.3f}")
        if len(payloads) == len(PAYLOAD_FILES):
            expected_manifest = _manifest(expected, payloads)
            if not isinstance(manifest, dict):
                errors.append("manifest.json must be an object")
            else:
                for key, value in expected_manifest.items():
                    if manifest.get(key) != value:
                        errors.append(f"manifest mismatch for {key} (SHA256/counts/provenance/generator integrity)")
    elif isinstance(manifest, dict):
        records = manifest.get("files")
        if not isinstance(records, dict):
            errors.append("manifest files must be an object")
        else:
            for name, payload in payloads.items():
                if records.get(name) != _file_record(payload):
                    errors.append(f"manifest SHA256/size mismatch for {name}")
    return {"ok": not errors, "valid": not errors, "errors": errors, "warnings": warnings,
            "seed": SEED, "dataset_version": DATASET_VERSION, **stats,
            "total_rows": sum(stats["counts"].values()), "total_families": len(families),
            "statistical_unit": "family"}
