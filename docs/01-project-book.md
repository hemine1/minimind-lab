# MiniMind-CSLab 项目设计与完成记录

MiniMind-CSLab 已完成本地 LoRA 训练、验证集选型和独立测试。本项目围绕已有 MiniMind full SFT 基座，协调实现中文计算机系统单选题的数据构建、适配、恢复、评测和报告流程。本文保留立项时的问题与范围，并用实际产物登记完成情况。实验规则见[实验协议](03-experiment-protocol.md)，详细结果见[实验结果](06-results.md)，最终交付复核见[验收记录](07-acceptance.md)。

## 1. 项目定位与问题

输入是一道中文题目与 A、B、C、D 四个选项，目标输出为一个答案字母。本项目研究在同一基座、数据与预算下，LoRA 的适配位置和 rank 如何影响受限任务表现，以及如何使实验过程可检查、可恢复、可追溯。

使用者是需要理解微调工程和实验方法的学习者、代码审阅者及面试官。他们可以沿题目、提示词、监督标签、adapter、逐题预测和汇总报告检查结论。研究在执行前固定了以下问题。

1. 验证集选出的主候选与基座在场景族留出的测试集上有何差异。
2. qo 与 qkvo 的适配位置及参数预算变化对应怎样的表现与成本。
3. 预声明的 qo rank 4、8 如何比较，验证 NLL 如何决定 checkpoint 和主候选。
4. 格式约束、答案位置、族间相关性和小样本不确定性如何限制解释。

立项时允许出现提升、退化、接近或证据不足，没有设置未经实测的准确率提升目标。本轮已取得工程闭环与短输出格式改善证据，尚无稳定知识准确率提升证据。

## 2. 既有项目拆解与范围收敛

背景材料包括仓库外的 `MiniMind-3技术文档.md`、`MiniMind简历项目实战手册_审阅修订版.md` 和 `MiniMind项目执行路线-从开始到完成.md`。历史 smoke 与性能数字只作背景，正式结论使用本仓库当前运行产物。改造依据另见[原始代码审计](audits/original-code-audit.md)与[原项目评估](audits/original-project-assessment.md)。

| 背景设计 | 本轮实际处理 | 证据与边界 |
| --- | --- | --- |
| 预训练、Full SFT、LoRA 与强化学习的完整路线 | 使用已有 full SFT 权重完成三组 LoRA 实验 | [训练清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json)，未完成从零预训练或全量 SFT |
| 开放问答与人工评分 | 收敛为中文四选一，分别评估 likelihood 与短 greedy 输出 | [测试汇总](../experiments/local-3060-v1/test-report/summary.json)，不评价长解释 |
| 训练集与测试集 | 增加 validation，按场景族 ID 整族切分 | [数据清单](../data/manifest.json)，算法和概念仍可能跨集合共享 |
| 基座与单个 adapter | 比较 base、qo-r4、qo-r8、qkvo-r8 | [选择记录](../experiments/local-3060-v1/selection.json)，主候选在 test 前锁定 |
| 成功样例与固定性能描述 | 保存全量预测、失败日志、参数与资源记录 | [执行记录](../experiments/local-3060-v1/execution.json)，性能值只描述本机条件 |
| 全链路与能力提升的求职表述 | 使用已验证工程成果，披露 AI 辅助和实际贡献范围 | [演示与求职表达](05-demo-and-interview.md) |

## 3. 贡献归属

| 层次 | 来源与实际工作 | 对外表达边界 |
| --- | --- | --- |
| 模型与 tokenizer | 集成固定提交的 [MiniMind 源码](../vendor/minimind/model/model_minimind.py)与本地 tokenizer | RMSNorm、RoPE、GQA、SwiGLU 和原生成实现归于上游 |
| full SFT 基座 | 严格加载可信本地权重，记录 SHA256、结构与环境 | 基座没有在本项目中从零训练或完成全量 SFT |
| LoRA 方法与实现 | 依据 LoRA 方法协调实现显式目标层、矩形投影、冻结、严格加载及合并 | 低秩适配方法归于原论文，本项目交付接入与验证工程 |
| 数据与审阅 | AI 编写 96 个命名场景族，确定性生成 288 行，二次 AI 审阅后修正三处题意 | 概念来源可查，尚无独立人类专家完整验证 |
| 训练与可靠性 | 协调实现监督 token 归一化累积、epoch 边界恢复、身份与摘要校验 | CPU 恢复等价和真实 GPU 续训分别登记 |
| 评测与展示 | 完成验证 NLL 选型、两类预测、题族配对区间、静态报告及本地 HTTP 演示测试 | 小型合成题与单种子结论不能外推为通用能力或生产部署 |

求职者应只认领实际参与、能够解释并能指出验证证据的工作，主动说明 AI 辅助范围。仓库具有某项功能，不自动证明使用者独立编写了该功能。可改编的简历文本见[求职表达](05-demo-and-interview.md)。

## 4. 实际数据与审阅边界

主数据包含 8 个主题，每个主题 12 个命名场景族，每族 3 个变体。固定 seed 42，在各主题内按题族摘要顺序切分，三个集合的 family ID 两两无交集。实际规模已超过预声明的 150、30、50 行最低目标。

| split | 行数 | 场景族数 | 每主题行数与族数 | A/B/C/D 各自数量 |
| --- | --- | --- | --- | --- |
| train | 168 | 56 | 21 行、7 族 | 42 |
| validation | 48 | 16 | 6 行、2 族 | 12 |
| test | 72 | 24 | 9 行、3 族 | 18 |

分布、摘要和生成器身份见[数据清单](../data/manifest.json)，自动检查见[审计日志](../experiments/acceptance/data-audit.json)。题目保留解析和来源供审阅，提示词仅使用题干与选项，训练仅监督答案与 EOS。

[二次 AI 审阅处理记录](audits/data-review-resolution.md)确认，正式训练与模型测试前已修正信号量初值条件、`waitpid` 等待对象和页边界前提三处问题，并重建派生文件。当前题族目录 SHA256 为 `e59773bc5d814c6936b57a0cf6d81f615926775b0f29f939cedc08a0c7e1cf90`。历史内容审阅中的旧摘要和长度统计属于历史快照。

96 是命名场景族数量。FIFO、AMAT 等算法与概念仍可能跨不同 family ID 出现，不能称为 96 个独立算法族或算法留出。题族 bootstrap 只处理同族变体的相关性，更高层概念相关可能使区间偏窄。[数据卡](../data/DATA_CARD.md)保留 AI 编写、二次 AI 审阅未替代人工验证的限制。

## 5. 功能需求与已验证交付

| 需求 | 已完成行为 | 证据 |
| --- | --- | --- |
| 显式本地资源 | 严格加载权重，记录基座、tokenizer、配置与源码摘要 | [训练清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json) |
| 数据与监督一致 | 确定性构建、整族切分、统一提示词、prompt/padding 屏蔽、超长报错 | [集成审阅](audits/integration-review.md)、[数据审计](../experiments/acceptance/data-audit.json) |
| 受控 LoRA | 显式 qo/qkvo、矩形 k/v、冻结基座、严格状态加载及一次性合并 | [LoRA 测试](../tests/test_lora.py)、[完整测试日志](../experiments/acceptance/unit-tests.txt) |
| 训练与恢复 | 三配置均完成 3 epochs、63 次更新，qo-r4 真实 GPU 首轮停止后续训两轮 | [qo-r4 history](../experiments/local-3060-v1/training/qo-r4/history.json)、[执行记录](../experiments/local-3060-v1/execution.json) |
| 验证集选型 | 按最低 validation answer+EOS token NLL 锁定 qkvo-r8 | [选择记录](../experiments/local-3060-v1/selection.json) |
| 同题评测 | 四模式 likelihood 与最多 6 个新 token 的 greedy 均已完成 | [测试报告](../experiments/local-3060-v1/test-report/index.html) |
| 不确定性与追踪 | 逐题输出、主题指标、family bootstrap、配对差值和摘要 | [机器可读汇总](../experiments/local-3060-v1/test-report/summary.json) |
| 本地演示与回归 | 161/161 项全量测试通过，含 6 项手册测试，独立 CPU 验收回归 9 项通过 | [最终测试日志](../experiments/acceptance/unit-tests.txt)、[验收审阅](audits/integration-review.md) |
| 离线交付与网页推理 | 核对 53 个发布文件摘要并再生成三份报告，网页真实 base/qkvo 推理已验收 | [发布核验](../experiments/acceptance/release-verification.json)、[网页验收](07-acceptance.md) |

HTTP 自动测试实际建立本地连接，模型加载和预测使用测试替身。另已完成网页真实基座与 qkvo-r8 推理验收，`scheduling.006.v1` 两者均选 D，参考为 A，保留错误输出。自动测试、真实 GPU 离线评测与网页单题验收分别登记，见[验收记录](07-acceptance.md)。

## 6. 实测结论与验收状态

三个候选的最佳 epoch 均为第 3 轮。验证 NLL 分别为 qo-r4 的 0.726816、qo-r8 的 0.723331、qkvo-r8 的 0.711422。主候选 qkvo-r8 在测试前保存到[选择记录](../experiments/local-3060-v1/selection.json)，测试没有参与选择。

| 模型 | 主测试 likelihood 正确数与准确率 | 6 token 上限 greedy 正确数 | greedy 非法率 |
| --- | --- | --- | --- |
| base | 17/72，23.61% | 0/72 | 100% |
| qo-r4 | 18/72，25.00% | 18/72 | 0% |
| qo-r8 | 20/72，27.78% | 20/72 | 0% |
| qkvo-r8，预选主候选 | 19/72，26.39% | 19/72 | 0% |

主候选相对基座的 likelihood 差值为 +2.78 个百分点，配对题族 95% 区间为 −4.17 至 +9.72 个百分点。qo-r8 的 test 分数更高，不据此重新选择主候选。基座在同一 6 token 预算下全部输出非法，adapter 均产生可解析答案，这支持当前条件下的短输出格式改善。准确率接近四选一随机参照，未得到稳定知识提升证据。

另外完成了 120 行、60 场景族的 test-only 分页挑战。基座与锁定的 qkvo-r8 均为 30/120，参考求解器为 120/120，见[基座记录](../experiments/local-3060-v1/challenge/base-metadata.json)、[主候选记录](../experiments/local-3060-v1/challenge/qkvo-r8-metadata.json)和[求解器记录](../experiments/local-3060-v1/challenge/reference-solver-metadata.json)。挑战属于探索性分布变化检查，不参与训练、调参或回选。构建清单中的未评测标志描述构建时快照，实际模型评测由运行产物证明。

阶段 0 至 8 中的范围、资源、数据、模块、训练、选型、测试、文档核对和本轮离线发布验证均已有证据。最终 161 项测试通过，53 个发布摘要与三份报告再生成通过，真实网页推理完成验收。最终交付范围、独立源码快照及版本控制收尾以[验收记录](07-acceptance.md)及其原始记录为准。

## 7. 剩余限制与对外表达

本轮每个配置仅有一个训练 seed。数据由 AI 编写并接受二次 AI 审阅，尚无独立人工完整验证。族间共享算法、基座预训练污染、模板风格与小样本偏差均未被排除。恢复支持 epoch 边界，真实 GPU 续训没有与不中断 GPU 运行作逐位对照。

已执行环境为 Windows 与本地 RTX 3060 Laptop GPU。未完成完整预训练、云端 CI 实跑或 Linux GPU 验证。CI 配置存在不代表云端运行成功，本地 HTTP 演示也不构成生产部署验收。

MiniMind 上游固定提交为 `6c774d858ac7069e89c45c9968420438df8d0bb8`，保留[第三方许可](../vendor/minimind/LICENSE)与[来源声明](../THIRD_PARTY_NOTICES.md)。新增代码与数据的对外许可由项目所有者另行选择。简历可突出已达到的工程成果，同时明确 AI 辅助、个人可解释范围和负结果。
