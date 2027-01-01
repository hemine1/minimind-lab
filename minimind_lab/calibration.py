"""Four-option conditional calibration and a validation-fitted refusal policy.

A service can load the saved policy and process original scores as follows.

    policy = load_calibration(
        "experiments/optimization-v2/calibration/calibration.json"
    )
    p = policy.probabilities(option_scores)
    accepted = policy.should_answer(option_scores)

Both methods take the original A/B/C/D score mapping. Neither accepts labels.
The frozen policy exposes model, base_sha256, adapter_sha256,
adapter_metadata_sha256, dtype, scope, temperature and threshold. A null
threshold always refuses. The required adapter_metadata_sha256 identifies the
exact adapter.json bytes consumed by the loader, including config.alpha.
Identity fields inherit historical prediction metadata and the archived
sidecar, without certifying a fresh model run. The caller must check every
identity field against the serving model and its sidecar before using it.

``fit_calibration(validation_rows, *, model_identity)`` uses validation labels
only. ``evaluate_calibration(test_rows, artifact)`` never refits and rejects
overlapping validation IDs or families recorded in the artifact. Required row
fields are id, family_id, mode, answer, prediction and option_scores. Mode must
be qkvo-r8-likelihood. Prediction is the highest original score with A/B/C/D
order breaking ties. Optional split must agree with the API's split. Empty fit
input is invalid. Empty evaluation returns null metrics.

Probabilities normalize only the four supplied options. They are not full
vocabulary output probabilities. Positive temperature preserves prediction
and accuracy, including score ties. NLL uses log-sum-exp without probability
clipping. An NLL outside the finite float range raises ValueError. Validation
reuse for model selection, calibration and refusal is adaptive. Distinct
families are the grouping unit, and empirical accuracy gives no risk guarantee.
"""

from __future__ import annotations

import hashlib
import json
import math
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

OPTIONS = ("A", "B", "C", "D")
MODEL = "qkvo-r8"
SCOPE = "conditional_on_A_B_C_D"
MIN_FAMILIES = 8
MIN_ACCURACY = 0.8
TEMPERATURE_GRID = tuple(
    0.25 if i == 0 else 8.0 if i == 120 else
    math.exp(math.log(0.25) + i * math.log(32.0) / 120)
    for i in range(121)
)
LIMITATIONS = (
    "Probabilities are conditional on the four supplied A/B/C/D options and are not full vocabulary output probabilities.",
    "Positive temperature preserves the original score argmax and does not improve accuracy.",
    "Validation was already used for model selection and is reused for temperature and refusal selection. This is adaptive.",
    "Family-disjoint validation and test prevent shared families. Variants within one family are dependent, and distinct observed families do not prove independence.",
    "The refusal requirement is row-weighted empirical accuracy at least 0.8 across at least 8 distinct accepted validation families. It provides no population or deployment risk guarantee.",
    "Model identity inherits historical prediction metadata and the archived adapter.json sidecar, including its loading config. Calibration does not rerun the model or verify a newly loaded checkpoint and sidecar.",
)


def _finite_json(value: Any, where: str = "input") -> None:
    if value is None or isinstance(value, (str, bool, int)):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"{where} must contain finite numbers")
        return
    if isinstance(value, Mapping):
        for key, child in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{where} requires string object keys")
            _finite_json(child, f"{where}.{key}")
        return
    if isinstance(value, (list, tuple)):
        for i, child in enumerate(value):
            _finite_json(child, f"{where}[{i}]")
        return
    raise ValueError(f"{where} must be JSON-compatible")


def _number(value: Any, where: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{where} must be a finite number")
    try:
        result = float(value)
    except (OverflowError, ValueError) as exc:
        raise ValueError(f"{where} must be a finite number") from exc
    if not math.isfinite(result):
        raise ValueError(f"{where} must be a finite number")
    return result


def _text(value: Any, where: str) -> str:
    if not isinstance(value, str) or not value or value.strip() != value:
        raise ValueError(f"{where} must be a nonempty trimmed string")
    return value


def _scores(scores: Any) -> dict[str, float]:
    if not isinstance(scores, Mapping) or set(scores) != set(OPTIONS):
        raise ValueError("option_scores must map exactly A/B/C/D to finite numbers")
    return {key: _number(scores[key], f"option_scores.{key}") for key in OPTIONS}


def _temperature(value: Any) -> float:
    result = _number(value, "temperature")
    if result <= 0:
        raise ValueError("temperature must be positive")
    return result


def _threshold(value: Any) -> float | None:
    if value is None:
        return None
    result = _number(value, "threshold")
    if not 0 <= result <= 1:
        raise ValueError("threshold must be in [0, 1] or null")
    return result


def _distribution(scores: Mapping[str, float], temperature: float):
    highest = max(scores.values())
    offsets = {}
    for key in OPTIONS:
        difference = scores[key] - highest
        # Dividing first recovers representable gaps when subtraction overflows.
        if not math.isfinite(difference) and temperature >= 1:
            offset = scores[key] / temperature - highest / temperature
        else:
            offset = difference / temperature
        offsets[key] = offset
    weights = {key: math.exp(offsets[key]) for key in OPTIONS}
    denominator = math.fsum(weights.values())
    return ({key: weights[key] / denominator for key in OPTIONS},
            offsets, math.log(denominator))


def probabilities(option_scores: Mapping[str, float], temperature: float = 1.0) -> dict[str, float]:
    """Return stable four-option conditional softmax with a positive temperature.

    Only original scores are accepted. Scores can be arbitrarily signed finite
    floats. Extreme negative gaps may underflow to probability zero.
    """
    return _distribution(_scores(option_scores), _temperature(temperature))[0]


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON object key {key!r}")
        result[key] = value
    return result


def _constant(value):
    raise ValueError(f"non-finite JSON constant {value}")


def read_json(path: str | Path) -> Any:
    """Read strict finite JSON and reject duplicate object keys."""
    result = json.loads(Path(path).read_text(encoding="utf-8"),
                        object_pairs_hook=_object, parse_constant=_constant)
    _finite_json(result, str(path))
    return result


def read_jsonl(path: str | Path) -> list[dict[str, Any]]:
    """Read strict JSON objects with line-numbered errors and no blank rows."""
    result = []
    with Path(path).open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            try:
                row = json.loads(line, object_pairs_hook=_object, parse_constant=_constant)
                if not isinstance(row, dict):
                    raise ValueError("row must be an object")
                _finite_json(row)
            except (ValueError, TypeError) as exc:
                raise ValueError(f"{path} line {number} invalid JSON row") from exc
            result.append(row)
    return result


def validate_rows(rows: Iterable[Mapping[str, Any]], *, split: str) -> list[dict[str, Any]]:
    """Validate labeled likelihood rows and sort by ID for deterministic fits."""
    if split not in ("validation", "test"):
        raise ValueError("split must be validation or test")
    if isinstance(rows, (str, bytes, Mapping)):
        raise ValueError("rows must be an iterable of objects")
    try:
        iterator = iter(rows)
    except TypeError as exc:
        raise ValueError("rows must be an iterable of objects") from exc
    result, seen = [], set()
    for index, original in enumerate(iterator):
        if not isinstance(original, Mapping):
            raise ValueError(f"row {index} must be an object")
        row = dict(original)
        _finite_json(row, f"row {index}")
        required = ("id", "family_id", "mode", "answer", "prediction", "option_scores")
        missing = [field for field in required if field not in row]
        if missing:
            raise ValueError(f"row {index} missing {missing}")
        for field in ("id", "family_id", "mode"):
            _text(row[field], field)
        if row["id"] in seen:
            raise ValueError(f"duplicate id {row['id']!r}")
        seen.add(row["id"])
        if row["mode"] != f"{MODEL}-likelihood":
            raise ValueError("only selected qkvo-r8 likelihood rows are supported")
        if "split" in row and row["split"] != split:
            raise ValueError(f"row split must be {split}")
        for field in ("answer", "prediction"):
            if not isinstance(row[field], str) or row[field] not in OPTIONS:
                raise ValueError(f"{field} must be exactly A/B/C/D")
        scores = _scores(row["option_scores"])
        if row["prediction"] != max(OPTIONS, key=scores.__getitem__):
            raise ValueError("prediction disagrees with score argmax and A/B/C/D tie order")
        row["option_scores"] = scores
        if "correct" in row and (type(row["correct"]) is not bool or
                                    row["correct"] != (row["prediction"] == row["answer"])):
            raise ValueError("correct must agree with prediction and answer")
        if "topic" in row:
            _text(row["topic"], "topic")
        if "choices" in row:
            if not isinstance(row["choices"], Mapping) or set(row["choices"]) != set(OPTIONS):
                raise ValueError("choices must map exactly A/B/C/D to strings")
            for value in row["choices"].values():
                if not isinstance(value, str) or not value.strip():
                    raise ValueError("choices must contain nonempty strings")
        if "question" in row and (not isinstance(row["question"], str) or not row["question"].strip()):
            raise ValueError("question must be a nonempty string")
        if "latency_ms" in row and _number(row["latency_ms"], "latency_ms") < 0:
            raise ValueError("latency_ms must be nonnegative")
        for field in ("prompt_tokens", "token_count"):
            if field in row and (type(row[field]) is not int or row[field] < 0):
                raise ValueError(f"{field} must be a nonnegative integer")
        result.append(row)
    return sorted(result, key=lambda row: row["id"])


def load_rows(path: str | Path, *, split: str) -> list[dict[str, Any]]:
    return validate_rows(read_jsonl(path), split=split)


def _identity(identity: Any) -> dict[str, str]:
    if not isinstance(identity, Mapping) or identity.get("model") != MODEL:
        raise ValueError("model_identity.model must be qkvo-r8")
    result = {"model": MODEL}
    for key in ("base_sha256", "adapter_sha256", "adapter_metadata_sha256"):
        value = identity.get(key)
        if not isinstance(value, str) or len(value) != 64 or any(c not in "0123456789abcdef" for c in value):
            raise ValueError(f"{key} must be a lowercase SHA256 hex digest")
        result[key] = value
    dtype = identity.get("dtype")
    if dtype not in ("float32", "float16", "bfloat16"):
        raise ValueError("dtype must be float32, float16 or bfloat16")
    result["dtype"] = dtype
    return result


def _mean_nll(rows, temperature):
    if not rows:
        return None
    terms = []
    for row in rows:
        _, offsets, log_partition = _distribution(row["option_scores"], temperature)
        # Divide before summation to avoid overflowing a representable mean.
        terms.append(log_partition / len(rows) - offsets[row["answer"]] / len(rows))
    try:
        value = math.fsum(terms)
    except OverflowError as exc:
        raise ValueError("NLL is outside the finite float range") from exc
    if not math.isfinite(value):
        raise ValueError("NLL is outside the finite float range")
    return value


def _metrics(rows, temperature):
    bins = [[] for _ in range(10)]
    briers = []
    correct = 0
    for row in rows:
        p = _distribution(row["option_scores"], temperature)[0]
        confidence = max(p.values())
        hit = row["prediction"] == row["answer"]
        correct += hit
        bins[min(9, int(confidence * 10))].append((confidence, hit))
        briers.append(math.fsum((p[key] - int(row["answer"] == key)) ** 2 for key in OPTIONS))
    details = []
    for i, members in enumerate(bins):
        accuracy = sum(hit for _, hit in members) / len(members) if members else None
        confidence = math.fsum(p for p, _ in members) / len(members) if members else None
        details.append({"lower": i / 10, "upper": (i + 1) / 10,
                        "upper_inclusive": i == 9, "count": len(members),
                        "accuracy": accuracy, "mean_confidence": confidence})
    return {"count": len(rows), "correct_count": correct,
            "accuracy": correct / len(rows) if rows else None,
            "nll": _mean_nll(rows, temperature),
            "brier": math.fsum(briers) / len(rows) if rows else None,
            "ece": math.fsum(b["count"] / len(rows) * abs(b["accuracy"] - b["mean_confidence"])
                             for b in details if b["count"]) if rows else None,
            "ece_bins": details}


def _selective(rows, confidences, threshold):
    accepted = [row for row, confidence in zip(rows, confidences)
                if threshold is not None and confidence >= threshold]
    hits = sum(row["prediction"] == row["answer"] for row in accepted)
    families = len({row["family_id"] for row in accepted})
    return {"threshold": threshold, "accepted_count": len(accepted),
            "accepted_family_count": families, "correct_count": hits,
            "coverage": len(accepted) / len(rows) if rows else None,
            "accuracy": hits / len(accepted) if accepted else None,
            "risk": (len(accepted) - hits) / len(accepted) if accepted else None,
            "qualifies": families >= MIN_FAMILIES and hits * 5 >= len(accepted) * 4}


def fit_calibration(validation_rows: Iterable[Mapping[str, Any]], *,
                    model_identity: Mapping[str, str]) -> dict[str, Any]:
    """Fit solely on validation with 121 fixed log temperatures from 0.25 to 8.

    model_identity requires model, base_sha256, adapter_sha256 and dtype from
    historical validation prediction metadata, plus adapter_metadata_sha256
    for the archived loader sidecar. Minimize mean conditional NLL, breaking
    exact ties with the smaller temperature. Refusal candidates
    are 0, 1 and each distinct calibrated validation confidence. Maximize
    accepted rows subject to at least 8 accepted family groups and empirical
    accuracy >= 4/5, then choose the smaller threshold. Record all candidates
    and an explicit null candidate for refusing every row.
    """
    identity = _identity(model_identity)
    rows = validate_rows(validation_rows, split="validation")
    if not rows:
        raise ValueError("temperature fitting requires nonempty validation rows")
    grid = [{"temperature": t, "nll": _mean_nll(rows, t)} for t in TEMPERATURE_GRID]
    chosen = min(grid, key=lambda item: (item["nll"], item["temperature"]))
    temperature = chosen["temperature"]
    confidences = [max(probabilities(row["option_scores"], temperature).values()) for row in rows]
    thresholds = sorted({0.0, 1.0, *confidences})
    evaluated = [_selective(rows, confidences, t) for t in thresholds]
    eligible = [item for item in evaluated if item["qualifies"]]
    selected = (min(eligible, key=lambda item: (-item["accepted_count"], item["threshold"]))
                if eligible else _selective(rows, confidences, None))
    evaluated.append(_selective(rows, confidences, None))
    canonical = json.dumps(rows, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return {"schema_version": 1, **identity, "scope": SCOPE,
            "temperature": temperature, "threshold": selected["threshold"],
            "fit": {"split": "validation", "count": len(rows),
                    "family_count": len({row["family_id"] for row in rows}),
                    "ids": [row["id"] for row in rows],
                    "family_ids": sorted({row["family_id"] for row in rows}),
                    "validated_rows_sha256": hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
                    "objective": "minimum mean conditional NLL",
                    "tie_break": "smaller temperature",
                    "grid": {"spacing": "log", "minimum": 0.25, "maximum": 8.0, "points": 121},
                    "temperature_evaluations": grid},
            "refusal": {"selection_split": "validation", "confidence": "max conditional option probability",
                        "comparison": ">=", "minimum_families": MIN_FAMILIES,
                        "minimum_accuracy": MIN_ACCURACY,
                        "candidate_rule": "0, 1, sorted unique validation confidences, and null",
                        "tie_break": "maximum accepted rows then smaller threshold",
                        "selected_validation": selected, "threshold_evaluations": evaluated},
            "provenance": {"identity_origin": "historical validation prediction metadata and archived adapter.json sidecar, without model rerun"},
            "limitations": list(LIMITATIONS)}


@dataclass(frozen=True)
class CalibrationPolicy:
    """An inference-only policy. Callers verify model identity before use."""

    model: str
    base_sha256: str
    adapter_sha256: str
    adapter_metadata_sha256: str
    dtype: str
    temperature: float
    threshold: float | None
    scope: str = SCOPE

    def __post_init__(self):
        _identity({key: getattr(self, key) for key in ("model", "base_sha256", "adapter_sha256",
                                                    "adapter_metadata_sha256", "dtype")})
        _temperature(self.temperature)
        _threshold(self.threshold)
        if self.scope != SCOPE:
            raise ValueError("unsupported probability scope")

    def probabilities(self, option_scores: Mapping[str, float]) -> dict[str, float]:
        """Calibrate original four-option scores without accessing any labels."""
        return probabilities(option_scores, self.temperature)

    def should_answer(self, option_scores: Mapping[str, float]) -> bool:
        """Accept when max calibrated probability >= threshold, or refuse null."""
        p = self.probabilities(option_scores)
        return self.threshold is not None and max(p.values()) >= self.threshold


def _artifact(artifact: Any) -> CalibrationPolicy:
    if not isinstance(artifact, Mapping):
        raise ValueError("artifact must be an object")
    _finite_json(artifact, "artifact")
    if type(artifact.get("schema_version")) is not int or artifact["schema_version"] != 1:
        raise ValueError("unsupported calibration schema_version")
    identity = _identity(artifact)
    provenance = artifact.get("provenance", {})
    if isinstance(provenance, Mapping):
        inputs = provenance.get("input_sha256", {})
        sidecar = "experiments/local-3060-v1/training/qkvo-r8/adapter.json"
        if (isinstance(inputs, Mapping) and sidecar in inputs
                and inputs[sidecar] != identity["adapter_metadata_sha256"]):
            raise ValueError("adapter_metadata_sha256 disagrees with sidecar provenance")
    if artifact.get("scope") != SCOPE:
        raise ValueError("unsupported probability scope")
    temperature = _temperature(artifact.get("temperature"))
    if temperature not in TEMPERATURE_GRID:
        raise ValueError("artifact temperature must belong to the fixed grid")
    if "threshold" not in artifact:
        raise ValueError("artifact requires a threshold, including explicit null")
    threshold = _threshold(artifact["threshold"])
    fit, refusal = artifact.get("fit"), artifact.get("refusal")
    if not isinstance(fit, Mapping) or fit.get("split") != "validation":
        raise ValueError("artifact requires validation fitting metadata")
    for field, count in (("ids", "count"), ("family_ids", "family_count")):
        values = fit.get(field)
        if not isinstance(values, list) or not values:
            raise ValueError(f"fit.{field} must be nonempty")
        for value in values:
            _text(value, f"fit.{field}")
        if values != sorted(set(values)) or type(fit.get(count)) is not int or fit[count] != len(values):
            raise ValueError(f"fit.{field} must be sorted and unique with matching {count}")
    if fit["family_count"] > fit["count"]:
        raise ValueError("fit family_count cannot exceed count")
    if fit.get("grid") != {"spacing": "log", "minimum": 0.25, "maximum": 8.0, "points": 121}:
        raise ValueError("artifact fitting grid disagrees with the fixed grid")
    grid = fit.get("temperature_evaluations")
    if not isinstance(grid, list) or len(grid) != len(TEMPERATURE_GRID):
        raise ValueError("artifact requires all 121 temperature evaluations")
    for item, expected in zip(grid, TEMPERATURE_GRID):
        if (not isinstance(item, Mapping) or _temperature(item.get("temperature")) != expected
                or _number(item.get("nll"), "grid NLL") < 0):
            raise ValueError("invalid artifact temperature evaluation")
    if min(grid, key=lambda item: (item["nll"], item["temperature"]))["temperature"] != temperature:
        raise ValueError("artifact temperature disagrees with minimum validation NLL")
    if (not isinstance(refusal, Mapping) or refusal.get("selection_split") != "validation"
            or refusal.get("minimum_families") != MIN_FAMILIES
            or refusal.get("minimum_accuracy") != MIN_ACCURACY
            or refusal.get("comparison") != ">="):
        raise ValueError("artifact refusal requirements disagree with the fixed policy")
    candidates = refusal.get("threshold_evaluations")
    if not isinstance(candidates, list) or len(candidates) < 3:
        raise ValueError("artifact requires threshold evaluations")
    for item in candidates:
        _validate_selective(item, fit["count"], fit["family_count"])
    candidate_thresholds = [item["threshold"] for item in candidates]
    numeric = candidate_thresholds[:-1]
    if (candidate_thresholds[-1] is not None or any(t is None for t in numeric)
            or numeric != sorted(set(numeric)) or numeric[0] != 0.0 or numeric[-1] != 1.0):
        raise ValueError("artifact threshold candidates must be sorted and unique with 0, 1 and final null")
    if candidates[0]["accepted_count"] != fit["count"]:
        raise ValueError("threshold zero must cover all validation rows")
    for first, second in zip(candidates, candidates[1:]):
        for field in ("accepted_count", "accepted_family_count", "correct_count"):
            if second[field] > first[field]:
                raise ValueError("threshold evaluation counts must be nonincreasing")
    eligible = [item for item in candidates if item["qualifies"]]
    expected = (min(eligible, key=lambda item: (-item["accepted_count"], item["threshold"]))
                if eligible else candidates[-1])
    selected = refusal.get("selected_validation")
    if selected != expected or selected["threshold"] != threshold:
        raise ValueError("artifact selected threshold disagrees with maximum validation coverage")
    return CalibrationPolicy(**identity, temperature=temperature, threshold=threshold)


def _validate_selective(item, total, total_families):
    if not isinstance(item, Mapping) or "threshold" not in item:
        raise ValueError("invalid threshold evaluation")
    threshold = _threshold(item["threshold"])
    for key in ("accepted_count", "accepted_family_count", "correct_count"):
        if type(item.get(key)) is not int or item[key] < 0:
            raise ValueError("threshold evaluation counts must be nonnegative integers")
    accepted, families, correct = (item[key] for key in ("accepted_count", "accepted_family_count", "correct_count"))
    if not 0 <= correct <= accepted <= total or not 0 <= families <= min(accepted, total_families):
        raise ValueError("invalid threshold evaluation count bounds")
    if (accepted > 0 and families == 0) or (threshold is None and accepted != 0):
        raise ValueError("invalid threshold family count or null threshold coverage")
    rates = {"coverage": accepted / total,
             "accuracy": correct / accepted if accepted else None,
             "risk": (accepted - correct) / accepted if accepted else None}
    for key, expected in rates.items():
        if key not in item or (expected is None and item[key] is not None):
            raise ValueError("invalid threshold evaluation rates")
        if expected is not None and _number(item[key], key) != expected:
            raise ValueError("threshold evaluation rate disagrees with counts")
    qualifies = families >= MIN_FAMILIES and correct * 5 >= accepted * 4
    if type(item.get("qualifies")) is not bool or item["qualifies"] != qualifies:
        raise ValueError("threshold qualification disagrees with the fixed policy")


def load_calibration(path: str | Path) -> CalibrationPolicy:
    """Load strict schema-v1 JSON with all required model identity digests.

    This validates digest syntax and recorded sidecar provenance consistency.
    The service must compare the returned identity to its actual loaded base,
    adapter, adapter.json bytes, model name and dtype before using the policy.
    """
    return _artifact(read_json(path))


def evaluate_calibration(test_rows: Iterable[Mapping[str, Any]], artifact: Mapping[str, Any]) -> dict[str, Any]:
    """Report frozen-policy test metrics without fitting or label-based selection.

    NLL and Brier are row means, with Brier summed across all four classes.
    ECE has ten equal-width bins, left-inclusive and right-exclusive except
    the final bin includes 1. Empty bins have null means. Zero accepted rows
    have null selective accuracy and risk, and zero coverage for nonempty test.
    """
    policy = _artifact(artifact)
    rows = validate_rows(test_rows, split="test")
    for field, fit_field in (("id", "ids"), ("family_id", "family_ids")):
        overlap = set(artifact["fit"][fit_field]) & {row[field] for row in rows}
        if overlap:
            raise ValueError(f"validation/test {field} overlap {sorted(overlap)!r}")
    confidences = [max(policy.probabilities(row["option_scores"]).values()) for row in rows]
    decisions = [{"id": row["id"], "family_id": row["family_id"],
                  "prediction": row["prediction"], "confidence": confidence,
                  "probabilities": policy.probabilities(row["option_scores"]),
                  "should_answer": policy.should_answer(row["option_scores"])}
                 for row, confidence in zip(rows, confidences)]
    refusal = _selective(rows, confidences, policy.threshold)
    # Test labels describe performance only and never requalify the policy.
    refusal.pop("qualifies")
    return {**_identity(artifact), "split": "test", "scope": policy.scope,
            "temperature": policy.temperature, "threshold": policy.threshold,
            "count": len(rows), "family_count": len({row["family_id"] for row in rows}),
            "raw": _metrics(rows, 1.0), "calibrated": _metrics(rows, policy.temperature),
            "accuracy_unchanged": True,
            "refusal": refusal,
            "decisions": decisions, "limitations": list(LIMITATIONS)}
