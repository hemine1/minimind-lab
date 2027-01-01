# MiniMind-CSLab 实验协议

第 1 至 8 节保留训练和测试前声明的比较规则，本轮已按该协议完成三组训练、验证选型及四模式测试。第 9 节登记实际产物与结果，不依据 test 反改规则。背景规划中的 loss、速度与 smoke 数字没有转录为本轮结果。

## 1. 假设、任务与结论范围

任务是给定中文题干和 A/B/C/D 选项，预测唯一正确字母。主问题为同一 full SFT 基座经过不同 LoRA 适配后，在未参与优化或选择的题族上有何变化。只生成答案字母的监督与评分无法验证完整推理过程，也不测解释质量。

预先登记三类可能结果。LoRA 可能提高受限任务的准确率，也可能因过拟合或容量配置不适而退化，还可能因题族较少而无法区分。所有结果均应按同一规则报告。

本协议不支持将该合成闭集任务的成绩外推到真实考试、通用助手、开放知识问答或完整计算机系统推理能力。

## 2. 数据契约与审阅

每行 JSONL 包含以下字段。

| 字段 | 约束与用途 |
| --- | --- |
| `id` | 全库唯一，逐题配对与追踪 |
| `family_id` | 同一命名场景及其改写、数值变体、选项变体共用，用于隔离与重采样，不能保证不同 ID 属于独立算法 |
| `topic` | 稳定主题，用于分层和主题指标 |
| `question` | 明确前提、限定条件和单位 |
| `choices` | 恰含 A、B、C、D 四个非空选项 |
| `answer` | 严格为 A/B/C/D 之一，以唯一答案为质量要求，实际内容审阅范围在下文披露 |
| `rationale` | 标准解题依据，仅供文档与审阅 |
| `source_ids` | 指向可核验来源记录的列表，不能以虚构出处补齐 |
| `split` | 取 train、validation 或 test，与所在文件一致 |

来源审阅应核对适用前提，例如调度是否抢占、地址单位是字节还是页、缓存映射条件和并发原语的语义。合成题应登记生成规则及核验依据，不能把 `source_ids` 的存在视为答案已正确。正式训练前记录未解决争议题及处理。

当前[数据卡](../data/DATA_CARD.md)披露 AI 编写和未完成独立人工复核。正式运行前已完成二次 AI 审阅并采纳三处修订，见[处理记录](audits/data-review-resolution.md)，这不能替代人类专家验证。不同场景族仍共享 FIFO、AMAT 等算法与概念，group-heldout 只指场景族 ID 留出。

训练目标固定为 `answer + EOS`。`render_prompt(row)` 仅使用题干与选项构造中文单字母作答要求，再通过同一 chat template 编码。`answer`、`rationale`、`source_ids`、`family_id` 和 `split` 不得被序列化为模型可见提示词。评分器在模型返回后读取 `answer`。

## 3. 明确的 group-heldout 协议

### 3.1 先定义题族，再切分

1. 审阅版本化 `data/families.json`，为同一问题的改写和参数化变体分配统一 `family_id`。共享同一求解模板、仅改名或换数值的题应优先归为同族。
2. 按 topic 组织题族，以固定种子 42 在题族层面分配 train、validation、test。主题题族不足以覆盖三份数据时，补充独立题族或显式登记覆盖缺口。
3. 先冻结题族到 split 的映射，再生成变体与选项排列，所有后续派生样本继承所属题族的 split。
4. 对三个集合进行字段校验、ID 唯一性检查、题族交集检查、规范化题文去重、答案分布检查及近似题内容审阅。本轮内容审阅采用二次 AI 审阅，独立人工完整验证尚未完成。
5. 保存构建规则、种子、题族分配、逐 split 行数与题族数、主题分布、源文件及输出文件摘要。
6. 冻结数据版本和 test 文件。训练只对 train 更新参数，选型只使用 validation，最终锁定后才对 test 做模型评分。test 可以参与预先定义的结构审计与摘要核对。

设题族集合分别为 `G_train`、`G_validation`、`G_test`，要求两两交集为空。相同 topic 可以出现在三份数据中，本实验评估的是同主题下未见场景族 ID 的表现，未执行算法族留出。若要评估未见主题，需要另设按主题留出的实验。

最低行数目标为 train ≥150、validation ≥30、test ≥50。它们用于约束产物规模，不决定统计精度。必须同时报告命名场景族数量和每族变体数，防止将少数模板扩写成大数据集的表象。整族隔离优先于机械满足固定比例。

### 3.2 泄漏与偏差检查

| 检查 | 具体问题 | 报告方式 |
| --- | --- | --- |
| ID 和题族交集 | 相同记录或同族变体是否跨集合 | 列出交集与审计结果，非空时停止正式实验 |
| 规范化重复 | 去空白或标点后是否出现重复题，换选项后是否仍相同 | 保存规则及疑似样本，人工复核 |
| 语义近似 | 不同 family 是否只是换数字、换名词或调换选项 | 登记审阅发现与题族合并依据 |
| 答案位置 | 正确答案是否集中于某个字母 | 各 split 的 A/B/C/D 频数与按 topic 分布 |
| 文本线索 | 正确项是否总更长、术语更多或语气更确定 | 固定审阅样本与问题清单 |
| 知识覆盖 | 样本是否只覆盖易于模板化的概念 | 展示主题与族清单，说明遗漏 |
| 基座污染 | 基座是否可能见过相关概念或题型 | 作为无法排除的限制，不能声明完全无污染 |

数据冻结后不得依据 test 的错误方向补训练题、改提示词、换选项解析器或修改选型指标。若发现实质性数据错误，记录勘误并撤回受影响结论，重建新版本和新的未接触留出集后再作独立评估。

## 4. 实验矩阵与控制变量

预声明配置包含三个 LoRA 候选，验证阶段已运行 base、qo-r4、qo-r8、qkvo-r8。qo 的 rank 4 与 8 用于容量比较，rank 8 的 qo 与 qkvo 用于注入范围比较。qkvo 只有一个已登记 rank，因此不能声称完成两组各自的全面 rank 搜索。

| 验证模式 | 目标模块后缀 | rank | alpha | dropout |
| --- | --- | --- | --- | --- |
| base | 无 | 不适用 | 不适用 | 评测态关闭 |
| qo-r4 | `q_proj,o_proj` | 4 | 8 | 0 |
| qo-r8 | `q_proj,o_proj` | 8 | 16 | 0 |
| qkvo-r8 | `q_proj,k_proj,v_proj,o_proj` | 8 | 16 | 0 |

当前配置使 `alpha/r=2` 固定，减少缩放差异。rank 仍会影响初始化、表达能力和优化过程，不能把它解释成只有参数量变化的理想干预。qo 与 qkvo 的同 rank 参数量不同，推导见[架构设计](02-architecture.md)。本期只运行这三个配置。

所有候选固定以下条件。

- 基座文件与摘要、模型配置、tokenizer、chat template、提示词与数据版本。
- train 顺序、随机种子、序列长度上限、micro-batch 和梯度累积规则。
- 优化器、学习率、调度、梯度裁剪、训练预算与检查点保存间隔。
- 数值精度、设备、库版本、评测策略和计时边界。
- 每个候选均从干净基座独立初始化，不继承另一个候选的训练状态。

固定配置均为 seed 42、`alpha/rank=2`、dropout 0、3 epochs、学习率 `3e-4`、batch 1、梯度累积 8、最大长度 384、bfloat16。配置位于 `configs/qo-r4.json`、`configs/qo-r8.json`、`configs/qkvo-r8.json`。训练固定三轮，不使用 early stopping，记录实际训练 token、监督 token 与更新步数。

出现 OOM 或数值异常时，先在 train/validation 调整共享预算或配置，再完整登记新的比较组。单独降低某个候选的序列长度或步数会改变实验条件，结果应标注为不同预算。未运行、失败和中断均是缺失结果，不能填成准确率零。

## 5. 验证集选择与测试锁定

`training.py` 固定训练三轮，按每轮 validation answer+EOS token NLL 保存最低值对应的 checkpoint，数值相同时保留较早 epoch。`scripts/run_experiments.py` 只在 qo-r4、qo-r8、qkvo-r8 三者中，按各自最佳 checkpoint 的 validation NLL 选择一个主候选。平局按固定顺序 qo-r4、qo-r8、qkvo-r8 取第一个，不加入准确率或参数量的额外规则。

选择结果在最终测试前写入 `selection.json`。base 作为对照，不参与该适配配置选择。validation likelihood 单独评测并保留总体、主题和选项分数，供解释 NLL 与任务表现的关系，不参与回选。验证 NLL 更低不保证闭集准确率更高。

锁定记录应包含候选全集、失败或未完成项、每个候选的验证轨迹、选择指标、获选 rank、checkpoint、adapter 摘要、实际替换模块与评分策略。该记录必须在最终测试之前形成。

最终测试报告全部四个预声明模式，即 base、qo-r4、qo-r8、qkvo-r8，每个模式使用其锁定 checkpoint。四者都运行 likelihood 和最多 6 个新 token 的 greedy 生成。报告单独标记 `selection.json` 选出的主候选，对照其与 base 的差异。qo-r4 对 qo-r8、qo-r8 对 qkvo-r8 属于预声明消融，其他对照如展示需标为探索性。

test 不能用于回选 rank、修改主候选或调解析器。全部矩阵结果一起披露，保留多重比较的限制，不把 test 最优配置称为验证选出的主模型。

## 6. 预测与评分

### 6.1 主评测采用闭集选项评分

对同一个 prompt 的四种候选答案分别计算条件对数概率，取分数最大的字母。设候选字母 `c` 被编码成 token 序列 `c_1...c_m`，定义

```text
score(c) = sum_j log p(c_j | prompt, c_<j)
prediction = argmax_{c ∈ {A,B,C,D}} score(c)
```

评分不加长度归一化，不把解析或标准答案送入模型，EOS 不计入该主分数。训练仍监督 EOS，因为训练还需要学习停止。若四个候选在实际 tokenizer 中都为单 token，评分简化为前缀末位置四个字母 token 的 logits 比较。必须先验证这一编码条件，不能凭字母长度假定。

分数相等时按 A、B、C、D 固定顺序打破平局。当前 `evaluate.py` 要求四个字母都为单 token，不满足就报错。上式给出一般多 token 定义，扩展实现前须重新验证，当前不能声称已支持。保存 `option_scores` 以便审计。候选构造与比较策略在验证前冻结。

闭集预测被限制为四个选项，因此其非法输出率通常由构造决定。这个结果不能证明模型自由生成时遵循单字母格式。

### 6.2 生成评测作为单独补充

test 四模式均使用 greedy、最多 6 个新 token、同一 EOS、空历史和相同解析器。当前 `parse_generation` 清理两端空白后，完整匹配一个大写 A/B/C/D，并允许其后恰有一个 `。`、`.`、`!` 或 `！`。其余输出记为非法且错误。不能从解释文本中搜索第一个字母作为答案。这个有限标点宽容规则在 test 前冻结，并与严格单字符合规区分。

生成与闭集评分使用不同 `mode` 或独立文件。生成输出原文、长度和非法计数单独报告。演示中模型额外生成的解释不作为经过评分的推理证据。

当前编排将同一 split 的模式文件汇入一个报告目录，`report.build_report` 按 mode 分别汇总并列出全部配对。主结论只引用相同评分策略下的模型差值。跨 likelihood 与 generation 的配对只描述策略差异，不能当作单一模型适配收益。

### 6.3 最小逐题记录

每条预测保存 `id,family_id,topic,answer,prediction,mode,latency_ms`，可附加 `output,token_count,correct,option_scores`。模式应能定位基座、adapter、rank 与评分配置。文件级元数据关联数据、权重、源码和配置摘要。

评测中断不能静默跳过题目并用剩余子集汇报。应该记录失败，完成重跑或显式声明不完整。不同模式必须具有相同 ID、答案、topic 与 family 映射。

## 7. 指标、区间与配对差值

总体准确率为所有行的正确数除以总行数，非法输出计入分母且视为错误。主题宏平均为每个出现主题准确率的等权平均。每主题同时报告行数、family 数与准确率，缺失主题用缺失状态表示。

```text
z_i = 1[prediction_i = answer_i 且 prediction_i 合法]
accuracy = sum_i z_i / N
macro_topic_accuracy = sum_t accuracy_t / 已出现的主题数
```

主表同时展示 `count`、`family_count` 与 `invalid_count`。可补充按 family 等权的平均准确率以观察大题族权重影响，但它与行级准确率必须使用不同名称。均匀随机选择四项的理论期望为 1/4，这个值只作参照。多数选项基线应仅由 train 决定，再作为固定规则评测，不能从 test 答案挑选多数项。

### 7.1 family-cluster bootstrap

统计重采样单位为 family。设测试集有 G 个已观察场景族，每次从这 G 个题族中有放回抽取 G 次，被抽到的题族携带其全部行，重复抽到时全部行重复计入。对该重采样集合重新计算行级准确率，得到经验分布，再取 2.5% 与 97.5% 分位数构成 95% 区间。

`metrics.py` 使用种子 42、5,000 次重采样，并对排序结果的分位位置做线性插值。实际运行见[测试汇总](../experiments/local-3060-v1/test-report/summary.json)，实现验证见[测试日志](../experiments/acceptance/unit-tests.txt)。只剩一个题族时，重采样区间可能退化，仍要披露其信息不足。空集合不生成伪造准确率或区间。

该区间反映当前题族抽样下的不确定性。它不涵盖基座预训练污染、标签系统错误、训练随机性或同一模板生成器造成的相关性。若只有一个训练 seed，必须明确标注。

### 7.2 paired family-cluster bootstrap

先按 ID 对齐两组结果并检查答案与 family 一致。以 a 为参照、b 为候选，本文定义 `delta = accuracy_b - accuracy_a`。每次对同一批 family 抽样，两模式使用完全相同的题族及重复次数，再计算差值。不能独立重采样后相减。

同时报告四类逐题配对计数。`n00` 为两者皆错，`n01` 为 a 错 b 对，`n10` 为 a 对 b 错，`n11` 为两者皆对。第 9 节已经核对 `compare(a,b)` 的实际方向，并统一为候选减参照口径。

主候选对基座与两组预声明消融均报告差值及区间，附加比较如实标记。当前协议不作经过多重比较校正的显著性声明。区间包含零时应表述为当前数据无法明确区分，不能据此证明两模型等价。

## 8. 成本、复现与失败分析

训练记录实际可训练参数、总参数及两者比例、步数、训练样本与 token、有效监督 token、总耗时、峰值显存、保存文件大小。显存注明 allocated 或 reserved，阶段开始前重置峰值。CUDA 计时需同步，说明是否计入加载、预热、编码和保存。CPU 无 CUDA 显存项时使用不适用状态。

推理成本分别记录闭集评分与生成，给出单题延迟的统计口径。多 token 候选可能需要多次前向，不能把闭集题每秒与生成 token 每秒直接换算。训练显存减少和推理加速均须实测，参数推导与原论文的收益不能直接代入本机结果。

失败分析至少覆盖候选改善、候选退化、共同错误和格式错误。某类没有样本时写明没有该类观测。按固定规则选案例，例如每类按 topic、ID 排序取前几个，并保留全量预测。重点检查题干条件、答案位置、长度、族内一致性和干扰项相似性。不要为展示补造成功或失败。

## 9. 已执行的真实记录

### 9.1 冻结信息与实际数据

| 项目 | 核对结果 | 证据 |
| --- | --- | --- |
| 上游与训练源码 | 上游提交 `6c774d858ac7069e89c45c9968420438df8d0bb8`，训练清单保存逐文件 SHA256 | [训练清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json)、[来源声明](../THIRD_PARTY_NOTICES.md) |
| 基座 | 63,912,192 参数，SHA256 为 `5b8c49f6c9d965092e651cafeeaeb8705558632b3fd4ac8ab319cbc5a3cbc4a0`，严格加载未忽略 buffer | [qo-r4 清单](../experiments/local-3060-v1/training/qo-r4/manifest.json) |
| tokenizer 与提示词实现 | 本地 tokenizer 与 chat template 摘要、运行时和数据渲染源码摘要均已保存，A/B/C/D 单 token | [训练清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json)、[编码审阅](audits/integration-review.md) |
| 数据目录 | 96 个命名场景族、288 行、8 主题，每族 3 行 | [数据清单](../data/manifest.json) |
| train | 168 行、56 族，每主题 21 行、7 族，A/B/C/D 各 42 | [数据清单](../data/manifest.json) |
| validation | 48 行、16 族，每主题 6 行、2 族，A/B/C/D 各 12 | 同上 |
| test | 72 行、24 族，每主题 9 行、3 族，A/B/C/D 各 18 | 同上 |
| 自动数据审计 | 无错误和警告，family ID 无跨集合交集，实际训练输入最长 207 tokens | [审计日志](../experiments/acceptance/data-audit.json)、[训练清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json) |
| 内容审阅 | AI 编写并经二次 AI 审阅，训练前修正三处前提，尚无人类独立完整验证 | [审阅处理](audits/data-review-resolution.md) |
| 优化与预算 | AdamW、weight decay 0.01、学习率峰值 `3e-4`、warmup 0.1 后 cosine、梯度裁剪 1.0，各 3 轮、63 次更新、seed 42 | [训练实现](../minimind_lab/training.py)、三个配置与 history |
| 环境 | Windows，Python 3.11.9，PyTorch 2.6.0+cu124，Transformers 4.57.6，CUDA 12.4，RTX 3060 Laptop GPU 6144 MiB，threads 4 | [运行环境](../experiments/local-3060-v1/training/qkvo-r8/manifest.json) |
| 区间 | seed 42、5,000 次整族重采样、95% 插值百分位区间 | [测试汇总](../experiments/local-3060-v1/test-report/summary.json) |

数据清单中的最终题族目录摘要为 `e59773bc5d814c6936b57a0cf6d81f615926775b0f29f939cedc08a0c7e1cf90`。训练、验证、测试文件摘要分别以 `029e4d0e`、`499d0edf`、`199d0139` 开头，完整值保存于[数据清单](../data/manifest.json)，并与每个训练 manifest 及[选型记录](../experiments/local-3060-v1/selection.json)对应。内容审阅的旧摘要和长度只代表修订前快照。

### 9.2 validation 候选选择

| 模式 | 完成预算 | 最佳 epoch | 最低验证 answer+EOS NLL | validation likelihood | 实际可训练参数 | 证据 |
| --- | --- | --- | --- | --- | --- | --- |
| base | 无训练 | 不适用 | 未计算，不参与选型 | 8/48，16.67% | 0 | [验证汇总](../experiments/local-3060-v1/validation-report/summary.json) |
| qo-r4 | 3 轮、63 更新 | 3 | 0.7268158582 | 8/48，16.67% | 98,304 | [history](../experiments/local-3060-v1/training/qo-r4/history.json)、[状态](../experiments/local-3060-v1/training/qo-r4/status.json) |
| qo-r8 | 3 轮、63 更新 | 3 | 0.7233314048 | 12/48，25.00% | 196,608 | [history](../experiments/local-3060-v1/training/qo-r8/history.json)、[状态](../experiments/local-3060-v1/training/qo-r8/status.json) |
| qkvo-r8 | 3 轮、63 更新 | 3 | 0.7114215270 | 15/48，31.25% | 344,064 | [history](../experiments/local-3060-v1/training/qkvo-r8/history.json)、[状态](../experiments/local-3060-v1/training/qkvo-r8/status.json) |

唯一主候选为 qkvo-r8，第 3 轮 adapter，其完整摘要和各候选摘要见[选择记录](../experiments/local-3060-v1/selection.json)。选择指标为最低 validation answer+EOS token NLL，`test_used_for_selection=false`。validation likelihood 仅作描述，未替换选择指标。因每主题行数相同，本轮总体准确率与主题宏平均数值相同。

### 9.3 锁定后的主测试

以下 likelihood 指标均来自同一批 72 行、24 个场景族，非法输出均为 0。准确率与区间按百分比展示，主题宏平均与总体准确率数值相同。

| 模式 | 正确数 | accuracy | 题族 95% CI | 逐题证据 |
| --- | --- | --- | --- | --- |
| base | 17/72 | 23.61% | 18.06% 至 29.17% | [预测](../experiments/local-3060-v1/test/base-likelihood.jsonl) |
| qo-r4 | 18/72 | 25.00% | 18.06% 至 31.94% | [预测](../experiments/local-3060-v1/test/qo-r4-likelihood.jsonl) |
| qo-r8 | 20/72 | 27.78% | 19.44% 至 36.11% | [预测](../experiments/local-3060-v1/test/qo-r8-likelihood.jsonl) |
| qkvo-r8，预选主候选 | 19/72 | 26.39% | 16.67% 至 36.11% | [预测](../experiments/local-3060-v1/test/qkvo-r8-likelihood.jsonl) |

下表是同策略的预声明配对，差值与区间单位为百分点。`n00/n01/n10/n11` 依次为两者错、参照错候选对、参照对候选错、两者对，均覆盖 24 族、72 行。

| 候选减参照 | 差值 | 配对 95% CI | n00 / n01 / n10 / n11 |
| --- | --- | --- | --- |
| qkvo-r8 减 base | +2.78 | −4.17 至 +9.72 | 43 / 12 / 10 / 7 |
| qo-r8 减 qo-r4 | +2.78 | −5.56 至 +11.11 | 46 / 8 / 6 / 12 |
| qkvo-r8 减 qo-r8 | −1.39 | −11.11 至 +6.94 | 43 / 9 / 10 / 10 |

原始[测试汇总](../experiments/local-3060-v1/test-report/summary.json)中第三组按 `qkvo-r8` 为 a、`qo-r8` 为 b 保存。上表为与正文统一已将差值、区间和改善退化方向反转。区间均包含零，本轮无法明确区分这些配置的知识准确率。qo-r8 在 test 上最高，不改变验证集已锁定的 qkvo-r8。

补充生成采用完整词表 greedy，最多 6 个新 token，生成 token 计数包含生成的 EOS。

| 模式 | greedy 正确数与准确率 | 非法数与非法率 | 平均生成 token 数 | 逐题原文 |
| --- | --- | --- | --- | --- |
| base | 0/72，0% | 72/72，100% | 6 | [生成](../experiments/local-3060-v1/test/base-generation.jsonl) |
| qo-r4 | 18/72，25.00% | 0/72，0% | 2 | [生成](../experiments/local-3060-v1/test/qo-r4-generation.jsonl) |
| qo-r8 | 20/72，27.78% | 0/72，0% | 2 | [生成](../experiments/local-3060-v1/test/qo-r8-generation.jsonl) |
| qkvo-r8 | 19/72，26.39% | 0/72，0% | 2 | [生成](../experiments/local-3060-v1/test/qkvo-r8-generation.jsonl) |

格式结论只针对同一 6 token 上限和冻结解析器。基座较长回答可能超出该预算，不能从本表推断其在任意生成长度下均无法作答。adapter 的短输出合规率改善清楚可见，知识准确率仍接近四选一的 25% 随机参照。全部主题、区间和策略配对见[离线报告](../experiments/local-3060-v1/test-report/index.html)。

### 9.4 实测成本与恢复证据

| 项目 | base | qo-r4 | qo-r8 | qkvo-r8 |
| --- | --- | --- | --- | --- |
| 可训练参数 / 总参数 | 0 / 63,912,192 | 98,304 / 64,010,496 | 196,608 / 64,108,800 | 344,064 / 64,256,256 |
| 训练更新 / 监督 token | 不适用 | 63 / 1,008 | 63 / 1,008 | 63 / 1,008 |
| 训练循环耗时，秒 | 不适用 | 40.4493 | 38.6425 | 46.0728 |
| 峰值 allocated bytes | 不适用 | 499,507,712 | 501,295,616 | 504,940,032 |
| 峰值 reserved bytes | 不适用 | 528,482,304 | 530,579,456 | 534,773,760 |
| test likelihood 平均毫秒/题 | 17.01 | 21.03 | 20.57 | 23.93 |
| test greedy 平均毫秒/题 | 109.61 | 44.09 | 43.28 | 47.91 |
| adapter.pt 字节数 | 不适用 | 403,426 | 796,642 | 1,396,450 |

每轮处理 168 条训练样本、336 个监督 token，三轮合计 504 次样本访问、1,008 个监督 token。history 没有提供完整输入 token 的累计值。成本来自各配置 [history](../experiments/local-3060-v1/training/qkvo-r8/history.json)、[执行口径](../experiments/local-3060-v1/execution.json)与[测试汇总](../experiments/local-3060-v1/test-report/summary.json)。

qo-r4 在 epoch 1 后按预定停止点退出，再恢复完成 epoch 2、3，耗时取首进程最终累计 13.8687 秒加续训进程最终累计 26.5806 秒，没有相加同一进程的逐轮累计值。其他两配置取各自末轮累计值。计时排除进程启动与模型加载，也不代表包含全部保存和退出开销的墙钟总时长。峰值为各次调用中记录值的最大值，只涵盖 PyTorch 内存计数，不涵盖驱动与桌面进程。

推理为 batch 1、每个模型一次 likelihood 预热后同步测量，排除 tokenizer、文件和模型加载。likelihood 计时包括评分块的 log-softmax 与选项分数提取。机器负载未完全隔离，未对全参数微调作成本对照，不能据此宣称节省了某个比例的显存或达到普适加速。

所有 adapter 已在真实评测进程中独立加载。CPU tiny model 在 dropout 0.15 和 2/3 尾窗口条件下验证恢复与不中断 adapter 逐位一致，见[恢复测试](../tests/test_training_resume.py)和[161 项最终测试日志](../experiments/acceptance/unit-tests.txt)。真实 GPU qo-r4 续训仅证明本次 epoch 边界恢复完成，未做 GPU 不中断逐位对照。

### 9.5 探索性分页挑战与最终边界

独立分页挑战仅有 test，120 行、60 场景族，FIFO/LRU 各 60 行。数据和求解器验证见[挑战清单](../challenges/paging/manifest.json)与[算法验证](../challenges/paging/validation.json)。算法验证包含 20,000 次完整轨迹交叉比较和 70,000 次 LRU 页框单调性比较，它们属于求解器证据。

实际模型评测已完成，基座与锁定的 qkvo-r8 likelihood 均为 30/120、25%，参考求解器为 120/120、100%，分别见[基座 metadata](../experiments/local-3060-v1/challenge/base-metadata.json)、[主候选 metadata](../experiments/local-3060-v1/challenge/qkvo-r8-metadata.json)和[求解器 metadata](../experiments/local-3060-v1/challenge/reference-solver-metadata.json)。构建清单中的 `model_evaluation_performed=false` 记录构建时状态，不能覆盖之后的运行记录。参考求解器使用结构化算法输入，属于非语言模型对照，计时不可直接与 GPU 模型比较。

该挑战没有进入训练、checkpoint 选择、prompt 调整或主候选回选，单独作为探索性分布变化检查。主数据重叠核查仅覆盖精确文本与可识别数值场景，不能证明语义或预训练无重叠。

本轮的主要实测收益是流程可追溯、恢复可验证和短输出格式改善。单 seed、场景族间共享算法、AI 编写与二次 AI 审阅尚无人类验证等限制仍在，不能声称稳定知识提升。完整结果和案例见[实验结果](06-results.md)。161/161 项最终测试通过，含 6 项手册测试，9 项 CPU 验收回归也已通过。53 个发布文件摘要校验与三份报告再生成通过，网页真实基座与 qkvo-r8 推理已验收，详见[最终测试日志](../experiments/acceptance/unit-tests.txt)、[发布核验](../experiments/acceptance/release-verification.json)和[验收记录](07-acceptance.md)。没有完整预训练、云端 CI 或 Linux GPU 实跑结论。
