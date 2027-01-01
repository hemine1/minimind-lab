"""Calibrate the previously selected qkvo-r8 and evaluate its frozen test rows.

Use Python's standard library with the following invocation.

    python scripts/evaluate_calibration.py --selected qkvo-r8

All input paths are fixed. Test labels are opened after the validation policy
is fitted and serialized. An explicitly supplied output directory can be
anywhere and must be empty. Existing files are never overwritten. No model
selection or model execution takes place here. The archived adapter.json is
bound by SHA256 and checked against the historical artifact and training
manifests before fitting. Selection, predictions and their metadata must also
match the archived manifest before use. Its config is part of the inherited
model identity.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from minimind_lab.calibration import (  # noqa: E402
    MODEL, OPTIONS, evaluate_calibration, fit_calibration,
    load_rows, read_json, read_jsonl,
)

OUTPUT_ROOT = ROOT / "experiments/optimization-v2/calibration"
HISTORY = ROOT / "experiments/local-3060-v1"


def _sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _key(path):
    return path.relative_to(ROOT).as_posix()


def _hashes(paths):
    return {_key(path): _sha256(path) for path in paths}


def _verify_dataset(rows, dataset_path, split):
    reference = read_jsonl(dataset_path)
    if not rows or not reference:
        raise ValueError(f"fixed {split} input must be nonempty")
    by_id = {}
    for row in reference:
        for field in ("id", "family_id", "topic"):
            value = row.get(field)
            if not isinstance(value, str) or not value or value.strip() != value:
                raise ValueError(f"invalid dataset {field}")
        if row["id"] in by_id:
            raise ValueError("duplicate dataset id")
        if row.get("split") != split or row.get("answer") not in OPTIONS:
            raise ValueError("invalid dataset split or answer")
        choices = row.get("choices")
        if not isinstance(choices, dict) or set(choices) != set(OPTIONS):
            raise ValueError("invalid dataset choices")
        if any(not isinstance(v, str) or not v.strip() for v in choices.values()):
            raise ValueError("invalid dataset choice text")
        by_id[row["id"]] = row
    if set(by_id) != {row["id"] for row in rows}:
        raise ValueError(f"prediction IDs disagree with fixed {split} dataset")
    for row in rows:
        for field in ("family_id", "topic", "answer", "question", "choices"):
            if row.get(field) != by_id[row["id"]].get(field):
                raise ValueError(f"prediction {row['id']} {field} disagrees with dataset")


def _metadata(path, dataset_path, split, *, adapter_metadata_sha256):
    metadata = read_json(path)
    if not isinstance(metadata, dict) or metadata.get("name") != MODEL or metadata.get("split") != split:
        raise ValueError("historical metadata must identify the selected model and split")
    if metadata.get("dataset_kind") != "group_heldout_main":
        raise ValueError("historical predictions must use the fixed main dataset")
    if metadata.get("data_sha256") != _sha256(dataset_path):
        raise ValueError("historical metadata data SHA256 disagrees with dataset")
    return {"model": metadata["name"],
            "adapter_metadata_sha256": adapter_metadata_sha256,
            **{key: metadata.get(key) for key in ("base_sha256", "adapter_sha256", "dtype")}}


def _verify_historical_inputs(historical_manifest_path, paths):
    historical = read_json(historical_manifest_path)
    if (not isinstance(historical, dict) or type(historical.get("schema_version")) is not int
            or historical["schema_version"] != 1 or not isinstance(historical.get("files"), dict)):
        raise ValueError("invalid historical artifact manifest")
    for source in paths:
        key = source.relative_to(HISTORY).as_posix()
        if historical["files"].get(key) != _sha256(source):
            raise ValueError(f"historical artifact manifest SHA256 disagrees with {key}")


def _verify_adapter_metadata(path, training_manifest_path, historical_manifest_path, identity):
    _verify_historical_inputs(historical_manifest_path, (path, training_manifest_path))
    sidecar, training = read_json(path), read_json(training_manifest_path)
    if not isinstance(sidecar, dict) or not isinstance(training, dict):
        raise ValueError("adapter sidecar and training manifest must be objects")
    if (type(training.get("schema_version")) is not int
            or training["schema_version"] != 1):
        raise ValueError("invalid historical training manifest")
    for field in ("base_sha256", "adapter_sha256"):
        if sidecar.get(field) != identity[field]:
            raise ValueError(f"adapter sidecar {field} disagrees with historical predictions")
    if training.get("base_sha256") != identity["base_sha256"]:
        raise ValueError("training manifest base_sha256 disagrees with historical predictions")
    config = sidecar.get("config")
    if (not isinstance(config, dict) or config != training.get("config")
            or config.get("name") != MODEL or config.get("dtype") != identity["dtype"]):
        raise ValueError("adapter sidecar config disagrees with historical training manifest or predictions")
    if sidecar.get("targets") != training.get("target_modules"):
        raise ValueError("adapter sidecar targets disagree with historical training manifest")
    if _sha256(path) != identity["adapter_metadata_sha256"]:
        raise ValueError("adapter_metadata_sha256 disagrees with archived sidecar")


def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"


def _display(value):
    return "null" if value is None else f"{value:.9f}"


def _markdown(report, artifact):
    raw, calibrated, refusal = report["raw"], report["calibrated"], report["refusal"]
    lines = [
        "# qkvo-r8 验证集校准与固定拒答策略实测", "",
        f"测试集共 {report['count']} 条记录、{report['family_count']} 个 family。温度为 {artifact['temperature']:.12g}。", "",
        "| 测试集指标 | 原始 T=1 | 校准后 |",
        "| --- | --- | --- |",
    ]
    for label, field in (("NLL", "nll"), ("Brier 四类总和", "brier"),
                         ("10 等宽 bin ECE", "ece"), ("Accuracy", "accuracy")):
        lines.append(f"| {label} | {_display(raw[field])} | {_display(calibrated[field])} |")
    lines += [
        "",
        "概率仅在四个给定选项内归一化，并非完整词表输出概率。正温度保持原始 argmax，准确率不变。",
        "NLL 使用稳定 log-sum-exp。Brier 对四类求和后按样本平均。ECE 的十个等宽区间左闭右开，最后一个区间包含 1。",
        "",
        f"拒答阈值为 {_display(artifact['threshold'])}，测试覆盖率为 {_display(refusal['coverage'])}，接受 {refusal['accepted_count']} 条、{refusal['accepted_family_count']} 个 family。",
        f"接受部分准确率为 {_display(refusal['accuracy'])}，经验风险为 {_display(refusal['risk'])}。没有接受样本时，这两个值为 null。",
        "threshold 为 null 时全部拒答。阈值仅由 validation 决定，测试标签用于冻结后的指标报告。",
        "",
        "温度只使用历史 validation/qkvo-r8-likelihood.jsonl，从 0.25 到 8 的固定 121 点对数网格中选择最小 NLL，精确相等时选较小温度。",
        "拒答候选为 0、1 和不同的校准后验证集置信度，另记录 null 全拒答项。接受条件为最大选项概率大于等于阈值。",
        "仅接受覆盖至少 8 个不同 family 且样本加权经验准确率至少 0.8 的候选，在其中选择最高覆盖率，再以较小阈值打破并列。",
        "",
        "validation 与 test 的 ID 和 family 均隔离。同一 family 的变体相关，不同 family 的独立性也未经证明。",
        "validation 已用于模型选择，再用于校准与阈值选择存在自适应，经验条件不能保证总体风险或上线风险。",
        "本轮沿用既有 qkvo-r8 预测，没有根据 test 挑选模型或重新运行模型。artifact 的 base、adapter SHA256 和 dtype 承接历史预测 metadata 身份。",
        "必需身份字段 adapter_metadata_sha256 绑定历史 training/qkvo-r8/adapter.json 的完整字节，包括 loader 使用的 config.alpha。它不代表重新运行预测。",
        "拟合前核对 sidecar 和训练 manifest 的 SHA256 与历史 artifact-manifest.json 一致，并核对 base、adapter SHA256、完整 config 与目标模块。",
        f"adapter_metadata_sha256 为 `{artifact['adapter_metadata_sha256']}`。",
        "",
        "## 服务 API", "", "```python",
        "from minimind_lab.calibration import load_calibration",
        "policy = load_calibration(\"experiments/optimization-v2/calibration/calibration.json\")",
        "# Verify model, base_sha256, adapter_sha256, adapter_metadata_sha256 and dtype.",
        "# Hash the exact adapter.json bytes consumed by the serving loader.",
        "p = policy.probabilities(option_scores)",
        "accepted = policy.should_answer(option_scores)", "```", "",
        "两种方法均传入原始 A/B/C/D scores，不接收 answer。policy 暴露 model、base_sha256、adapter_sha256、adapter_metadata_sha256、dtype、scope、temperature 与 threshold。",
        "calibration.json 只承载 validation 拟合与来源。report.json 保存冻结后的测试指标、每条无标签决策及全部输入和源码 SHA256。",
        "", "## 验证集每阈值评估", "",
        "| Threshold | Accepted | Families | Coverage | Accuracy | Qualifies |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for item in artifact["refusal"]["threshold_evaluations"]:
        lines.append(f"| {_display(item['threshold'])} | {item['accepted_count']} | {item['accepted_family_count']} | {_display(item['coverage'])} | {_display(item['accuracy'])} | {item['qualifies']} |")
    lines += ["", "所有源文件、输入预测、原始 dataset、metadata 和模型选择记录均记录 SHA256，详见 JSON provenance。", ""]
    return "\n".join(lines)


def run_evaluation(output: Path) -> dict:
    output = Path(output).resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError("output directory must be empty and existing files will not be overwritten")
    destinations = [output / name for name in ("calibration.json", "report.json", "report.md")]
    selection_path = HISTORY / "selection.json"
    val_path = HISTORY / "validation/qkvo-r8-likelihood.jsonl"
    val_meta = HISTORY / "validation/qkvo-r8-metadata.json"
    val_data = ROOT / "data/validation.jsonl"
    adapter_meta = HISTORY / "training/qkvo-r8/adapter.json"
    training_manifest = HISTORY / "training/qkvo-r8/manifest.json"
    historical_manifest = HISTORY / "artifact-manifest.json"
    sources = [ROOT / path for path in ("minimind_lab/calibration.py",
                                      "scripts/evaluate_calibration.py", "tests/test_calibration.py")]
    val_inputs = [selection_path, val_path, val_meta, val_data,
                  adapter_meta, training_manifest, historical_manifest]
    before_fit = _hashes(val_inputs + sources)
    _verify_historical_inputs(historical_manifest, (selection_path, val_path, val_meta))
    selection = read_json(selection_path)
    if (not isinstance(selection, dict) or selection.get("selected") != MODEL
            or selection.get("test_used_for_selection") is not False):
        raise ValueError("historical selection must fix qkvo-r8 without test selection")
    validation = load_rows(val_path, split="validation")
    _verify_dataset(validation, val_data, "validation")
    identity = _metadata(val_meta, val_data, "validation",
                         adapter_metadata_sha256=before_fit[_key(adapter_meta)])
    _verify_adapter_metadata(adapter_meta, training_manifest, historical_manifest, identity)
    if selection.get("candidates", {}).get(MODEL, {}).get("adapter_sha256") != identity["adapter_sha256"]:
        raise ValueError("selected adapter SHA256 disagrees with historical predictions")
    artifact = fit_calibration(validation, model_identity=identity)
    artifact["provenance"].update({
        "input_sha256": _hashes(val_inputs), "source_sha256": _hashes(sources),
        "test_labels_used": False, "fresh_model_execution": False,
    })
    frozen_artifact = _json(artifact)
    # The test split is opened only after the complete policy has been frozen.
    test_path = HISTORY / "test/qkvo-r8-likelihood.jsonl"
    test_meta = HISTORY / "test/qkvo-r8-metadata.json"
    test_data = ROOT / "data/test.jsonl"
    test_inputs = [test_path, test_meta, test_data]
    before_test = _hashes(test_inputs)
    _verify_historical_inputs(historical_manifest, (test_path, test_meta))
    if selection.get("test_sha256") != _sha256(test_data):
        raise ValueError("test dataset SHA256 disagrees with historical selection")
    if _metadata(test_meta, test_data, "test",
                 adapter_metadata_sha256=identity["adapter_metadata_sha256"]) != identity:
        raise ValueError("validation and test prediction model identities disagree")
    test = load_rows(test_path, split="test")
    _verify_dataset(test, test_data, "test")
    report = evaluate_calibration(test, artifact)
    if _json(artifact) != frozen_artifact:
        raise RuntimeError("evaluation modified the frozen calibration artifact")
    if _hashes(val_inputs + sources) != before_fit or _hashes(test_inputs) != before_test:
        raise RuntimeError("source or historical data changed during evaluation")
    report["validation"] = {"count": artifact["fit"]["count"],
                             "family_count": artifact["fit"]["family_count"],
                             "refusal": artifact["refusal"]["selected_validation"]}
    report["provenance"] = {"input_sha256": _hashes(val_inputs + test_inputs),
                            "source_sha256": _hashes(sources),
                            "artifact_sha256": hashlib.sha256(frozen_artifact.encode("utf-8")).hexdigest(),
                            "selected_before_test": MODEL, "test_used_for_selection": False,
                            "fresh_model_execution": False}
    contents = [frozen_artifact, _json(report), _markdown(report, artifact)]
    output.mkdir(parents=True, exist_ok=True)
    for path, content in zip(destinations, contents):
        with path.open("x", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selected", choices=[MODEL], default=MODEL)
    parser.add_argument("--output", type=Path, default=OUTPUT_ROOT)
    args = parser.parse_args(argv)
    report = run_evaluation(args.output)
    print(_json({key: report[key] for key in ("model", "temperature", "threshold", "count", "family_count")}).rstrip())
    print("Frozen test metrics")
    for field in ("nll", "brier", "ece", "accuracy"):
        print(f"{field} raw={_display(report['raw'][field])} calibrated={_display(report['calibrated'][field])}")
    print(f"coverage={_display(report['refusal']['coverage'])} selective_accuracy={_display(report['refusal']['accuracy'])}")


if __name__ == "__main__":
    main()
