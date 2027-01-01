"""Publish measured text evidence, charts, and a Chinese results chapter."""
from __future__ import annotations

import argparse
from html import escape
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from minimind_lab.metrics import compare, summarize
from minimind_lab.report import load_experiments, write_report
from minimind_lab.runtime import sha256, write_json

NAMES = ("qo-r4", "qo-r8", "qkvo-r8")


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def percentage(number):
    return f"{number * 100:.2f}%"


def interval(pair):
    return f"[{percentage(pair[0])}, {percentage(pair[1])}]"


def chart(summaries, target):
    names = ["base-likelihood", *(name + "-likelihood" for name in NAMES)]
    width, height, left, plot_width = 960, 380, 200, 670
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Main test accuracy with family bootstrap intervals">',
             '<rect width="960" height="380" fill="#fff"/>',
             '<g font-family="Microsoft YaHei,Arial,sans-serif" fill="#15243a">',
             '<text x="28" y="38" font-size="23" font-weight="700">主测试集选项排序准确率</text>',
             '<text x="28" y="66" font-size="13" fill="#526278">72 rows / 24 scenario groups · family bootstrap 95% intervals · single training seed</text>']
    for tick in range(0, 101, 25):
        x = left + plot_width * tick / 100
        parts.append(f'<path d="M{x} 90V308" stroke="#e2e8f0"/><text x="{x}" y="335" text-anchor="middle" font-size="13">{tick}%</text>')
    chance = left + plot_width * 0.25
    parts.append(f'<path d="M{chance} 90V308" stroke="#a87925" stroke-dasharray="4 4"/>')
    for index, name in enumerate(names):
        value = summaries[name]
        y = 116 + index * 57
        x = left + plot_width * value["accuracy"]
        low, high = [left + plot_width * v for v in value["accuracy_ci95"]]
        color = "#40516b" if index == 0 else "#2455df"
        label = name.removesuffix("-likelihood")
        parts.extend([f'<text x="178" y="{y+5}" text-anchor="end" font-size="16">{escape(label)}</text>',
                      f'<path d="M{low} {y}H{high}M{low} {y-7}V{y+7}M{high} {y-7}V{y+7}" stroke="{color}" stroke-width="2"/>',
                      f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>',
                      f'<text x="895" y="{y+5}" font-size="14">{percentage(value["accuracy"])}</text>'])
    parts.append('<text x="28" y="367" font-size="12" fill="#526278">Intervals describe resampling these scenario groups, with shared concepts and synthetic-data limitations.</text></g></svg>')
    target.write_text("".join(parts) + "\n", encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", default=str(ROOT / "runs" / "main"))
    parser.add_argument("--output", default=str(ROOT / "experiments" / "local-3060-v1"))
    args = parser.parse_args()
    run, output = Path(args.run), Path(args.output)
    decision = read(run / "selection.json")
    output.mkdir(parents=True, exist_ok=True)
    records, histories = {}, {}
    for name in NAMES:
        if not read(run / name / "status.json")["complete"]:
            raise ValueError(f"Incomplete training run {name}")
        target = output / "training" / name
        target.mkdir(parents=True, exist_ok=True)
        for filename in ("manifest.json", "history.json", "adapter.json", "status.json"):
            shutil.copyfile(run / name / filename, target / filename)
        records[name] = read(target / "manifest.json")
        histories[name] = read(target / "history.json")
    shutil.copyfile(run / "selection.json", output / "selection.json")
    execution = read(run / "execution.json") if (run / "execution.json").exists() else {}
    if execution:
        shutil.copyfile(run / "execution.json", output / "execution.json")
    test_rows = []
    for split in ("validation", "test"):
        target = output / split
        target.mkdir(exist_ok=True)
        for path in sorted((run / split).glob("*.json*")):
            shutil.copyfile(path, target / path.name)
        rows = load_experiments(sorted(target.glob("*.jsonl")))
        write_report(rows, output / f"{split}-report", csv_export=True)
        if split == "test":
            test_rows = rows
    groups = {}
    for row in test_rows:
        groups.setdefault(row["mode"], []).append(row)
    summaries = {mode: summarize(rows) for mode, rows in groups.items()}
    chart(summaries, output / "accuracy.svg")
    selected = decision["selected"]
    base = groups["base-likelihood"]
    chosen = groups[selected + "-likelihood"]
    difference = compare(base, chosen)
    results = ["# 实际实验结果与结论",
        "本章根据已保存的原始运行记录自动生成。所有训练与评测在本机执行，原 E 盘项目仅作只读来源，原有实验产物予以保留。主任务是小规模合成中文计算机系统单选题，结论只适用于本次配置和数据。",
        "## 实验身份",
        f"基座含 63,912,192 个参数。验证集 answer+EOS token NLL 在训练后、最终测试前选出 `{selected}`。选择记录见 [selection.json](../experiments/local-3060-v1/selection.json)。三组候选均从同一基座独立训练三轮，每组 63 次优化器更新、1,008 个监督 token，训练种子均为 42。",
        "数据共 288 行，训练/验证/测试分别为 168/48/72 行，对应 56/16/24 个命名场景族。每族三个变体存在相关性，相同基础算法仍可能跨集合。二次 AI 审题修订发生在任何正式训练前，详见 [处理记录](audits/data-review-resolution.md)。",
        "## 训练与资源",
        "| 配置 | 可训练参数 | 占总参数比例 | 最佳验证 NLL | 选中 epoch | 已记录训练验证秒数 | 峰值 allocated MiB | 峰值 reserved MiB |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for name in NAMES:
        manifest = records[name]
        adapter = read(output / "training" / name / "adapter.json")
        history = histories[name]
        # Invocation boundaries are recorded explicitly, not inferred from timing.
        boundaries = execution.get("training_invocation_end_epochs", {}).get(name, [len(history)])
        elapsed = sum(history[epoch - 1]["elapsed_seconds_this_invocation"] for epoch in boundaries)
        results.append(f"| {name} | {manifest['trainable_parameters']:,} | {percentage(manifest['trainable_parameters']/manifest['total_parameters'])} | {adapter['validation_nll']:.6f} | {adapter['epoch']} | {elapsed:.2f} | {max(h['peak_allocated_bytes'] for h in history)/2**20:.2f} | {max(h['peak_reserved_bytes'] for h in history)/2**20:.2f} |")
    results += ["已记录秒数覆盖训练循环与验证，不包含进程启动、依赖导入和模型加载。qo-r4 在第一轮后主动停止，再以相同配置恢复完成，计时分段重置。CPU 小模型测试还验证了带 dropout 和不足累积窗口时恢复与连续训练的 adapter 张量逐位一致。真实 GPU 恢复只核验成功继续及产物身份，没有另跑连续 GPU 对照来证明逐位一致。显存统计由 PyTorch 给出，排除桌面、驱动和其他进程。",
        "## 主测试结果",
        "![主测试准确率和场景族重采样区间](../experiments/local-3060-v1/accuracy.svg)",
        "| 模式 | 评分方法 | 正确率 | 95% 题族 bootstrap 区间 | 无效输出率 |",
        "| --- | --- | ---: | --- | ---: |"]
    for name in ("base", *NAMES):
        for method in ("likelihood", "generation"):
            value = summaries[name + "-" + method]
            results.append(f"| {name} | {method} | {percentage(value['accuracy'])} | {interval(value['accuracy_ci95'])} | {percentage(value['invalid_rate'])} |")
    delta_ci = difference["delta_ci95"]
    delta = difference["accuracy_delta"] * 100
    results += [f"预先选中的 `{selected}` 对基座的选项排序准确率差为 {delta:+.2f} 个百分点，配对题族 bootstrap 差值区间为 [{delta_ci[0]*100:+.2f}, {delta_ci[1]*100:+.2f}] 个百分点。区间采用固定种子 42 的 5,000 次整族重采样。",
        "四选一均匀随机期望为 25%。测试集四个答案各有 18 条，固定猜任一字母的准确率也为 25%。这两条是任务参考线，没有把随机采样当成额外实测模型。",
        "A/B/C/D 排序只比较候选字母的单 token 条件对数概率。generation 使用独立贪心生成、最多六个新 token，解析器只接受单字母及一个可选句末标点，其余输出全部计为无效且保留在分母。生成 token 数包含 EOS。候选归一化分数没有经过正确概率校准。",
        "## 结果解释"]
    if delta > 0:
        results.append("主候选在本次合成测试上的描述性正确率高于基座。小规模单种子结果不能建立稳定泛化优势，区间和全部退化样例需要一起阅读。")
    elif delta < 0:
        results.append("主候选在本次选项排序测试上低于基座。验证 NLL 的下降没有转化为这组测试的知识选择提升，项目保留这一负结果，不将更低 loss 或更好格式解释为通用能力增强。")
    else:
        results.append("主候选与基座在本次选项排序准确率上相同。更低验证 NLL 没有产生这组测试上的准确率增益。")
    results += ["qo-r4 与 qo-r8 固定目标层，比较 rank。qo-r8 与 qkvo-r8 同时改变目标层范围和可训练参数量，因此不能把差异全部归因于增加 k/v。三组都只有一个训练种子，没有估计训练随机性。",
        "场景族重采样不能消除更高层共享概念的相关性，当前区间可能偏窄。数据由 AI 编写并经第二次 AI 内容审阅，尚未获得独立人类专家全面复核。基座预训练污染、干扰项易度及文本线索均无法排除。",
        "## 固定规则错误分析",
        "以下先按 id 排序，再分别取改进、退化和共同错误中的前两个样本，空类别如实保留。该规则不挑选最有利案例。全部题目与原始输出见 [离线报告](../experiments/local-3060-v1/test-report/index.html)。",
        "| 类别 | ID | 参考 | 基座预测 | 主候选预测 | 题干 |",
        "| --- | --- | --- | --- | --- | --- |"]
    paired = [(a, {r["id"]: r for r in chosen}[a["id"]]) for a in sorted(base, key=lambda row: row["id"])]
    for label, condition in (("改进", lambda a,b: a["prediction"] != a["answer"] and b["prediction"] == b["answer"]),
                             ("退化", lambda a,b: a["prediction"] == a["answer"] and b["prediction"] != b["answer"]),
                             ("共同错误", lambda a,b: a["prediction"] != a["answer"] and b["prediction"] != b["answer"])):
        examples = [(a,b) for a,b in paired if condition(a,b)][:2]
        if not examples:
            results.append(f"| {label} | 无符合样本 | — | — | — | — |")
        for a,b in examples:
            question = a["question"].replace("|", "/").replace("\n", " ")
            results.append(f"| {label} | {a['id']} | {a['answer']} | {a['prediction']} | {b['prediction']} | {question} |")
    challenge = run / "challenge"
    if challenge.exists():
        target = output / "challenge"
        target.mkdir(exist_ok=True)
        for path in challenge.glob("*.json*"):
            shutil.copyfile(path, target / path.name)
        rows = load_experiments(sorted(target.glob("*.jsonl")))
        report = write_report(rows, output / "challenge-report", csv_export=True)
        results += ["## 独立页面置换挑战",
            "探索性挑战含 120 题、60 个场景族，仅用于冻结模型后的压力测试。它没有参与训练、prompt 调整或 checkpoint 选择。精确算法与独立朴素实现对 10,000 个随机引用串完成 20,000 次完整轨迹一致检查，并验证 70,000 次 LRU 页框单调性比较。精确求解器构建参考答案，不属于模型能力。",
            "| 模式 | 正确率 | 95% 题族区间 |", "| --- | ---: | --- |"]
        for mode, value in report["summaries"].items():
            results.append(f"| {mode} | {percentage(value['accuracy'])} | {interval(value['accuracy_ci95'])} |")
        results += ["[挑战原始轨迹](../challenges/paging/solutions.jsonl)与[挑战报告](../experiments/local-3060-v1/challenge-report/index.html)完整保留。数字轨迹题是额外分布变化，这一结果不能用于重选主模型。"]
    results += ["## 复现与未覆盖范围",
        "运行 README 中的完整实验命令可在新目录重跑。预测文件和训练记录可在没有 GPU 的环境重新生成统计报告，精确哈希见发布快照的 artifact-manifest.json。机器负载未隔离，跨硬件不保证逐位一致。",
        "本轮没有完整从零预训练，没有生产并发服务、真实考试数据、人类盲评、多训练种子、Linux GPU 验证或已执行的云端 CI 结果。模型权重和 adapter 位于本机 runs 中，没有纳入源码 Git 提交。"]
    text, previous_table = "", False
    for part in results:
        is_table = part.startswith("|")
        text += ("\n" if is_table and previous_table else "\n\n") + part
        previous_table = is_table
    (ROOT / "docs" / "06-results.md").write_text(text.lstrip() + "\n", encoding="utf-8", newline="\n")
    for path in output.rglob("*"):
        if path.is_file():
            path.write_bytes(path.read_bytes().replace(b"\r\n", b"\n"))
    artifacts = {str(p.relative_to(output)).replace("\\", "/"): sha256(p) for p in sorted(output.rglob("*")) if p.is_file() and p.name != "artifact-manifest.json"}
    write_json(output / "artifact-manifest.json", {"schema_version": 1, "files": artifacts,
               "normalization": "Text CRLF normalized to LF, measurement values retained",
               "binary_weights_included": False, "selection_uses_test": False})
    print(json.dumps({"selected": selected, "artifacts": len(artifacts), "output": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
