# MiniMind-CSLab 开发流程与复现记录

本文记录已执行的开发、审阅、训练、恢复与评测过程。阶段状态以实际产物为依据，保留失败尝试和证据适用范围。三配置训练与四模式主测试已完成，结果见[实验结果](06-results.md)。161/161 项最终测试通过，53 个发布文件摘要校验、三份报告再生成和网页真实推理已完成，最终交付范围见[验收记录](07-acceptance.md)。

## 1. 实施方式与资源边界

本项目在已有 MiniMind 模型与 full SFT 权重上协调实现数据、LoRA、训练、评测、报告和本地演示。模型架构与 tokenizer 保留上游归属，数据由 AI 编写并经二次 AI 审阅，个人使用项目材料时需说明 AI 辅助和可解释范围。

本轮 GPU 实验在本地 Windows 与 RTX 3060 Laptop GPU 上串行执行。CPU 小模型测试用于数值和状态验证，真实 GPU 实验用于训练与模型评测，两类证据分别登记。训练、数据、运行时与评测源码的冻结摘要保存在 manifest 和 metadata 中，发布快照保留了对应的训练记录和逐题预测。

## 2. 阶段 0 至 8 的实际进度

| 阶段 | 已执行工作 | 退出证据 | 状态 |
| --- | --- | --- | --- |
| P0 明确范围 | 固定中文四选一任务、三候选、选择指标、test 隔离与归属 | [项目约定](../CONTRACT.md)、[实验协议](03-experiment-protocol.md)、[配置](../configs/qkvo-r8.json) | 已完成 |
| P1 固定资源 | 严格加载本地基座，保存环境、代码、tokenizer 与权重摘要 | [训练 manifest](../experiments/local-3060-v1/training/qkvo-r8/manifest.json) | 已完成 |
| P2 构建数据 | 生成 288 行、96 场景族，三处 AI 审阅修订后重建，完成结构审计 | [数据清单](../data/manifest.json)、[审计日志](../experiments/acceptance/data-audit.json)、[修订记录](audits/data-review-resolution.md) | 已完成本轮构建与 AI 审阅，尚无人工完整验证 |
| P3 验证模块 | 完成 LoRA、监督、累积、恢复、统计、报告与 HTTP 测试，并修复验收回归问题 | [161 项最终测试日志](../experiments/acceptance/unit-tests.txt)、[9 项验收回归](audits/integration-review.md) | 已完成 |
| P4 短训练闭环 | 真实训练函数在 tiny CPU 模型上训练、保存、重载、恢复，校验 dropout 和尾窗口 | [恢复测试](../tests/test_training_resume.py)、[验收回归](../tests/test_acceptance_regressions.py)、[最终通过日志](../experiments/acceptance/unit-tests.txt) | 已完成 CPU 测试条件下的验证 |
| P5 正式训练 | qo-r4、qo-r8、qkvo-r8 均完成 3 epochs、63 更新，qo-r4 首轮停止后续训两轮 | [执行记录](../experiments/local-3060-v1/execution.json)、[qo-r4](../experiments/local-3060-v1/training/qo-r4/status.json)、[qo-r8](../experiments/local-3060-v1/training/qo-r8/status.json)、[qkvo-r8](../experiments/local-3060-v1/training/qkvo-r8/status.json) | 已完成 |
| P6 验证与锁定 | 按各配置最佳 epoch NLL 选出 qkvo-r8，再完成 validation likelihood | [selection.json](../experiments/local-3060-v1/selection.json)、[验证报告](../experiments/local-3060-v1/validation-report/summary.json) | 已完成，选择先于 test |
| P7 最终主测试 | 四模式 likelihood 与最多 6 token greedy，全量逐题与配对报告 | [测试汇总](../experiments/local-3060-v1/test-report/summary.json)、[HTML](../experiments/local-3060-v1/test-report/index.html) | 已完成，另有探索性分页挑战 |
| P8 交付复核 | 核对文档与原始产物，通过 161 项最终测试、53 个发布摘要校验、三份报告再生成和网页真实推理验收 | [最终测试](../experiments/acceptance/unit-tests.txt)、[发布核验](../experiments/acceptance/release-verification.json)、[网页验收](07-acceptance.md) | 已完成本表列出的复核，独立源码快照与版本控制收尾见 07 原始记录 |

原先的 60 项、107 项测试属于较早开发快照。141 项为中间通过快照，加入 2 项演示、6 项手册和 12 项发布一致性测试后的最终通过数为 161，以[最终日志](../experiments/acceptance/unit-tests.txt)为准，不能将不同快照的数量累加。

## 3. 数据修订与冻结

主数据为 8 主题、每主题 12 个命名场景族、每族 3 个变体。固定 seed 42，在主题内按 `42:split:{family_id}` 的 SHA256 排序划分，实际为 train 168 行/56 族、validation 48 行/16 族、test 72 行/24 族，三个集合的答案位置各自全局均衡。

正式训练、验证选型和模型测试预测前，二次 AI 内容审阅促成三处修订。信号量题补充初始连接空闲与容量条件，进程题使用 `waitpid` 指定等待对象，内部碎片题明确页边界。修订没有参考模型输出，派生数据与摘要随之重建，见[处理记录](audits/data-review-resolution.md)。最终题族目录摘要以 `e59773bc` 开头，完整值与派生文件摘要见[数据清单](../data/manifest.json)。

自动审计无错误和警告。集成审阅记录了临时目录两次重建字节一致、全部 288 行修改答案与审阅字段不影响提示词，以及只监督答案和 EOS 的检查，见[审阅记录](audits/integration-review.md)。这些检查不等于人类知识验证。不同 family ID 仍共享 FIFO、AMAT 等算法，96 个场景族不能解释为 96 个独立算法族。

## 4. 已验证的关键行为

### 4.1 监督与梯度累积

`encode_example` 保持输入与 labels 位置一致，prompt 和 padding labels 为 `-100`，答案与 EOS 有效。loss 路径只进行一次 causal shift。超长样本报错，正式训练最长完整输入为 207 tokens，小于 384 上限。

`token_loss` 返回有效 token 的 NLL 总和与数量。累积窗口汇总 loss 和，再以窗口总有效 token 数归一化梯度，随后裁剪并更新。尾窗口不足完整累积步数时仍按实际监督 token 数归一化。验收回归另比较了不同有效 token 数样本在 batch 1、2 下的 validation NLL，并验证冻结基座不变而 adapter B 更新。

### 4.2 LoRA 与状态身份

测试覆盖零初始化等价、A/B 可训练、基座冻结、矩形 k/v、目标覆盖、导出重载、键名形状和有限值检查、合并及重复操作约束。正式清单的实际参数量为 qo-r4 的 98,304、qo-r8 的 196,608、qkvo-r8 的 344,064，与结构推导一致。

[九项 CPU 验收回归](audits/integration-review.md)验证已修复的问题，包括未完成候选进入选型、旧预测存在时覆盖选择、接入其他运行的 checkpoint、已完成恢复掩盖损坏 adapter，以及评测接受冲突的 adapter/run 元数据。测试还验证配置、基座、各 split、状态与摘要不一致时拒绝继续。

### 4.3 CPU 恢复与真实 GPU 续训

恢复状态覆盖 adapter、优化器、scaler、epoch、global step、最佳验证值与 Python/Torch/CUDA RNG，并核对配置、数据、基座和训练源码身份。支持边界为完整 epoch。没有承诺任意 micro-batch 中断的精确恢复，也没有注入多文件 checkpoint 发布中途的进程终止。

CPU tiny model 使用 dropout 0.15、累积窗口 3、末窗口只有 2 个 micro-batch，真实训练函数的中断恢复与不中断结果得到 adapter 逐位一致，见[恢复测试](../tests/test_training_resume.py)与[通过日志](../experiments/acceptance/unit-tests.txt)。

正式配置 dropout 为 0。qo-r4 在真实 GPU 上用 `--stop-after-epoch 1` 停止，再用 `--resume` 完成第 2、3 轮，总更新为 63。证据为`runs/main/qo-r4-first.log`、`runs/main/qo-r4-resume.log`、[history](../experiments/local-3060-v1/training/qo-r4/history.json)与[执行说明](../experiments/local-3060-v1/execution.json)。没有开展 GPU 不中断对照，不能将 CPU 逐位等价扩展为 GPU 逐位等价结论。

### 4.4 指标、报告与 HTTP

指标测试覆盖总体与主题宏平均、非法输出、空输入、单题族区间、配对缺失与重复、答案或族映射冲突。报告对外部文本进行 HTML 转义，分模式汇总，全量保留退化与共同错误。

早期全量运行受沙箱 localhost 限制，HTTP 连接失败，见`runs/main/preflight-tests-final.log`。在允许 loopback 的执行环境重跑后，完整 141 项在 24.749 秒内通过，见`runs/main/all-tests-with-loopback.log`。HTTP 自动测试确实建立本地连接，模型加载和预测使用替身。真实 GPU 离线训练与评测另由 manifest、history、metadata 和逐题文件证明。

随后新增 2 项演示、6 项手册与 12 项发布一致性测试，最终 161/161 项在 57.903 秒内通过，见[最终测试日志](../experiments/acceptance/unit-tests.txt)。[发布核验](../experiments/acceptance/release-verification.json)确认 53 个文件摘要一致，validation、test、challenge 三份报告可完整再生成。离线核验没有重跑 GPU 训练或检查发布中未携带的权重二进制实体。

网页真实 base 与 qkvo-r8 推理另已验收。`scheduling.006.v1` 两者均选择 D，参考答案为 A，基座六 token 原文格式非法，adapter 的 D 格式有效但答案错误。页面保留这一失败案例，见[网页验收与截图](07-acceptance.md)。该单题操作不追加到主测试，也不改变选型。

## 5. 已执行的实验顺序与结果

1. 核对环境、基座、tokenizer、源码和数据摘要，完成数据修订与自动审计。
2. 完成 CPU 数值、恢复和验收回归，解决 HTTP 执行环境限制并取得 141 项全量通过。
3. 串行完成 qo-r4 的首轮与恢复，以及 qo-r8、qkvo-r8 的三轮训练。各配置均为 seed 42、batch 1、累积 8、学习率峰值 `3e-4`、max length 384、bf16、dropout 0。
4. 各配置按最低 validation answer+EOS token NLL 保存最佳 epoch，三者均为第 3 轮。NLL 依次为 0.7268158582、0.7233314048、0.7114215270。
5. 在 test 前保存[选择记录](../experiments/local-3060-v1/selection.json)，主候选锁定为 qkvo-r8，随后单独评测 validation likelihood。
6. 完成四模式 test likelihood 和 greedy 最多 6 token，生成[完整报告](../experiments/local-3060-v1/test-report/index.html)。
7. 另对 120 行/60 族的 test-only 分页挑战评估基座、主候选和参考求解器，未用于训练、调参或回选。
8. 依据原始证据更新结果、过程与演示材料，完成 161 项最终测试、53 个发布摘要校验、三份报告再生成和真实网页推理验收，统一链接到[验收记录](07-acceptance.md)。

主测试 likelihood 为 base 17/72、qo-r4 18/72、qo-r8 20/72、qkvo-r8 19/72。主候选减 base 为 +2.78 个百分点，配对 95% 区间 −4.17 至 +9.72 个百分点。qo-r8 的 test 分数更高，不据此回选。基座 greedy 在 6 token 上限内 72/72 非法，三个 adapter 均 0/72 非法，支持该预算下格式改善，尚无稳定知识提升证据。

分页挑战的基座与主候选均为 30/120，参考求解器为 120/120，见[基座](../experiments/local-3060-v1/challenge/base-metadata.json)、[主候选](../experiments/local-3060-v1/challenge/qkvo-r8-metadata.json)、[求解器](../experiments/local-3060-v1/challenge/reference-solver-metadata.json)。构建清单中的未评测标志属于构建时快照，之后完成的模型预测以运行文件为准。

## 6. 复现命令与证据阅读

从仓库根目录使用已配置的项目 Python 3.11 环境执行。下列变量采用本轮实际使用的本机资源位置，其他机器可替换为匹配清单摘要的解释器与权重路径。

```powershell
$ProjectPython = 'E:/MiniMindProject/.venv/Scripts/python.exe'
$BaseWeights = 'E:/MiniMindProject/weights-pytorch/full_sft_768.pth'
& $ProjectPython -B -m minimind_lab doctor
& $ProjectPython -B -m minimind_lab audit-data
& $ProjectPython -B -m unittest discover -s tests -v
```

已测依赖见[环境约束](../environment/constraints-tested.txt)，完整环境在训练 manifest 中。以下是按冻结协议重跑的新目录示例，会重新训练三配置并选型和测试，保留本轮 `runs/main` 证据。

```powershell
& $ProjectPython -B scripts/run_experiments.py --weights $BaseWeights --output runs/reproduction-v1 --device cuda --phase all
```

单配置的可控停止与 epoch 恢复方式如下，对应本轮 qo-r4 的执行方式。

```powershell
& $ProjectPython -B -m minimind_lab.training --weights $BaseWeights --config configs/qo-r4.json --output runs/recovery-reproduction-v1 --device cuda --stop-after-epoch 1
& $ProjectPython -B -m minimind_lab.training --weights $BaseWeights --config configs/qo-r4.json --output runs/recovery-reproduction-v1 --device cuda --resume
```

可发布的训练记录、预测与报告位于 `experiments/local-3060-v1/`，验收日志位于 `experiments/acceptance/`。本机 `runs/main/` 还保存 adapter 与恢复二进制，源码发布未携带这些权重，真实模型重跑需要匹配的本地基座和 adapter。离线报告可直接打开[主测试 HTML](../experiments/local-3060-v1/test-report/index.html)。仅使用已有四份 likelihood 预测重建一个独立报告目录时执行以下命令，不会触发训练或选型。

```powershell
& $ProjectPython -B -m minimind_lab.report --input experiments/local-3060-v1/test/base-likelihood.jsonl --input experiments/local-3060-v1/test/qo-r4-likelihood.jsonl --input experiments/local-3060-v1/test/qo-r8-likelihood.jsonl --input experiments/local-3060-v1/test/qkvo-r8-likelihood.jsonl --output runs/report-reproduction-v1
```

## 7. 产物索引与结论限制

| 产物 | 已保存内容 |
| --- | --- |
| [数据 manifest](../data/manifest.json)与[数据卡](../data/DATA_CARD.md) | 版本、种子、来源、AI 与人工审阅状态、分布和摘要 |
| 三配置 `manifest.json`、`history.json`、`status.json` | 参数、环境、身份、逐轮 NLL、步数、监督 token、耗时、显存与完成状态 |
| 各配置 `adapter.pt`、`adapter.json`、`latest.pt` | 最佳 adapter、摘要与 epoch 边界恢复状态，本机权重文件不作为文档正文分发 |
| [execution.json](../experiments/local-3060-v1/execution.json)与[selection.json](../experiments/local-3060-v1/selection.json) | 调用边界、续训事实、计时范围、固定规则与主候选 |
| `runs/main/validation/`、`runs/main/test/` | 逐题分数或生成原文、延迟、split、解码及资源 metadata |
| [测试 summary](../experiments/local-3060-v1/test-report/summary.json)与 HTML | 单模式、主题、整族区间和全部配对 |
| `runs/main/challenge/` | 分页挑战的基座、主候选与非语言模型参考求解器输出 |
| [实验结果](06-results.md)与[最终验收](07-acceptance.md) | 实测解释、失败案例和最终测试、离线发布与交付状态 |

本轮只有单训练 seed，数据由 AI 编写并经二次 AI 审阅，尚无人类独立完整验证。跨 family ID 的算法与概念相关性可能使区间偏窄，基座知识污染无法排除。CPU 恢复逐位等价只覆盖已验证条件。没有完整从零预训练、云端 CI 实跑或 Linux GPU 验证，最终验收也不扩展这些证据边界。
