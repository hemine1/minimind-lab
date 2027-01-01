"""Build an offline evaluation report from one or more experiment JSONL files.

Run ``python -m minimind_lab.report --input run.jsonl --output report``. Repeat
``--input`` for additional files and use ``--csv`` for prediction review CSV.
Rows are grouped by mode. Every pair of modes must align completely.
"""

from __future__ import annotations

import argparse
import csv
import html
import itertools
import json
from collections import defaultdict
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

from .metrics import OPTIONS, _validated_rows, compare, summarize

LIMITATIONS = [
    "This lab evaluates a small synthetic, closed-set four-choice task. These results do not establish broad assistant quality, real-world performance, or general reasoning ability.",
    "The independent statistical unit is the family, because variants within a family are dependent. Accuracy is row-weighted. Macro topic accuracy gives each observed topic equal weight. Missing topics have no measured accuracy.",
    "The 95% intervals use a percentile family-cluster bootstrap with 5,000 draws and seed 42. Entire families are sampled with replacement. Paired deltas resample the same families in both modes. Intervals describe these observed families only.",
    "No statistical significance claims are made. Limited independent family groups can produce unstable or degenerate intervals, including zero-width intervals. Interval overlap or exclusion of zero is not treated as proof of a reliable improvement.",
    "Every comparison requires identical IDs and matching family, topic, and reference answer. No mismatched or missing pairs are silently omitted. Delta is mode B minus mode A, in percentage points when displayed.",
    "A valid prediction is exactly A, B, C, or D. Null, empty, lowercase, and multi-letter predictions are invalid and count as incorrect in the full accuracy denominator. Correctness is recomputed from the prediction and reference answer.",
    "Likelihood ranking selects among candidate answers using option scores. Greedy generation emits answer text autoregressively. These are different evaluation procedures and their accuracies and latencies should be interpreted with that distinction. Labels are used to describe the procedure and do not independently verify execution.",
    "Latency and token counts are supplied observations. Hardware, batching, warm-up, prompt length, and scoring procedure affect them. Mean token count uses only rows with a supplied token count, and its observation count is shown. No training cost or unmeasured metric is inferred.",
    "Input files alone do not verify held-out split integrity, absence of training contamination, or representativeness. Test families must remain held out during training and model selection. Multiple comparisons and repeated tuning are not corrected here.",
]


def _reject_constant(value: str) -> None:
    raise ValueError(f"non-finite JSON constant {value!r}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def load_experiments(paths: Iterable[str | Path]) -> list[dict[str, Any]]:
    """Read strict JSONL, keeping file and line information in parse errors."""
    rows = []
    for raw_path in paths:
        path = Path(raw_path)
        file_count = 0
        with path.open(encoding="utf-8-sig") as source:
            for line_number, line in enumerate(source, 1):
                if not line.strip():
                    continue
                try:
                    row = json.loads(
                        line, parse_constant=_reject_constant, object_pairs_hook=_unique_object
                    )
                    if not isinstance(row, dict):
                        raise ValueError("expected a JSON object")
                    _validated_rows([row])
                except (ValueError, TypeError, RecursionError) as exc:
                    raise ValueError(f"{path} line {line_number}: {exc}") from exc
                rows.append(row)
                file_count += 1
        if not file_count:
            raise ValueError(f"{path} contains no experiment rows")
    if not rows:
        raise ValueError("at least one nonempty input is required")
    return rows


def _procedure(mode: str) -> str:
    label = mode.lower()
    ranking = any(part in label for part in ("likelihood", "ranking", "rank"))
    generation = any(part in label for part in ("greedy", "generation", "generate"))
    if ranking and generation:
        return "Label mentions likelihood ranking and greedy generation. Verify the procedure."
    if ranking:
        return "Likelihood ranking of candidate answers"
    if generation:
        return "Greedy or autoregressive generation indicated by label"
    return "Procedure unspecified by mode label"


def _text(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def _escape(value: Any) -> str:
    return html.escape(_text(value), quote=True)


def _percent(value: float | None) -> str:
    return "N/A" if value is None else f"{value * 100:.2f}%"


def _interval(values: list[float] | None, *, delta: bool = False) -> str:
    if values is None:
        return "N/A"
    suffix = " pp" if delta else "%"
    return f"[{values[0] * 100:.2f}, {values[1] * 100:.2f}]{suffix}"


def _measurement(value: float | None) -> str:
    return "N/A" if value is None else f"{value:.3f}"


def _table(headers: list[str], rows: list[list[Any]]) -> str:
    heading = "".join(f"<th scope=\"col\">{_escape(value)}</th>" for value in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{_escape(value)}</td>" for value in row) + "</tr>"
        for row in rows
    )
    return f"<div class=\"scroll\"><table><thead><tr>{heading}</tr></thead><tbody>{body}</tbody></table></div>"


def _markdown_table(headers: list[str], rows: list[list[Any]]) -> str:
    def cell(value: Any) -> str:
        # Numeric HTML references prevent user labels from becoming Markdown.
        escaped = _escape(value).replace("\r", " ").replace("\n", " ")
        for char in ("\\", "|", "`", "[", "]", "*", "_"):
            escaped = escaped.replace(char, f"&#{ord(char)};")
        return escaped

    lines = ["| " + " | ".join(cell(value) for value in headers) + " |"]
    lines.append("| " + " | ".join("---" for _ in headers) + " |")
    lines.extend("| " + " | ".join(cell(value) for value in row) + " |" for row in rows)
    return "\n".join(lines)


def build_report(rows: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Validate all modes and pairs before producing report data."""
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for index, row in enumerate(rows):
        validated = _validated_rows([row], f"rows[{index}]")[0]
        groups[validated["mode"]].append(validated)
    if not groups:
        raise ValueError("report requires at least one experiment row")
    groups = {mode: _validated_rows(members) for mode, members in sorted(groups.items())}
    summaries = {mode: summarize(members) for mode, members in groups.items()}
    comparisons = [compare(groups[a], groups[b]) for a, b in itertools.combinations(groups, 2)]
    predictions = []
    for mode, members in groups.items():
        for row in members:
            review = dict(row)
            review["correct"] = row["prediction"] == row["answer"]
            review["invalid"] = row["prediction"] not in OPTIONS
            predictions.append(review)
    return {
        "schema_version": 1,
        "summaries": summaries,
        "comparisons": comparisons,
        "procedures": {mode: _procedure(mode) for mode in groups},
        "limitations": list(LIMITATIONS),
        "predictions": predictions,
    }


def _sections(report: dict[str, Any]) -> list[tuple[str, list[str], list[list[Any]]]]:
    measurements = []
    topics = []
    for mode, item in report["summaries"].items():
        measurements.append([
            mode, report["procedures"][mode], item["count"], item["family_count"],
            item["correct_count"], _percent(item["accuracy"]), _interval(item["accuracy_ci95"]),
            _percent(item["macro_topic_accuracy"]), item["invalid_count"], _percent(item["invalid_rate"]),
            _measurement(item["mean_latency_ms"]), _measurement(item["mean_token_count"]),
            item["token_count_observations"],
        ])
        for topic, measurement in item["per_topic"].items():
            topics.append([mode, topic, measurement["count"], measurement["family_count"],
                           _percent(measurement["accuracy"]), measurement["invalid_count"],
                           _percent(measurement["invalid_rate"])])
    comparisons = [
        [item["mode_a"], item["mode_b"], item["paired_count"], item["family_count"],
         f"{item['accuracy_delta'] * 100:+.2f} pp", _interval(item["delta_ci95"], delta=True),
         item["improved_count"], item["regressed_count"], item["both_correct_count"], item["both_wrong_count"]]
        for item in report["comparisons"]
    ]
    return [
        ("Measurements", ["Mode", "Procedure from label", "Rows", "Families", "Correct", "Accuracy",
          "95% family CI", "Macro topic accuracy", "Invalid", "Invalid rate", "Mean latency ms",
          "Mean tokens", "Token observations"], measurements),
        ("Topic measurements", ["Mode", "Topic", "Rows", "Families", "Accuracy", "Invalid", "Invalid rate"], topics),
        ("Paired accuracy deltas", ["Mode A", "Mode B", "Paired rows", "Families", "Delta B minus A",
          "95% paired family CI", "Improved", "Regressed", "Both correct", "Both incorrect"], comparisons),
    ]


def _html(report: dict[str, Any]) -> str:
    sections = []
    for title, headers, rows in _sections(report):
        content = _table(headers, rows) if rows else "<p>No paired comparison is available with one mode.</p>"
        sections.append(f"<section><h2>{_escape(title)}</h2>{content}</section>")
    reviews = []
    for row in report["predictions"]:
        label = f"{row['mode']} / {row['id']} / {'invalid' if row['invalid'] else 'correct' if row['correct'] else 'incorrect'}"
        # Every supplied field, including raw output and optional metadata, is escaped.
        raw = json.dumps(row, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        reviews.append(f"<details><summary>{_escape(label)}</summary><pre>{_escape(raw)}</pre></details>")
    limitations = "".join(f"<li>{_escape(item)}</li>" for item in report["limitations"])
    warnings = []
    for mode, measurement in report["summaries"].items():
        for warning in measurement["bootstrap"]["warnings"]:
            warnings.append(f"<li>{_escape(mode)} — {_escape(warning)}</li>")
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        """<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">"""
        '<title>MiniMind evaluation report</title><style>'
        'body{font:16px/1.55 system-ui,sans-serif;max-width:1500px;margin:2rem auto;padding:0 1rem;color:#172033;background:#fafbfc}'
        'h1,h2{line-height:1.2}table{border-collapse:collapse;width:100%;font-size:.9rem}'
        'th,td{border:1px solid #cbd2dc;padding:.55rem;text-align:left;vertical-align:top}'
        'th{background:#e9eef5}.scroll{overflow-x:auto}section{margin:2rem 0}'
        '.notice{background:#fff4d6;border-left:5px solid #a66100;padding:1rem}'
        'pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#edf0f4;padding:1rem}'
        'details{margin:.6rem 0}summary{cursor:pointer;overflow-wrap:anywhere}'
        '</style></head><body><main><h1>MiniMind evaluation report</h1>'
        '<p class="notice">Small synthetic task with limited independent family groups. '
        'No statistical significance claims are made.</p>'
        f'<section><h2>Scope and limitations</h2><ul>{limitations}</ul></section>'
        + "".join(sections)
        + f'<section><h2>Interval cautions</h2><ul>{"".join(warnings)}</ul></section>'
        + '<section><h2>Prediction review</h2><p>All supplied fields are retained below for error analysis. '
        'Compare predictions, reference answers, family variants, topics, raw outputs, and option scores.</p>'
        + "".join(reviews) + '</section></main></body></html>\n'
    )


def _markdown(report: dict[str, Any]) -> str:
    parts = ["# MiniMind evaluation report", "Small synthetic task with limited independent family groups. No statistical significance claims are made.",
             "## Scope and limitations", "\n".join(f"- {item}" for item in report["limitations"])]
    for title, headers, rows in _sections(report):
        parts.extend([f"## {title}", _markdown_table(headers, rows) if rows else "No paired comparison is available with one mode."])
    parts.append("## Interval cautions")
    parts.append("\n".join(
        f"- {_escape(mode)} — {warning}"
        for mode, measurement in report["summaries"].items() for warning in measurement["bootstrap"]["warnings"]
    ))
    parts.extend(["## Prediction review", "All supplied fields follow as JSON for error analysis."])
    for row in report["predictions"]:
        raw = json.dumps(row, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        parts.append("\n".join("    " + line for line in raw.splitlines()))
    return "\n\n".join(parts) + "\n"


def _csv_cell(value: Any) -> str:
    text = _text(value)
    # Preserve raw values in JSON/HTML while making the optional spreadsheet safe.
    return "'" + text if text.lstrip().startswith(("=", "+", "-", "@")) or text.startswith(("\t", "\r", "\n")) else text


def write_report(rows: Iterable[Mapping[str, Any]], output_dir: str | Path, *, csv_export: bool = False) -> dict[str, Any]:
    """Write index.html, summary.json, summary.md, and optional predictions.csv.

    Validation and all paired comparisons finish before any files are written.
    The returned dictionary is exactly the JSON report data.
    """
    report = build_report(rows)
    html_text = _html(report)
    markdown_text = _markdown(report)
    json_text = json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "index.html").write_text(html_text, encoding="utf-8")
    (destination / "summary.md").write_text(markdown_text, encoding="utf-8")
    (destination / "summary.json").write_text(json_text, encoding="utf-8")
    if csv_export:
        preferred = ["mode", "id", "family_id", "topic", "answer", "prediction", "correct", "invalid",
                     "latency_ms", "token_count", "output", "option_scores"]
        extra = sorted({key for row in report["predictions"] for key in row} - set(preferred))
        fields = preferred + extra
        with (destination / "predictions.csv").open("w", encoding="utf-8-sig", newline="") as target:
            writer = csv.writer(target)
            writer.writerow([_csv_cell(field) for field in fields])
            for row in report["predictions"]:
                writer.writerow([_csv_cell(row.get(field)) for field in fields])
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build an offline report for completely aligned experiment modes.")
    parser.add_argument("--input", action="append", required=True, type=Path, help="Experiment JSONL file. May be repeated.")
    parser.add_argument("--output", required=True, type=Path, help="Report directory")
    parser.add_argument("--csv", action="store_true", help="Also export predictions.csv. Formula-like cells receive a leading apostrophe.")
    args = parser.parse_args(argv)
    try:
        rows = load_experiments(args.input)
        report = write_report(rows, args.output, csv_export=args.csv)
    except (OSError, ValueError, TypeError, RecursionError) as exc:
        parser.error(str(exc))
    print(f"Wrote {len(report['summaries'])} mode summaries to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
