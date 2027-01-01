# MiniMind-CSLab 演示、求职表达与技术问答

本材料使用已完成的训练与评测产物。核心事实为三配置各完成 3 轮、63 更新，qkvo-r8 在 test 前由最低 validation NLL 选出。工程验证、格式改善与知识准确率分别表述，当前没有稳定知识提升证据。详细数值见[实验结果](06-results.md)，161 项最终测试、53 个发布摘要校验、三份报告再生成与真实网页推理均已完成，证据见[验收记录](07-acceptance.md)。

## 1. 演示准备与现场边界

准备[架构说明](02-architecture.md)、[数据卡](../data/DATA_CARD.md)、[数据审阅处理](audits/data-review-resolution.md)、三配置 history、[选择记录](../experiments/local-3060-v1/selection.json)、[主测试 HTML](../experiments/local-3060-v1/test-report/index.html)和[最终测试日志](../experiments/acceptance/unit-tests.txt)。长训练展示已有原始日志，现场只执行与演示时间相符的命令，并说明正在查看归档结果还是新运行输出。

主候选固定为 qkvo-r8。主测试 likelihood 为 base 17/72、qo-r4 18/72、qo-r8 20/72、qkvo-r8 19/72，不能按 qo-r8 的 test 最高分回选。主候选比基座高 2.78 个百分点，配对 95% 区间为 −4.17 至 +9.72 个百分点，尚不足以宣称稳定知识提升。

基座在最多 6 个新 token 的 greedy 评测下准确率 0%、非法率 100%，三个 adapter 非法率均为 0%，准确率分别为 25%、27.78%、26.39%。这个格式结论只覆盖冻结预算和解析器，不能推断基座在任意生成长度下都无法回答。

项目 Python 与本地权重路径沿用[复现说明](04-development-process.md)中的变量。以下命令用真实基座和已选 adapter 启动本地演示。

```powershell
& $ProjectPython -B -m minimind_lab.demo --weights $BaseWeights --adapter qkvo-r8=runs/main/qkvo-r8/adapter.pt --port 8765
```

浏览器访问本机 `127.0.0.1` 的 8765 端口。页面的四选项归一化分数未经正确率校准，greedy 原文与 likelihood 排序分别查看。161 项自动测试中的 HTTP 请求使用真实 loopback 连接，模型调用使用测试替身。另已完成网页真实 base/qkvo 推理验收，`scheduling.006.v1` 两者均选 D，参考答案为 A。页面保留基座格式非法、adapter 格式有效但答案错误的输出，见[网页验收](07-acceptance.md)与[截图](../experiments/acceptance/demo-qkvo.jpg)。单题验收不追加到主测试或改变选型。若现场 GPU 不可用，展示已有报告、CPU 测试和代码，并明确这一现场状态。

## 2. 五分钟演示脚本

| 时间段 | 展示内容 | 建议讲述与证据 |
| --- | --- | --- |
| 0 分至 40 秒 | 定位与归属 | 本项目围绕 MiniMind 已有 full SFT 基座，在 AI 辅助下协调实现 LoRA 与受控评测。模型架构和 tokenizer 来自上游，说明个人实际参与且能够解释的部分 |
| 40 秒至 1 分 30 秒 | 数据与审阅 | 288 行、96 命名场景族，train/validation/test 为 168/48/72。打开修订记录，说明 AI 编写与二次 AI 审阅、尚无人类完整验证和族间共享算法 |
| 1 分 30 秒至 2 分 20 秒 | LoRA 与监督 | 展示 q/o 方阵、k/v 矩形、A/B 参数和 prompt/padding mask，实际可训练参数为 98,304、196,608、344,064 |
| 2 分 20 秒至 3 分 10 秒 | 训练与锁定 | 展示三份 history 的 3 轮/63 更新，以及 qkvo-r8 最低验证 NLL 0.7114215270。指出 qo-r4 真实 GPU 首轮停止后续训两轮 |
| 3 分 10 秒至 4 分 20 秒 | 报告与失败 | 展示四模式 likelihood、生成非法率、主候选配对区间，再查看下表改善、退化与共同错误样例。qo-r8 的 test 高分不改变选择 |
| 4 分 20 秒至 5 分 | 验证与局限 | 展示 161 项最终通过日志、9 项 CPU 验收回归和 53 个发布摘要校验，三份报告可再生成。说明单 seed、AI 审阅和未做 GPU 不中断逐位对照 |

案例采用固定规则，按 topic、ID 排序，各取主候选相对基座改善、退化、共同错误的第一题。所有案例均属于 likelihood，完整题干和输出可在[基座预测](../experiments/local-3060-v1/test/base-likelihood.jsonl)与[主候选预测](../experiments/local-3060-v1/test/qkvo-r8-likelihood.jsonl)按 ID 核对。

| 类别 | 题目 ID | 标准答案 | base | qkvo-r8 |
| --- | --- | --- | --- | --- |
| 改善 | `files_io.011.v3` | B | D | B |
| 退化 | `cpu_cache.012.v1` | A | A | C |
| 共同错误 | `cpu_cache.003.v1` | B | A | C |

格式错误另看[基座生成原文](../experiments/local-3060-v1/test/base-generation.jsonl)中的 `scheduling.006.v1`，该行生成 6 tokens 后仍不满足冻结解析器，记录为 INVALID。不得从长回答中搜索第一个字母替代协议评分。

## 3. 十五分钟演示脚本

| 时间段 | 操作与说明 | 核查证据 |
| --- | --- | --- |
| 0 分至 1 分 30 秒 | 解释任务范围和上游、AI 辅助、个人贡献边界 | [项目书](01-project-book.md)与本人实际参与的文件 |
| 1 分 30 秒至 3 分 30 秒 | 查题族、来源、修订和确定性切分，说明场景族 ID 留出不等于算法留出 | [数据清单](../data/manifest.json)、[审阅处理](audits/data-review-resolution.md) |
| 3 分 30 秒至 5 分 30 秒 | 沿 render_prompt、chat_prefix、encode_example 解释 labels、EOS 与一次 shift | [运行时](../minimind_lab/runtime.py)、[监督检查](audits/integration-review.md) |
| 5 分 30 秒至 7 分 30 秒 | 阅读 attention 与 LoRALinear，推导矩形参数量、冻结和零初始增量 | [架构说明](02-architecture.md)、[LoRA 测试](../tests/test_lora.py) |
| 7 分 30 秒至 9 分 30 秒 | 解释 token 加权累积、尾窗口和 epoch 恢复，区分 CPU 逐位测试与 GPU 续训 | [验收回归](audits/integration-review.md)、[qo-r4 执行记录](../experiments/local-3060-v1/execution.json) |
| 9 分 30 秒至 11 分 | 展示三配置 history、最佳第 3 轮与预先锁定主候选 | [选择记录](../experiments/local-3060-v1/selection.json)、[验证汇总](../experiments/local-3060-v1/validation-report/summary.json) |
| 11 分至 13 分 | 展示 likelihood 与 greedy、配对 family bootstrap 和成本口径 | [主测试报告](../experiments/local-3060-v1/test-report/index.html)，检查区间、模型加载排除项与 GPU 内存计数范围 |
| 13 分至 14 分 | 查看固定失败样例与探索性分页挑战 | 主测试逐题输出，挑战中两模型均 30/120、参考算法 120/120 |
| 14 分至 15 分 | 展示复现命令、测试与最终验收状态，说明剩余限制 | [过程记录](04-development-process.md)、[验收记录](07-acceptance.md) |

脚本使用已有训练产物，不要求现场重训。时间不足时优先说明数据隔离、监督正确性、选型规则和实测失败。分页挑战仅用于探索性压力检查，未参与训练或调参，也不能用于回选主候选。

## 4. 岗位映射与可改编简历措辞

| 岗位能力 | 已达到的工程证据 | 需要说明的范围 |
| --- | --- | --- |
| Python/PyTorch | 本地严格加载、监督编码、token 加权训练与 CPU 回归 | 只认领实际参与且能解释的部分 |
| 模型适配 | 显式 qo/qkvo、矩形 k/v、冻结、adapter 状态与合并测试 | 模型架构与 LoRA 方法保留来源 |
| 实验与评测 | 题族切分、验证 NLL 预选、四模型两策略、配对题族区间 | 单 seed、合成数据与共享算法限制 |
| 数据治理 | 版本化场景族、来源、清单、确定性构建和三处内容修订 | AI 编写和二次 AI 审阅，尚无人类完整验证 |
| 可靠性与复现 | 身份校验、epoch 检查点、CPU 恢复等价、真实 GPU 续训 | 未验证任意中断或 GPU 不中断逐位一致 |
| 本地应用 | HTTP 接口、输入隔离、报告转义及 loopback 自动测试 | 未完成生产部署、云端 CI 或 Linux GPU 验证 |

以下文本已绑定本轮实际完成的工程成果，可按真实参与范围删减。使用者应只声称自己做过、能够独立解释并能用代码与证据回答追问的工作，并明确 AI 辅助。若只做过阅读或复现，应将动作改为实际完成的阅读、复现或验证，不能照录为本人实现。

> 在 AI 辅助下协调实现基于 MiniMind full SFT 基座的本地 LoRA 实验项目，集成显式 qo/qkvo 目标层、矩形 GQA 投影、监督 token 加权累积、严格 adapter 加载及 epoch 边界恢复。

> 构建并审计 288 行、96 个命名场景族的计算机系统中文单选题，按场景族划分 168/48/72 行 train/validation/test。完成 qo-r4、qo-r8、qkvo-r8 各 3 轮、63 次更新，在测试前按验证 NLL 锁定主候选，输出四模型逐题预测、题族 bootstrap 配对区间和离线报告。

> 通过 9 项 CPU 验收回归和包含 loopback HTTP、手册渲染的 161 项全量测试，完成真实 GPU 首轮停止后的两轮恢复训练，核对 53 个发布文件摘要并再生成三份报告，保留网页真实推理错例及知识准确率证据不足的结果。

以上三段可组合或压缩，测试与离线发布的实际范围见[验收记录](07-acceptance.md)及其原始日志。数据需同时披露 AI 编写和二次 AI 审阅，不能写成人类专家完整标注。

如需量化效果，可单独使用以下实测说明。主候选 likelihood 为 19/72、26.39%，基座为 17/72、23.61%，差值 +2.78 个百分点，配对 95% 区间为 −4.17 至 +9.72 个百分点。最多 6 token 的 greedy 下，基座非法率为 100%，三个 adapter 均为 0%。当前结果支持受限预算下格式改善，不支持稳定知识提升。

本轮没有完成完整从零预训练、全量 SFT、通用推理能力提升、云端 CI 实跑、Linux GPU 验证或生产部署，不应将这些内容写成已完成成果。

## 5. 十二个技术问答

### 1. 你的实际贡献在哪里，哪些结构来自 MiniMind

模型结构和 tokenizer 位于 `vendor/minimind/`，固定提交为 `6c774d858ac7069e89c45c9968420438df8d0bb8`。RMSNorm、RoPE、GQA、前馈网络与生成路径均应归于上游。本项目在 AI 辅助下协调实现任务和场景族数据、LoRA 接入与状态管理、训练和恢复、受控选型、指标与报告。回答时需要进一步指出本人实际修改的文件、关键决定及验证方法，不能将协作模块全部归为个人实现。

可当场打开 `Attention` 与 `LoRALinear`，沿着一个 batch 说明继承部分和新增部分的调用关系。

### 2. 为什么使用题族留出，按行随机切分有什么问题

同题换数值、改措辞、调选项后仍共享求解结构，按行切分可能把同一个模板放进训练与测试，使测试混入记忆收益。`family_id` 将这些变体归组，先按 topic 对题族分配 split，再派生变体，并检查三组 family 集合两两无交集。

本轮隔离的是同主题下的命名场景族 ID。FIFO、AMAT 等算法和概念仍可能跨 ID 共享，96 个场景族不代表 96 个独立算法族。若两个不同 family 仍共享隐含模板，或基座已见过类似知识，结果仍可能乐观。源码入口为 `data.build_dataset`、`audit_dataset` 与题族目录，不能只检查 ID 不同就结束。

### 3. 单字母监督的 loss 究竟计算哪些位置

`runtime.encode_example` 将 chat prefix、答案和 EOS 拼接，prefix labels 全为 `-100`。padding 的 labels 也屏蔽，答案和 EOS 保留。`training.token_loss` 用当前位置 logits 预测下一位置 label，对有效 label 求 NLL 总和再按有效 token 数归一化。

如果直接调用上游带 labels 的 forward，模型内部也会做 causal shift，因此调用方只能选择一条 loss 路径，不能重复位移。prompt 虽然不直接贡献目标 loss，仍通过上下文影响答案概率和 adapter 梯度。其掩码语义可参照 [PyTorch 交叉熵文档](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html)。

### 4. LoRA 如何工作，为什么初始输出和基座相同

对于 `[d_out,d_in]` 的 W，A 为 `[r,d_in]`，B 为 `[d_out,r]`，更新量为 `(alpha/r)BA`，新增参数为 `r(d_in+d_out)`。`LoRALinear.forward` 用两次小矩阵线性映射计算旁路，完整基座被冻结。B 初始化为零，因此初始更新量为零。

首步 A 梯度包含 B，可能为零，B 梯度通常可先更新。这是初始化结构的结果，应在后续步骤检查 A 的学习。低秩更新机制来自 [LoRA 原论文](https://arxiv.org/abs/2106.09685)，项目实现与测试不能表述为算法首创。

### 5. 为什么 qkvo 必须支持矩形矩阵，两组参数量如何比较

当前配置 query heads 为 8、KV heads 为 4、head dim 为 96，所以 q/o 权重为 `[768,768]`，k/v 为 `[384,768]`。qo 每层增加 `3072r`，qkvo 每层增加 `5376r`。8 层时，qo-r4、qo-r8、qkvo-r8 分别为 98,304、196,608、344,064 个 adapter 参数，已与三份训练 manifest 的实际计数核对一致。

qo-r4 对 qo-r8 改变 rank，qo-r8 对 qkvo-r8 同时改变适配位置和预算。后者无法单独证明 k/v 位置的因果收益。`inject_lora` 应按模块路径后缀识别目标，按是否方阵选择会漏掉 k/v。

### 6. rank、alpha 与主候选究竟怎样选择

三个配置预先固定为 qo-r4、qo-r8、qkvo-r8，均保持 `alpha/rank=2`，所以 alpha 分别为 8、16、16。每个配置固定训练三轮，按最低 validation answer+EOS token NLL 保存最佳 epoch。三配置间仍只按该 NLL 选一个主候选，平局按固定配置顺序。

`scripts/run_experiments.py` 在 test 前写 `selection.json`。validation likelihood 是单独的描述性评测，test 四模式是预声明消融，二者都不引入准确率回选。本轮三者最佳 epoch 均为 3，最低验证 NLL 依次为 0.7268158582、0.7233314048、0.7114215270，主候选为 qkvo-r8。qo-r8 的 test likelihood 为 20/72，高于主候选的 19/72，也没有据此回选。

### 7. 梯度累积为什么不能简单平均每个 micro-batch 的平均 loss

不同 micro-batch 的有效监督 token 数可能不同，直接平均各自均值会给短样本更高的 token 权重。当前训练先累加有效 token 的 loss 总和，反向后用整个窗口有效 token 数除梯度，再做梯度裁剪和更新。

设第 j 个 micro-batch 的 loss 和为 S_j、有效 token 数为 n_j，目标是 `sum_j S_j / sum_j n_j`。尾窗口不足 8 个 micro-batch 时仍按真实总 token 数归一化。可查看 `token_loss`、`normalize_gradients` 和训练循环，使用真实训练函数的恢复测试检查尾窗口行为。

### 8. 中断恢复为什么需要保存随机数状态，逐位一致证明了什么

adapter、优化器动量、scaler、学习率位置、epoch 和 global step 共同决定后续更新。dropout 等随机操作还依赖 Python、Torch 与 CUDA RNG 状态，仅恢复权重会改变后续轨迹。当前恢复边界是 epoch，源码与数据摘要也要一致。

[CPU 恢复测试](../tests/test_training_resume.py)在 dropout 0.15、末累积窗口 2/3 的条件下，通过真实训练函数验证恢复与不中断 adapter 逐位一致，已包含于[161 项最终通过日志](../experiments/acceptance/unit-tests.txt)。正式配置 dropout 为 0，真实 GPU qo-r4 在首轮停止后恢复完成两轮，见[执行记录](../experiments/local-3060-v1/execution.json)。没有 GPU 不中断逐位对照，跨设备、版本与算子也没有逐位保证。[PyTorch 可复现性文档](https://docs.pytorch.org/docs/stable/notes/randomness.html)说明固定 seed 的边界。

### 9. likelihood 与 greedy 生成为何可能给出不同结论

当前 `evaluate.predict_one` 检查 A/B/C/D 都是单 token，再从末位置分布取四项的分数并选最大。它将结果限定在四类中，通常不会产生非法选项。greedy 每步在完整词表取最大，可能先输出标点或解释，再受 EOS 与最多 6 token 上限影响，因此结果可能不同。

`parse_generation` 只接受单个大写选项及一个可选终止标点，不能从长回答中提取字母。两个策略分别保存、分别统计。本轮基座 likelihood 为 17/72，而最多 6 token 的 greedy 为 0/72、全部非法。三个 adapter 在该预算下非法率均为 0，知识准确率仍接近 25% 随机参照。格式改善与知识结论应分别说明。

### 10. 为什么 bootstrap 按 family 抽样，配对差值怎么做

同一 family 的变体相关，按行独立抽样会低估不确定性。`metrics._cluster_interval` 每轮有放回抽取整族，携带全部行并按行计算准确率。当前实现固定 seed 42、5,000 次抽样，取插值百分位区间。

`compare(a,b)` 要求相同 ID、答案、topic 与 family，每轮对两模式使用相同的 family 抽样，计算 b 减 a。报告改善、退化、共同正确和共同错误的计数。区间只描述当前观察到的场景族重采样，不覆盖训练随机性、标签错误或数据生成偏差。不同族共享算法可能使区间偏窄，主候选减 base 的 95% 区间为 −4.17 至 +9.72 个百分点，不能宣称稳定提升。

### 11. GQA、KV cache 与 LoRA 各自影响什么资源

`Attention` 在 8 个 Q heads 下使用 4 个 KV heads，缓存保存扩展前的 K/V。忽略其他开销时，KV cache 元素数约为 `2 × layers × batch × length × kv_heads × head_dim`，再乘每元素字节数得到存储量。解码仍要关注历史位置，不能将整段生成时间概括为线性。

LoRA 减少被训练的参数及相应梯度和优化器状态，激活和基座权重仍存在。当前运行时保留基础参数 float32，并在计算处用 autocast，故 bf16 配置不等于全部模型按 bf16 存储。显存和耗时必须从对应阶段实测，不能由 adapter 文件大小推断。

### 12. 合并、adapter 重载和失败分析如何保证结论可信

`adapter_state_dict` 保存 A/B，`load_adapter_state_dict` 严格检查键、形状和有限值，评测加载还核对基座与 adapter 摘要及目标路径。合并执行 `W += (alpha/r)BA`，应在 eval 态比较合并前后 logits，并明确禁止重复叠加。

如果 LoRA 退化，先查数据和 split、mask、目标路径、更新参数、加载摘要、训练预算与原始预测，再分析过拟合、格式和题型覆盖。保留共同错误及退化案例，不能通过改测试答案、筛题或测试后回选来改善成绩。本轮 likelihood 配对包含主候选改善 12 题、退化 10 题、共同正确 7 题、共同错误 43 题。探索性分页挑战中两模型均为 30/120，参考求解器 120/120。实际结果没有支持稳定知识提升，保留这些负结果是交付的一部分。
