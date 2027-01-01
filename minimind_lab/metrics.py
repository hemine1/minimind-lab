"""Standard-library evaluation for one experiment mode at a time.

``summarize(rows)`` returns row-weighted accuracy, macro topic accuracy,
``per_topic`` measurements, invalid output rate, and ``accuracy_ci95``.
``compare(a, b)`` reports ``accuracy_delta`` as B minus A and ``delta_ci95``.
Intervals are percentile family-cluster bootstraps with a fixed seed. Entire
families are sampled with replacement and their rows retain equal weight.
Neither API performs a significance test. Undefined measurements are None.
"""

from __future__ import annotations

import math
import random
from collections import defaultdict
from collections.abc import Iterable, Mapping
from typing import Any

BOOTSTRAP_SEED = 42
BOOTSTRAP_RESAMPLES = 5000
OPTIONS = frozenset("ABCD")
REQUIRED_FIELDS = ("id", "family_id", "topic", "answer", "prediction", "mode", "latency_ms")


def _finite_json(value: Any, path: str) -> None:
    """Reject non-JSON objects and non-finite numbers, including metadata."""
    if value is None or isinstance(value, (str, bool, int)):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"{path} must contain only finite numbers")
        return
    if isinstance(value, Mapping):
        for key, child in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{path} must have string keys")
            _finite_json(child, f"{path}.{key}")
        return
    if isinstance(value, (list, tuple)):
        for index, child in enumerate(value):
            _finite_json(child, f"{path}[{index}]")
        return
    raise ValueError(f"{path} must be JSON-compatible")


def _number(value: Any, path: str, *, nonnegative: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{path} must be a finite number")
    try:
        number = float(value)
    except (ValueError, OverflowError) as exc:
        raise ValueError(f"{path} must be a finite number") from exc
    if not math.isfinite(number) or (nonnegative and number < 0):
        qualifier = "nonnegative and finite" if nonnegative else "finite"
        raise ValueError(f"{path} must be {qualifier}")
    return number


def _validated_rows(rows: Iterable[Mapping[str, Any]], label: str = "rows") -> list[dict[str, Any]]:
    if isinstance(rows, (str, bytes, Mapping)):
        raise ValueError(f"{label} must be an iterable of row objects")
    try:
        iterator = iter(rows)
    except TypeError as exc:
        raise ValueError(f"{label} must be an iterable of row objects") from exc
    result = []
    seen = set()
    modes = set()
    for index, original in enumerate(iterator):
        path = f"{label}[{index}]"
        if not isinstance(original, Mapping):
            raise ValueError(f"{path} must be a row object")
        row = dict(original)
        _finite_json(row, path)
        missing = [field for field in REQUIRED_FIELDS if field not in row]
        if missing:
            raise ValueError(f"{path} missing required fields {', '.join(missing)}")
        for field in ("id", "family_id", "topic", "mode"):
            if not isinstance(row[field], str) or not row[field].strip():
                raise ValueError(f"{path}.{field} must be a nonempty string")
        if row["id"] in seen:
            raise ValueError(f"{label} contains duplicate id {row['id']!r}")
        seen.add(row["id"])
        modes.add(row["mode"])
        if not isinstance(row["answer"], str) or row["answer"] not in OPTIONS:
            raise ValueError(f"{path}.answer must be A, B, C, or D")
        if row["prediction"] is not None and not isinstance(row["prediction"], str):
            raise ValueError(f"{path}.prediction must be a string or null")
        _number(row["latency_ms"], f"{path}.latency_ms", nonnegative=True)
        if row.get("token_count") is not None:
            tokens = row["token_count"]
            if isinstance(tokens, bool) or not isinstance(tokens, int) or tokens < 0:
                raise ValueError(f"{path}.token_count must be a nonnegative integer")
            _number(tokens, f"{path}.token_count", nonnegative=True)
        if row.get("output") is not None and not isinstance(row["output"], str):
            raise ValueError(f"{path}.output must be a string or null")
        if "correct" in row:
            if not isinstance(row["correct"], bool) or row["correct"] != _correct(row):
                raise ValueError(f"{path}.correct disagrees with answer and prediction or is not boolean")
        if row.get("option_scores") is not None:
            scores = row["option_scores"]
            if not isinstance(scores, Mapping) or set(scores) != OPTIONS:
                raise ValueError(f"{path}.option_scores must map A, B, C, and D to finite numbers")
            for option, score in scores.items():
                _number(score, f"{path}.option_scores.{option}")
        result.append(row)
    if len(modes) > 1:
        raise ValueError(f"{label} must contain exactly one mode, found {sorted(modes)!r}")
    return sorted(result, key=lambda row: row["id"])


def _correct(row: Mapping[str, Any]) -> bool:
    return row["prediction"] == row["answer"]


def _invalid(row: Mapping[str, Any]) -> bool:
    return row["prediction"] not in OPTIONS


def _mean(values: list[float]) -> float | None:
    # All callers supply nonnegative values. Normalize to keep the sum finite
    # even when every latency is the largest representable float.
    if not values:
        return None
    scale = max(values)
    if scale == 0:
        return 0.0
    return (math.fsum(value / scale for value in values) / len(values)) * scale


def _percentile(ordered: list[float], probability: float) -> float:
    position = (len(ordered) - 1) * probability
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = position - lower
    return ordered[lower] * (1 - fraction) + ordered[upper] * fraction


def _cluster_interval(clusters: list[tuple[int, int]]) -> list[float] | None:
    """Bootstrap (numerator, row count) clusters, including signed deltas."""
    if not clusters:
        return None
    rng = random.Random(BOOTSTRAP_SEED)
    estimates = []
    for _ in range(BOOTSTRAP_RESAMPLES):
        numerator = denominator = 0
        for _ in clusters:
            total, count = clusters[rng.randrange(len(clusters))]
            numerator += total
            denominator += count
        estimates.append(numerator / denominator)
    estimates.sort()
    return [_percentile(estimates, 0.025), _percentile(estimates, 0.975)]


def _bootstrap_details(family_count: int) -> dict[str, Any]:
    warnings = [
        "Intervals describe resampling uncertainty for these observed families only.",
        "No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.",
    ]
    if family_count == 0:
        warnings.append("No observations are available, so accuracy and its interval are undefined.")
    elif family_count == 1:
        warnings.append("One family yields a degenerate interval and cannot estimate between-family uncertainty.")
    return {
        "method": "percentile family-cluster bootstrap",
        "confidence_level": 0.95,
        "seed": BOOTSTRAP_SEED,
        "resamples": BOOTSTRAP_RESAMPLES if family_count else 0,
        "unit": "family_id",
        "estimand": "row-weighted accuracy with whole families resampled",
        "warnings": warnings,
    }


def summarize(rows: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize a single mode, rejecting duplicate IDs and malformed rows.

    An invalid prediction is anything other than exactly A/B/C/D, including
    null, whitespace, lowercase, and multiple letters. It remains in the
    accuracy denominator and is incorrect. Optional ``correct`` is verified.
    Empty input has zero counts and null rates, means, and interval.
    """
    validated = _validated_rows(rows)
    count = len(validated)
    topics: dict[str, list[dict[str, Any]]] = defaultdict(list)
    families: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in validated:
        topics[row["topic"]].append(row)
        families[row["family_id"]].append(row)
    per_topic = {}
    for topic, members in sorted(topics.items()):
        correct = sum(_correct(row) for row in members)
        invalid = sum(_invalid(row) for row in members)
        per_topic[topic] = {
            "count": len(members),
            "correct_count": correct,
            "accuracy": correct / len(members),
            "invalid_count": invalid,
            "invalid_rate": invalid / len(members),
            "family_count": len({row["family_id"] for row in members}),
        }
    correct = sum(_correct(row) for row in validated)
    invalid = sum(_invalid(row) for row in validated)
    clusters = [
        (sum(_correct(row) for row in families[family]), len(families[family]))
        for family in sorted(families)
    ]
    tokens = [float(row["token_count"]) for row in validated if row.get("token_count") is not None]
    return {
        "mode": validated[0]["mode"] if validated else None,
        "count": count,
        "correct_count": correct,
        "accuracy": correct / count if count else None,
        "macro_topic_accuracy": _mean([item["accuracy"] for item in per_topic.values()]),
        "per_topic": per_topic,
        "invalid_count": invalid,
        "invalid_rate": invalid / count if count else None,
        "family_count": len(families),
        "accuracy_ci95": _cluster_interval(clusters),
        "mean_latency_ms": _mean([float(row["latency_ms"]) for row in validated]),
        "mean_token_count": _mean(tokens),
        "token_count_observations": len(tokens),
        "bootstrap": _bootstrap_details(len(families)),
    }


def compare(a: Iterable[Mapping[str, Any]], b: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Compare B minus A using every aligned row and paired family draws.

    Both modes must be nonempty and contain identical ID sets. Every matched
    ID must also agree on family_id, topic, and answer. No pair is dropped.
    """
    left = _validated_rows(a, "a")
    right = _validated_rows(b, "b")
    if not left or not right:
        raise ValueError("paired comparison requires nonempty inputs")
    left_ids = {row["id"] for row in left}
    right_ids = {row["id"] for row in right}
    if left_ids != right_ids:
        raise ValueError(
            f"paired comparison requires identical ids; missing from b {sorted(left_ids - right_ids)!r}; "
            f"missing from a {sorted(right_ids - left_ids)!r}"
        )
    families: dict[str, list[tuple[int, int]]] = defaultdict(list)
    both_correct = both_wrong = improved = regressed = 0
    for first, second in zip(left, right):
        for field in ("id", "family_id", "topic", "answer"):
            if first[field] != second[field]:
                raise ValueError(
                    f"paired comparison mismatch for id {first['id']!r} in {field}: "
                    f"{first[field]!r} != {second[field]!r}"
                )
        score_a, score_b = int(_correct(first)), int(_correct(second))
        families[first["family_id"]].append((score_a, score_b))
        both_correct += score_a == score_b == 1
        both_wrong += score_a == score_b == 0
        improved += score_b > score_a
        regressed += score_b < score_a
    count = len(left)
    clusters = [
        (sum(score_b - score_a for score_a, score_b in families[family]), len(families[family]))
        for family in sorted(families)
    ]
    details = _bootstrap_details(len(families))
    details["estimand"] = "row-weighted accuracy delta B minus A with the same families resampled in both modes"
    return {
        "mode_a": left[0]["mode"],
        "mode_b": right[0]["mode"],
        "paired_count": count,
        "family_count": len(families),
        "accuracy_a": sum(_correct(row) for row in left) / count,
        "accuracy_b": sum(_correct(row) for row in right) / count,
        "accuracy_delta": (improved - regressed) / count,
        "delta_ci95": _cluster_interval(clusters),
        "both_correct_count": both_correct,
        "both_wrong_count": both_wrong,
        "improved_count": improved,
        "regressed_count": regressed,
        "invalid_count_a": sum(_invalid(row) for row in left),
        "invalid_count_b": sum(_invalid(row) for row in right),
        "bootstrap": details,
    }
