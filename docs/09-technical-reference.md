# MiniMind CSLab 技术参考

本文面向源码阅读、接口集成和实验复核，整理现有实现的模块边界、数据流、算法、配置、HTTP 契约及交付方式。项目定位见[项目书](01-project-book.md)，结构导读见[架构说明](02-architecture.md)，选择规则见[实验协议](03-experiment-protocol.md)，历史实施过程见[开发记录](04-development-process.md)。演示材料、首轮结果、验收与第二轮优化分别见[第 05 章](05-demo-and-interview.md)、[第 06 章](06-results.md)、[第 07 章](07-acceptance.md)和[第 08 章](08-optimization-v2.md)。

本文依据当前源码与版本化实验产物编写，包含历史输入摘要核验、校准重放中的关联摘要处理，以及前端超时、工具标记和输入上限修正。问题处理过程见[开发日志](10-development-log.md)，后续优化与证据边界见[多维复核](11-review-and-roadmap.md)。

主候选仍为验证集预选的 `qkvo-r8`。主测试准确率为 **19/72，即 26.39%**。归档校准温度为 `8`，接受阈值为 **`null`**，测试接受数为 `0`，覆盖率为 **0**。知识准确率没有因共享 prefill、温度缩放或页面置换工具而提高。对应证据为[主测试汇总](../experiments/local-3060-v1/test-report/summary.json)和[校准报告](../experiments/optimization-v2/calibration/report.json)。

## 1. 系统边界与代码地图

### 1.1 源码目录是当前支持的运行入口

核心包为 `minimind_lab`。运行时还需要包外的 `vendor/minimind/model/`、`data/` 和 `web/` 资源。当前按源码目录运行和复现，命令从仓库根目录执行。独立 wheel 的资源打包尚未验收，不能依据 `pyproject.toml` 中声明了包名就声称安装 wheel 后具有完整功能。

上游模型结构、tokenizer 和基础权重具有独立来源。[vendor 来源记录](../vendor/minimind/provenance.json)与[第三方说明](../THIRD_PARTY_NOTICES.md)记录来源和许可。本项目以已有 full SFT 基座进行领域适配，没有在此完成从零预训练或全量 SFT。

### 1.2 数据、模型与评测模块

- [data.py](../minimind_lab/data.py)定义主数据字段、提示词、确定性题族切分、构建和审计。它只依赖 Python 标准库。
- [runtime.py](../minimind_lab/runtime.py)加载本地模型与 tokenizer，构造监督张量，管理精度、摘要和环境记录。
- [lora.py](../minimind_lab/lora.py)负责目标层注入、基座冻结、A/B 导出、严格加载和一次性合并。
- [training.py](../minimind_lab/training.py)负责监督 token 加权训练、验证 NLL、最佳 adapter 和 epoch 边界恢复。
- [evaluate.py](../minimind_lab/evaluate.py)保留首轮选项评分与独立 greedy 生成，负责模型身份检查及逐题记录。
- [metrics.py](../minimind_lab/metrics.py)和[report.py](../minimind_lab/report.py)消费已有预测，计算题族区间和配对差值，生成离线报告。
- [run_experiments.py](../scripts/run_experiments.py)串行编排三组配置，检查完成状态，在测试前写入选择记录。

### 1.3 第二轮模块

- [fast_inference.py](../minimind_lab/fast_inference.py)通过 vendor 公开 forward 共享 prefill，复用 logits 和 GQA KV cache。
- [calibration.py](../minimind_lab/calibration.py)用历史 validation 的四选项分数拟合温度与接受阈值，并提供只接收分数的推理策略。
- [evaluate_calibration.py](../scripts/evaluate_calibration.py)核对历史预测身份，冻结策略后报告 test 指标。该脚本不运行模型。
- [paging.py](../minimind_lab/paging.py)实现 FIFO/LRU、独立朴素参考与探索性挑战集。
- [assisted.py](../minimind_lab/assisted.py)限制结构化工具请求，对两套求解器的完整轨迹进行交叉核验。
- [assistant_demo.py](../minimind_lab/assistant_demo.py)集成共享 prefill、校准采信状态、模型处理名额和工具 HTTP 接口。

### 1.4 旧演示和新工作台独立启动

旧入口 `python -m minimind_lab.demo` 提供 [web/index.html](../web/index.html)，默认调用 `evaluate.predict_one`。新入口 `python -m minimind_lab.assistant_demo` 提供 [web/assistant.html](../web/assistant.html)，默认调用 `fast_inference.predict_one`，并增加 `reliability` 与 `/api/tool/paging`。两个入口都必须传 `--weights`。

新服务继承旧服务的 HTTP 校验与模型管理基础设施。代码复用不意味着两个进程共享驻留模型、锁或运行状态。旧入口不会自动切换为工作台，旧入口也没有页面置换工具路由。两个服务默认都使用端口 `8765`，同时运行时需为其中一个指定其他端口。

## 2. 数据契约与端到端流向

### 2.1 主数据字段

每行 JSONL 必须包含以下字段，具体检查由 `data.load_rows` 与 `audit_dataset` 执行。

| 字段 | 含义与约束 |
| --- | --- |
| `id` | 唯一题目 ID，用于逐题追踪和配对 |
| `family_id` | 命名场景族 ID，同族变体整体分配到一个 split |
| `topic` | 八个固定计算机系统主题之一 |
| `question` | 非空题干 |
| `choices` | 恰好包含 A/B/C/D，选项在规范化后互不重复 |
| `answer` | A/B/C/D 中的一个大写字母 |
| `rationale` | 审阅用解析，不进入模型提示词 |
| `source_ids` | 非空且无重复的来源 ID 列表 |
| `split` | `train`、`validation` 或 `test` |

主数据有 96 个命名场景族，每族三个变体，共 288 行。每主题 12 族，按 `42:split:{family_id}` 的 SHA256 排序，在主题内部按 7/2/3 族分配。train 为 168 行、56 族，validation 为 48 行、16 族，test 为 72 行、24 族。三份数据的 A/B/C/D 全局均衡，完整分布和摘要见[数据 manifest](../data/manifest.json)。

审计检查字段、ID、命名空间、题族交集、规范化题干、选项、来源、数据清单与确定性重建结果。结构审计不能证明标签知识正确，也不能排除语义或预训练污染。数据由 AI 编写并经过二次 AI 审阅，尚无独立人类专家全面验证，见[数据卡](../data/DATA_CARD.md)。

### 2.2 训练、选择和报告流

```text
data/families.json + sources.json + 固定生成规则
  -> train.jsonl / validation.jsonl / test.jsonl
  -> render_prompt -> chat_prefix
  -> prefix + answer + EOS
  -> 只监督 answer 与 EOS
  -> 干净基座 + LoRA A/B -> 训练与 validation NLL
  -> adapter.pt + adapter.json + latest.pt + history.json
  -> 三候选完成性与身份检查 -> selection.json
  -> 冻结候选的逐题评测 -> likelihood / generation JSONL
  -> summarize / compare -> summary.json / summary.md / index.html
```

`render_prompt` 只消费题干与四个选项。`answer` 在训练编码阶段追加，评测时由评分侧读取。`rationale`、来源、split 和题族字段不会被拼入提示词。test 可以进入结构与摘要审计，其标签不进入参数更新或模型选择。

### 2.3 工作台和工具流

```text
模型表单 -> POST /api/predict
  -> HTTP 与字段检查 -> 单模型处理名额
  -> 按需加载 base 或 adapter -> 共享 prefill 与 greedy
  -> 公开结果字段检查 -> 模型身份匹配 -> 校准与 accepted
  -> 候选字母、原文、两套概率、采信状态

工具表单 -> POST /api/tool/paging
  -> HTTP 检查 -> 工具处理名额 -> 结构化参数检查
  -> 不可变输入快照 -> solve_paging + naive_reference
  -> 两套结果和每步字段核验 -> verified-tool 完整轨迹
```

工具链路不读取模型、权重、数据集标签或网络。校准离线流程只读取已归档预测，既不训练模型，也不生成新的模型答案。

## 3. 模型加载与张量约定

`runtime.load_model` 构造 `MiniMindConfig(hidden_size=768, num_hidden_layers=8, use_moe=False)`，严格加载可信本地 state dict。vendor 默认词表为 6400，query heads 为 8，KV heads 为 4，head dimension 为 96。代码只兼容删除两个可重算的历史 RoPE buffer 名称，其他缺失或多余权重键由 strict load 拒绝。

输入 ID 的形状为 `[B,T]`，embedding 输出为 `[B,T,768]`。每层按 Pre-Norm 残差结构执行注意力和门控前馈。q/o 权重形状为 `[768,768]`，k/v 为 `[384,768]`。Q/K 逐头归一化并应用 RoPE，缓存保存扩展到 query heads 之前的 K/V。前馈计算为 `down_proj(SiLU(gate_proj(x)) * up_proj(x))`。结构依据为[vendor 模型源码](../vendor/minimind/model/model_minimind.py)。

基础参数保持 float32，CUDA 的 float16/bfloat16 通过显式 autocast 使用。`--dtype bfloat16` 不意味着所有参数均以 bfloat16 存储。CPU 路径要求 `float32`，CUDA 不可用或设备不支持 bfloat16 时显式失败。tokenizer 由本地路径加载，使用 `local_files_only=True` 和 `trust_remote_code=False`。

`encode_example` 为 prefix labels 填充 `-100`，保留答案与 EOS。`collate_examples` 在右侧 padding，padding labels 为 `-100`，attention mask 为零。超出 `max_length` 直接报错，代码不静默截断题干、选项或答案。训练自行计算 loss 时先移除 batch 中的 labels，再执行一次 causal shift，避免与 vendor 内置 loss 重复位移。

## 4. LoRA 算法与生命周期

### 4.1 低秩支路

对 `[d_out,d_in]` 的基座权重 W，`LoRALinear` 注册 A 与 B 两个可训练参数。A 的形状为 `[r,d_in]`，B 为 `[d_out,r]`。

```text
s = alpha / rank
y = base(x) + s * linear(linear(dropout(x), A), B)
W_merged = W + s * B @ A
adapter_parameter_count = r * (d_in + d_out)
```

A 使用 Kaiming uniform 初始化，B 初始化为零，因此初始旁路输出为零。首步 A 梯度可能为零，B 更新后 A 才能获得非零梯度。注入时冻结所有既有参数并清除残留梯度，包含目标层以外的参数和 bias。

### 4.2 显式目标与参数量

`inject_lora` 要求 targets 为非空 tuple，按完整路径或带点边界的模块后缀匹配。`k_proj` 可以匹配 `layers.0.self_attn.k_proj`，不会误匹配 `other_k_proj`。目标必须命中 Linear，缺失、重叠目标和被多路径共享的模块会在替换前拒绝。该规则覆盖 GQA 的矩形 k/v。

三组配置的 `alpha/rank` 都为 2。qo-r4 适配 q/o，rank 为 4，alpha 为 8，新增 98,304 参数。qo-r8 的 rank 为 8，alpha 为 16，新增 196,608 参数。qkvo-r8 适配 q/k/v/o，rank 为 8，alpha 为 16，新增 344,064 参数。数值可在三个[配置文件](../configs/qkvo-r8.json)和对应的[训练清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json)中核对。

qo-r8 与 qkvo-r8 同时改变位置和参数预算，不能单独归因于 k/v 的贡献。

### 4.3 保存、加载与合并

`adapter_state_dict` 导出命名为 `<完整模块路径>.A` 和 `.B` 的独立 CPU 张量副本。加载要求完整键集合、精确形状、稠密且已分配的有限浮点张量，并检查 dtype 转换后仍有限。全部验证与转换完成后才复制到参数，减少部分写入风险。

推理加载还检查基座摘要、adapter 摘要、vendor/tokenizer/LoRA 兼容摘要，以及注入返回的完整目标路径。adapter 张量文件与相邻 `adapter.json` 必须配套。alpha 位于 JSON 中，它决定增量缩放，只有张量文件摘要不足以标识实际加载配置。

`merge_lora` 先计算所有合并结果，拒绝非有限结果、共享基座存储和训练态有效 dropout。半精度权重的增量在 float32 中累计，再转换回基座 dtype。合并后包装层被普通冻结 Linear 替换，该模型对象不能再次注入、合并或导出/加载 adapter。正式第二轮推理继续加载已有 adapter，没有为了加速重新训练或合并权重。

## 5. 训练、恢复与配置

### 5.1 监督 token 加权累积

`token_loss` 对 `logits[:, :-1]` 与 `labels[:, 1:]` 做交叉熵，使用 `ignore_index=-100` 和 `reduction='sum'`，返回 loss 总和与监督 token 数。每个累积窗口执行以下次序。

1. 累加各 micro-batch 的 loss 和及有效 token 数，分别反向传播。
2. 在窗口结束或 epoch 的尾窗口执行 `scaler.unscale_`。
3. 用窗口实际监督 token 总数除梯度。
4. 检查并裁剪梯度，设置当前学习率。
5. 执行 optimizer step、scaler update 和清空梯度。

目标为 `sum(loss_sums) / sum(supervised_tokens)`。尾窗口不满八个 micro-batch 时沿用实际 token 总数。validation 也汇总 token loss 与数量后求比值，不平均各 batch 的均值。

优化器为 AdamW，weight decay 为 `0.01`。学习率先线性 warmup，之后 cosine 衰减到峰值的约 0.1。CUDA float16 启用 GradScaler，bfloat16 路径不启用该缩放器。非有限 loss 或梯度会显式失败。

### 5.2 训练 JSON

以下为 qkvo-r8 的实际配置。训练器要求键集合精确匹配，未知或缺失字段会失败。

```json
{
  "name": "qkvo-r8",
  "seed": 42,
  "rank": 8,
  "alpha": 16.0,
  "targets": ["q_proj", "k_proj", "v_proj", "o_proj"],
  "dropout": 0.0,
  "epochs": 3,
  "batch_size": 1,
  "accumulation_steps": 8,
  "max_length": 384,
  "learning_rate": 0.0003,
  "warmup_ratio": 0.1,
  "grad_clip": 1.0,
  "dtype": "bfloat16"
}
```

`name` 标识实验，`seed` 固定初始化与次序，`targets/rank/alpha/dropout` 控制 LoRA。`epochs/batch_size/accumulation_steps` 决定更新预算，`max_length` 限制完整训练输入，其他标量控制优化与精度。正式三配置均完成 3 轮、63 次更新和 1,008 个监督 token，见[执行记录](../experiments/local-3060-v1/execution.json)。

### 5.3 检查点和选择

`adapter.pt` 保存最低 validation answer+EOS token NLL 的 adapter，`adapter.json` 保存配置、基座/adapter/数据摘要、兼容摘要、epoch、NLL 和目标路径。`latest.pt` 保存最新 epoch 的 adapter、优化器、scaler、epoch、global step、最佳值、history 与 Python/Torch/CUDA RNG。最佳 adapter 与最新恢复状态可能对应不同 epoch。

恢复检查配置、三份数据摘要、基座、训练源码以及最佳 adapter 的完整性。支持范围为完整 epoch 边界，没有任意 micro-batch 中断恢复承诺，也没有多文件发布事务保证。CPU tiny model 测试覆盖 dropout 0.15 和不完整累积尾窗口，真实 GPU qo-r4 完成过首轮停止后续训。真实 GPU 没有另跑不中断逐位对照。

单组以严格小于比较更新最佳 NLL，平局保留较早 epoch。三候选之间按 qo-r4、qo-r8、qkvo-r8 的固定顺序处理 NLL 平局。编排先确认候选全部完成及身份一致，再写 `selection.json`，随后执行 test。已选 qkvo-r8 的验证 NLL 四舍五入为 `0.711422`，完整值以[选择记录](../experiments/local-3060-v1/selection.json)为准。qo-r8 的 test 分数较高不改变主候选。

### 5.4 第二轮配置的作用

[optimization-v2.json](../configs/optimization-v2.json)登记 greedy 预算 6、validation 三轮计时、每实现两次预热、分数容差 `1e-5`、121 点温度网格、至少 8 个接受题族和至少 0.8 经验准确率，以及工具资源上限。离线核验脚本检查这些协议。服务与算法中的默认值和常量仍以对应 Python 实现为准，不能假定修改这个 JSON 会动态改变运行逻辑。

## 6. 选项评分与共享 prefill 推理

### 6.1 首轮推理语义

`evaluate.predict_one` 使用统一 chat prefix，对末位置 logits 做 float32 全词表 `log_softmax`，提取四个单 token 字母的 log probability。`prediction` 取最高分，平局按 A/B/C/D 顺序。EOS 不计入选项评分。

生成单独调用 vendor `generate(do_sample=False, use_cache=True)`，每步在完整词表选择最大 token。生成文本清理两端空白后，只允许一个大写 A/B/C/D 和零个或一个结尾标点 `。`、`.`、`!`、`！`。其他文本记为 `INVALID`，不能搜索解释中的第一个字母。生成关闭时为 `DISABLED`。

首轮两次调用重复处理提示。旧演示和归档模型评测保留这一入口，第二轮使用它作为同模型对照。

### 6.2 优化算法

`fast_inference.predict_one` 的核心过程如下。

```python
outputs = model(
    input_ids=prompt_ids,
    past_key_values=None,
    use_cache=True,
    logits_to_keep=1,
)
logits = outputs.logits[0, -1]
cache = outputs.past_key_values
scores = logits.float().log_softmax(-1)
# 提取 A/B/C/D 分数后，复用同一 logits 选择首个生成 token
next_token = logits.argmax()
# 后续 forward 仅输入新增 token，并继续传入 cache
```

`logits_to_keep=1` 只减少 lm_head 的位置投影，完整提示仍经过模型上下文计算。首次 logits 同时服务于评分和第一个 greedy token，后续增量计算复用每层 cache。cache 只存在于当前请求中。

函数要求 batch 1、所有模块已处于 eval 态、模型参数与 buffer 位于指定设备。每层 cache 必须是 K/V 对，形状为 `[1,已处理长度,KV头数,head_dim]`。还检查模型配置、token ID、互不相同的四个答案 token 和全词表分数有限性。它使用 `torch.inference_mode()`，不替调用方切换模型模式。

`greedy_tokens` 为 0 至 32 的整数，拒绝布尔值。实验窗口要求 `prefix_length + max(greedy_tokens,1) <= 512`，默认六 token 时 prefix 最多 506。还检查实际需要 forward 的位置不超模型 context。EOS 计入预算和 `token_count`，解码时可以隐藏 EOS。无约束 greedy 的平局保持最小 token ID 语义。

### 6.3 返回字段与等价条件

函数返回候选 `prediction`、原始 `option_scores`、生成原文 `output`、`generation_prediction`、`prompt_tokens`、`token_count` 和两个阶段耗时。优化函数另有 `implementation`、`generation_mode`、`total_latency_ms`、`tokens_per_second`、`timing_scope`。HTTP 通过白名单选取公开字段，不会自动透传函数返回的全部内容。

[benchmark_inference.py](../scripts/benchmark_inference.py)要求候选、生成原文、生成解析、prompt token 数与生成 token 数完全一致，四项有限分数最大绝对误差不超过 `1e-5`。CPU 的[真实小型 vendor 回归](../tests/test_fast_inference.py)还比较原始生成 token。输出等价只证明已测输入下的实现行为保持，不证明答案正确。

## 7. 校准与候选采信算法

### 7.1 条件概率与温度

校准只对原始四项 scores 运算。设最高 score 为 m，稳定计算为

```text
p_T(c) = exp((score(c) - m) / T) / sum_j exp((score(j) - m) / T)
confidence = max_c p_T(c)
```

分布只在给定 A/B/C/D 内归一化。正温度保持 score 排序及原平局顺序，因此不会改变候选字母与准确率。输入必须为恰含四个字母的有限数值映射，布尔值不能代替分数，温度必须为正。

拟合将 validation 行按 ID 排序，在 0.25 至 8 的固定 121 点对数网格上最小化四选项条件 NLL，精确平局选择较小温度。NLL 使用稳定 log-sum-exp，概率下溢时不通过裁剪伪造有限目标，无法表示的 NLL 显式失败。

### 7.2 阈值选择

候选数值阈值包含 0、1 和所有不同的校准后 validation confidence，并另记录 `null` 全拒绝项。数值阈值采用 `confidence >= threshold`。接受集合必须覆盖至少 8 个不同 `family_id`，且按样本加权的经验准确率至少为 0.8。实现用 `correct_count * 5 >= accepted_count * 4` 判断准确率条件。

合格候选中选择接受行数最多的一项，平局选择较小阈值。全部不合格时选择 `threshold=null`。此时所有模型候选仍然展示，`accepted=false`，不把接受部分准确率或风险填成 0 或 100%。非空 test 覆盖率为 0，选择性准确率和风险为 `null`。

### 7.3 策略 artifact 与模型身份

`calibration.json` 记录 `schema_version`、`model`、`base_sha256`、`adapter_sha256`、`adapter_metadata_sha256`、`dtype`、`scope`、`temperature`、`threshold`、`fit`、`refusal`、`provenance` 和限制。`fit` 保存 validation ID/题族、输入摘要、网格及全部温度评估，`refusal` 保存候选阈值表和选择结果。

加载检查 schema、摘要格式、scope、固定网格、NLL 最优温度、阈值计数与经验指标的一致性。服务应用策略前，还要求模型名、基座摘要、adapter 摘要、相邻 adapter JSON 摘要、dtype 一致，并要求 CUDA 运行条件。服务加载前计算文件摘要和文件状态，加载后比较状态。摘要身份不匹配时不应用该策略。

匹配状态为 `calibrated`，没有策略或身份不匹配时为 `unavailable`，此时校准概率和温度为 `null`，`accepted=false`。格式损坏的策略会使启动失败。base 不套用 qkvo-r8 策略，修改旁车中的 alpha 也不能继续沿用原身份。

离线脚本先核对 validation 数据、预测、metadata、选择记录和 adapter 旁车身份，再拟合并在内存中序列化冻结策略，之后才读取 test 标签。validation/test 的 ID 和题族都必须隔离。生成脚本对七个历史输入逐项核对归档摘要，离线验证器对依赖的十一个历史文件核对摘要。两者同时保留数据、身份与记录字段的语义检查。

重放时先严格核对保存报告与重放报告各自绑定的实际策略文件 SHA256，再允许两份数值等价的策略具有不同字节摘要。只有 JSON 浮点数适用 `1e-12` 容差，字符串、来源摘要、字段类型与 Markdown 仍严格比较。旧校准文件和对应源码保存在[复核前记录](../experiments/optimization-v2/acceptance/calibration-before-review/README.md)。[重建记录](../experiments/optimization-v2/acceptance/calibration-rebuild.json)确认新旧统计和策略相同，仅来源记录更新。

### 7.4 已归档结果

归档策略在 48 行、16 族 validation 上得到 `T=8`，达到网格上边界。没有继续扩大网格，也没有依据 test 重新选温度。测试报告为 72 行、24 族。

| 指标 | 原始 T=1 | 校准 T=8 |
| --- | --- | --- |
| 四选项条件 NLL | 1.400007363 | 1.385755365 |
| 四类总和 Brier | 0.757415484 | 0.749745414 |
| 10 等宽区间 ECE | 0.044988185 | 0.006764605 |
| 候选正确数 | 19/72 | 19/72 |

Brier 对四类平方误差求和后按行平均，ECE 使用十个等宽区间，左闭右开，最后一区间包含 1。全部 72 行校准 confidence 落在 0.2 至 0.3 区间，较低 ECE 应结合接近均匀的分布和低准确率解读。最终阈值 `null`，接受行与题族数均为 0，覆盖率 0，选择性准确率与风险均为 `null`。

validation 已参与模型选择，又被用于温度和阈值选择，存在适应性。至少 8 族与 80% 是经验条件，不构成总体或上线风险保证。指标依据为[版本化校准报告](../experiments/optimization-v2/calibration/report.json)。

## 8. FIFO/LRU 工具及完整轨迹核验

### 8.1 请求边界

`assisted.solve_request` 只接受普通 dict，必须且只能包含 `algorithm`、`frame_count` 和 `references`。算法为大写 `FIFO` 或 `LRU`，页框数为 1 至 32 的整数，引用串为包含 1 至 256 个页号的 list，页号为 0 至 1,000,000 的整数。布尔值和浮点数不被接受。

直接调用 `paging.solve_paging` 的底层接口更宽松，例如可以处理空引用串。HTTP 工具应以 `assisted.solve_request` 的边界为准。工具不从题干推断算法、页框或引用串。

### 8.2 两套求解器

主 FIFO 使用 deque 和 set。命中保持装入次序，缺页且满框时淘汰队首。主 LRU 使用 OrderedDict，命中将页面移到最近使用端，满框缺页时淘汰最久未使用端。页框初始为空，首次装入计缺页。

朴素参考 FIFO 根据装入时间选择受害页，LRU 扫描引用历史查找最近一次访问位置。两套实现共享输入校验与冻结数据类，策略更新的实现路径不同。主策略更新具有期望常数开销，完整轨迹还需复制和排序驻留集合，不能将包含轨迹输出的总成本写为纯 O(n)。

工具先将输入 list 复制为 tuple，再把相同快照交给两个求解器。`_snapshot` 检查结果类型、算法、页框数、引用串、缺页范围、轨迹长度和每步字段。驻留集合必须等于策略顺序排序后的结果，不允许重复页，当前访问页必须驻留，淘汰页必须满足状态约束，缺页数必须等于未命中步数。最后比较两套快照的全部字段。

成功结果包含 `mode='verified-tool'` 和 `verification.passed=true`。求解器异常、结构损坏或逐步不一致均抛出 `ToolVerificationError`，接口不返回已核验结果。交叉核验的范围受共享数据类和校验逻辑限制，没有形式化证明结论。

### 8.3 工具结果字段

顶层字段包括 `version`、`mode`、`algorithm`、`frame_count`、`references`、`faults`、`hits`、`steps`、`explanation` 和 `verification`。每步恰有以下六个业务字段。

```json
{
  "index": 1,
  "page": 1,
  "hit": false,
  "evicted": null,
  "resident_pages": [1],
  "policy_order": [1]
}
```

`index` 从 1 起，`resident_pages` 按页号升序，`policy_order` 从下一淘汰候选排到最新页。`verification` 包含 `passed`、`method`、`solver`、`reference`、`steps_checked` 和 `details`。页面可以额外显示第 0 步初始状态，该步骤不属于服务返回轨迹。

独立挑战为 120 行、60 族。基座和主候选均为 30/120，参考求解器为 120/120，见[挑战报告](../experiments/local-3060-v1/challenge-report/summary.json)。已有工作台 HTTP 验收的 120 个工具请求也全部匹配挑战标签，标签只由验收端用于评分，见[live-http.json](../experiments/optimization-v2/acceptance/live-http.json)。工具成绩独立于模型知识准确率。

## 9. HTTP API 参考

### 9.1 路由和通用传输

服务使用标准库 ThreadingHTTPServer，只绑定 IPv4 `127.0.0.1`。路由对 `self.path` 做精确比较，不能假定带查询参数的路径也会匹配。

| 方法与路径 | 响应内容 |
| --- | --- |
| `GET /` | 对应入口的独立 HTML 页面 |
| `GET /api/models` | 配置的模型名、当前驻留模型、设备与 dtype |
| `GET /api/examples` | test 样例的公开字段投影 |
| `POST /api/predict` | 实际模型候选与生成，新工作台附校准状态 |
| `POST /api/tool/paging` | 新工作台的结构化页面置换工具 |

POST 要求单个有效 `Content-Length` 和 UTF-8 `application/json`，最大请求体为 16,384 字节。传输编码和压缩请求体被拒绝，重复 JSON key、非有限数值、非法 UTF-8、缺失字节也会失败。连接读取超时为 10 秒，该常量不能解释成模型计算时限。

Host 必须精确匹配服务给出的 `127.0.0.1:端口`，端口 80 另允许不带端口的 Host。Origin 存在时要求同源，Sec-Fetch-Site 存在时只允许 `same-origin` 或 `none`。响应设置 no-store、内容类型、连接关闭及 CSP 等头，主页每次注入新的 nonce。此处描述的是已实现校验，本地演示没有生产鉴权或公网部署验收。

### 9.2 模型列表和样例

`GET /api/models` 的字段为 `models`、`current_model`、`device`、`dtype` 和 `weights_available`。未加载时 `current_model=null`。`weights_available` 只说明指定基座文件存在，不证明 adapter 存在、模型可加载或 GPU 可用。客户端只能发送注册模型名，不能通过 HTTP 指定文件路径。

`GET /api/examples` 返回 `{"examples":[...]}`，每行只含 `id`、`topic`、`question` 和 `choices`。接口读取 `test.jsonl`，不暴露标准答案、解析或来源。题库缺失或损坏返回 503，手动输入不依赖题库读取成功。

### 9.3 模型请求

请求必须且只能包含以下三个字段。

```json
{
  "model": "qkvo-r8",
  "question": "页框初始为空时，首次装入一个页面是否计缺页？",
  "choices": {
    "A": "计一次缺页",
    "B": "计两次缺页",
    "C": "不计缺页",
    "D": "只在命中时计缺页"
  }
}
```

`model` 为 `base` 或启动参数注册的名称。名称长度 1 至 64，首字符为字母或数字，其余可含字母、数字、下划线和连字符。注册 adapter 时名称不能为 `base`，也不能重复。

题干为非空文本，最长 2000 字符。每项最长 500 字符，choices 恰含四个键，strip 后选项互不相同。除换行、回车、制表符外的低位控制字符被拒绝。字符限制与 token 窗口分别检查，满足字符上限仍可能因完整提示超过 512 token 窗口而失败。

成功响应的核心字段含义如下。

- `model` 与 `prediction` 分别为模型名和选项排序候选。
- `option_scores` 是四个字母的原始全词表 log probability。
- `option_probabilities` 是原始 scores 在四项内以 T=1 归一化的展示值。
- `output` 保留 greedy 原文，`generation_prediction` 为字母、`INVALID` 或 `DISABLED`。
- `token_count` 包括生成 EOS，`prompt_tokens` 为完整 chat prefix token 数。
- `latency_ms`、`generation_latency_ms` 为推理阶段耗时，后两节给出范围。
- `load_time_ms` 为本次模型加载耗时，同模型复用时为 0。
- `wall_time_ms` 为模型管理器记录的处理耗时，包含本次加载。

新工作台额外返回 `implementation`、`timing_note` 和 `reliability`。默认实现标识为 `shared_prefill_kv_v1`。`reliability` 的字段为 `status`、`probabilities`、`temperature`、`accepted`、`policy_model`、`scope` 和 `reason`。HTTP 没有直接透传策略的 `threshold` 字段，阈值应从策略 artifact 查阅。

原始 `option_probabilities` 与 `reliability.probabilities` 具有不同温度。身份不匹配时后者为 `null`。`accepted=false` 仍然返回真实候选和原文，不能把它解析为没有进行推理。`status='calibrated'` 也不等于 `accepted=true`。

### 9.4 工具请求

```json
{
  "algorithm": "FIFO",
  "frame_count": 3,
  "references": [1, 2, 3, 1, 4]
}
```

该输入共有 4 次缺页、1 次命中。FIFO 在访问页 1 时不更新队列，最后访问页 4 淘汰页 1，最终策略顺序为 `[2,3,4]`。完整响应结构按第 8 节读取。这里只给出算法示例，不作为额外模型评测结果。

### 9.5 状态码与错误体

业务异常返回 JSON 对象，形状为 `{"error":"可读错误信息"}`。不能依赖错误文本稳定不变，也不能从通用提示反推唯一根因。

| 状态码 | 已实现触发条件 |
| --- | --- |
| 200 | 页面、列表、样例、推理或工具成功 |
| 400 | 字段集合、类型、取值、JSON、长度头、控制字符或工具范围不合法 |
| 403 | Host、Origin 或 Sec-Fetch-Site 校验失败 |
| 404 | 未知路径，包含旧服务上的工具路径 |
| 405 | 已知接口使用了不支持的方法 |
| 408 | 已进入请求体读取后发生读取超时 |
| 411 | 缺少 Content-Length |
| 413 | 请求体超过 16 KiB |
| 415 | Content-Type 或字符集不符合要求 |
| 422 | predictor 抛出 ValueError，包括超长输入等约束失败 |
| 429 | 新工作台的模型或工具处理名额已满 |
| 500 | predictor 公开结果格式错误或未预期的服务异常 |
| 503 | 页面/题库不可读、服务关闭、模型加载或执行失败、工具核验失败 |

训练态、非有限 logits 或 cache 结构错误也可能通过 ValueError 映射到 422。页面提示主要引导缩短输入，具体原因仍需查看终端。模型加载阶段的异常映射到 503。无匹配校准策略属于成功响应中的 `unavailable`，不会单独返回错误状态码。

### 9.6 驻留状态与并发

模型管理器同一时间只保留一套模型。首次请求或切换名称时释放旧模型，加载新模型后推理，同名后续请求复用当前模型。关闭服务会释放引用，CUDA 已初始化时清理缓存。

旧管理器用锁串行处理模型工作。新管理器在外层增加容量为 1 的非阻塞 semaphore，已有模型工作时立即返回 429。工具有独立容量为 2 的 semaphore，在 finally 中释放，失败也归还名额。线程化 HTTP 不代表 GPU 并发推理。模型列表 describe 仍读取同一管理器锁，可能等待正在进行的模型工作。

## 10. 性能证据与统计报告

### 10.1 计时范围

优化函数的 `latency_ms` 包括共享 cached prefill、float32 全词表 log-softmax、结果检查及分数传回主机。`generation_latency_ms` 从已有 logits 开始，包含 token 选择、增量解码、EOS/cache 检查和 token 传回主机。`total_latency_ms` 为两者之和，排除分词、输入校验/放置、文本解码和模型加载。

`tokens_per_second` 用含 EOS 的生成 token 数除两个模型阶段总秒数，生成关闭时为 0。旧实现的生成阶段包含第二次 prefill，不能单独比较两实现的 `generation_latency_ms` 来报告完整加速。

基准 `wall_ms` 包括一次完整 predict_one 及外层 CUDA 同步，覆盖分词、校验、模型计算、解码和解析，排除加载。网页 `wall_time_ms` 包含首次或切换模型的加载，另有客户端网络和渲染开销，两类 wall 不能互换。

### 10.2 配对协议和实测值

正式基准使用 validation 48 题，重复 3 轮，每实现预热 2 次，按题索引与重复轮次奇偶交替执行顺序。每个模型、每种实现有 144 条计时。主 test 72 题和挑战 120 题只进入该基准的等价检查，不进入性能汇总。

每模型等价对数为 `48*3+72+120=336`，覆盖 240 道不同题。base 与 qkvo-r8 合计 672 对全部通过，最大 score 误差为 0。重复 validation 不能算为新独立题。

qkvo-r8 的完整调用 wall p50 从 `71.47900 ms` 降至 `49.21350 ms`，中位数比值为 `1.45243`。base 从 `126.98375 ms` 降至 `112.35335 ms`，比值为 `1.13022`。证据分别为[qkvo-r8 summary](../experiments/optimization-v2/benchmarks/qkvo-r8/summary.json)和[base summary](../experiments/optimization-v2/benchmarks/base/summary.json)，同目录保存 timings、equivalence 和 artifact manifest。

正式环境为 Windows、Python 3.11.9、PyTorch 2.6.0+cu124、Transformers 4.57.6、CUDA 12.4、RTX 3060 Laptop 6 GiB，线程数为 4。两套模型输出长度不同且在不同时段测量，不从绝对耗时推导 adapter 本身更快。桌面负载、功耗和温度未受控，没有批处理、长上下文、生产 p95 或跨硬件保证。显存字段为当前进程 CUDA allocator 峰值，包含驻留模型。

### 10.3 指标和配对方向

`summarize` 要求单一 mode，非法预测保留在分母中并计错。总体准确率按行加权，主题宏平均对已出现主题等权。空输入的率、均值和区间为 `null`。

bootstrap 使用 seed 42 和 5,000 次整族有放回抽样，每个被抽中的 family 携带全部行，计算行加权准确率，再取插值 2.5%/97.5% 分位数。`compare(a,b)` 要求相同 ID 集合、答案、主题和题族，返回方向为 `b-a`，两模式复用相同题族抽样。

主候选相对 base 的差值为 +2.78 个百分点，配对 95% 区间为 −4.17 至 +9.72 个百分点，包含零。两者共同正确 7 题、共同错误 43 题，主候选改善 12 题、退化 10 题。区间没有覆盖训练随机性、标签系统错误或更高层共享概念相关性，不能证明稳定知识提升，也不能证明模型等价。

报告按 mode 分组，保存全量逐题审阅信息。HTML 对文本转义，CSV 的公式样式单元格增加前导单引号。报告只需已有预测和标准库，不重新运行模型。

## 11. 运行与复现命令

### 11.1 本机环境与离线检查

以下是命令参考。本次文档任务没有执行 GPU 测试、训练或真实模型服务。路径均为代码文字，本机资源不随源码归档分发。

```powershell
Set-Location -LiteralPath 'F:/looking work/minimind-lab'
$ProjectPython = 'E:/MiniMindProject/.venv/Scripts/python.exe'
$BaseWeights = 'E:/MiniMindProject/weights-pytorch/full_sft_768.pth'
$SelectedAdapter = 'runs/main/qkvo-r8/adapter.pt'
& $ProjectPython -B -m minimind_lab audit-data
& $ProjectPython -B scripts/build_paging_challenge.py --audit-only
& $ProjectPython -B scripts/verify_release.py
& $ProjectPython -B scripts/verify_optimization.py
```

主数据审计仅需标准库，挑战审计还使用本地 tokenizer。`verify_release.py` 核对首轮发布快照与三份报告再生成。`verify_optimization.py` 核对配对记录、计时汇总、身份与校准重放，不能重新证明历史 GPU 测量已经实际执行。[当前核验记录](../experiments/optimization-v2/acceptance/review-verification.json)确认 672 对已保存字段一致，更新来源后的三个校准文件重放逐字节相同。

CPU 测试可显式屏蔽 CUDA。运行者应记录所测试源码版本及日志，不将旧日志与新结果数量相加。

```powershell
$env:CUDA_VISIBLE_DEVICES = '-1'
& $ProjectPython -B -m unittest discover -s tests -v
```

如需在同一 PowerShell 会话继续使用 CUDA，应先恢复该环境变量的原值。

### 11.2 校准和报告重放

```powershell
& $ProjectPython -B scripts/evaluate_calibration.py --selected qkvo-r8 --output runs/reproduction-optimization-v2/calibration
& $ProjectPython -B -m minimind_lab.report --input experiments/local-3060-v1/test/base-likelihood.jsonl --input experiments/local-3060-v1/test/qkvo-r8-likelihood.jsonl --output runs/reproduction-optimization-v2/report --csv
```

校准输出目录必须尚不存在或为空，写出 `calibration.json`、`report.json` 和 `report.md`。已有正式目录用于阅读，复现应选择新的输出位置。报告示例只比较两个 likelihood 模式，不会重建全部八模式主报告。

### 11.3 新旧服务

```powershell
& $ProjectPython -B -m minimind_lab.assistant_demo --weights $BaseWeights --adapter "qkvo-r8=$SelectedAdapter" --device cuda --dtype bfloat16 --calibration experiments/optimization-v2/calibration/calibration.json --port 8765
```

访问 `http://127.0.0.1:8765/`。省略 `--calibration` 仍能启动模型服务，所有候选缺少匹配校准时不建议采信。工具接口无需加载模型，即使权重不可用仍可独立处理合法工具请求。CLI 仍要求提供 `--weights` 参数。

旧演示可以另开终端启动，显式传入权重并使用不同端口。

```powershell
& $ProjectPython -B -m minimind_lab.demo --weights $BaseWeights --adapter "qkvo-r8=$SelectedAdapter" --device cuda --dtype bfloat16 --port 8766
```

模型相关两个入口的 `--adapter` 都采用可重复的 `NAME=PATH`。基准脚本的 `--adapter` 只接受单个文件路径，不能混用格式。`--data` 指向题库目录，`--port` 允许 0 至 65535，0 由系统分配端口，实际地址以终端输出为准。

### 11.4 工具调用

```powershell
$PagingPayload = @{
    algorithm = 'FIFO'
    frame_count = 3
    references = @(1, 2, 3, 1, 4)
} | ConvertTo-Json -Compress
Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8765/api/tool/paging' -ContentType 'application/json' -Body $PagingPayload
```

前端展示服务返回的候选、采信状态、greedy 原文和工具轨迹。请求期限覆盖 fetch 和 JSON 读取，初始化与工具默认 10 秒，模型 120 秒。超时后恢复控件并提示后台可能继续计算，服务器没有因此获得取消推理的能力。展示工具结果前检查 `mode`、核验标记和步数，提交前执行后端同样的三项数值范围限制。对应[前端测试](../tests/frontend/workbench.test.cjs)实际执行页面函数和事件处理。

### 11.5 GPU 复现命令参考

以下命令会执行 GPU 工作，本次文档编写没有运行。输出目录应采用新的复现位置，保留正式记录。

```powershell
& $ProjectPython -B scripts/benchmark_inference.py --weights $BaseWeights --device cuda --dtype bfloat16 --repeats 3 --output runs/reproduction-optimization-v2/base
& $ProjectPython -B scripts/benchmark_inference.py --weights $BaseWeights --adapter $SelectedAdapter --device cuda --dtype bfloat16 --repeats 3 --output runs/reproduction-optimization-v2/qkvo-r8
```

需要重跑首轮矩阵时，使用下面的独立输出目录。该命令会训练三组配置、按 validation NLL 选型，再评测和生成报告。

```powershell
& $ProjectPython -B scripts/run_experiments.py --weights $BaseWeights --output runs/reproduction-v1 --device cuda --phase all
& $ProjectPython -B -m minimind_lab.training --weights $BaseWeights --config configs/qo-r4.json --output runs/recovery-reproduction-v1 --device cuda --stop-after-epoch 1
& $ProjectPython -B -m minimind_lab.training --weights $BaseWeights --config configs/qo-r4.json --output runs/recovery-reproduction-v1 --device cuda --resume
```

## 12. 测试映射与证据边界

### 12.1 数据、训练和 LoRA

- [test_data.py](../tests/test_data.py)覆盖规模、题族隔离、确定性构建、摘要、提示词排除审阅字段和损坏输入。
- [test_runtime.py](../tests/test_runtime.py)覆盖 padding/答案屏蔽、超长拒绝、尾窗口归一化、调度和 tiny model cache。
- [test_lora.py](../tests/test_lora.py)覆盖零初始增量、矩形投影、参数冻结、首步梯度、严格重载、原子校验、合并和重复操作。
- [test_training_resume.py](../tests/test_training_resume.py)用真实训练函数验证带 dropout 和尾窗口的 CPU 恢复等价。
- [test_acceptance_regressions.py](../tests/test_acceptance_regressions.py)覆盖完成性、证据覆盖保护、恢复身份、训练/评测元数据冲突和仅更新 adapter。

### 12.2 推理、校准和工具

- [test_evaluate.py](../tests/test_evaluate.py)覆盖原评分与生成分离、解析器和加载前身份检查。
- [test_fast_inference.py](../tests/test_fast_inference.py)覆盖真实小型 vendor logits/token 对照、单次 prefill、cache 复用、EOS、平局、预算、设备和异常。
- [test_benchmark_inference.py](../tests/test_benchmark_inference.py)覆盖分位数、等价字段、有限分数和执行中输入身份变化。
- [test_calibration.py](../tests/test_calibration.py)覆盖稳定概率、固定网格、阈值平局、题族计数、空接受集合、测试标签不改变决策和策略身份。
- [test_paging.py](../tests/test_paging.py)覆盖策略次序、独立参考、随机轨迹、LRU 容量性质和挑战完整性。
- [test_assisted.py](../tests/test_assisted.py)覆盖精确 schema、边界、小轨迹枚举、逐字段篡改及不访问文件/模型/网络。

### 12.3 服务、报告与交付

- [test_demo.py](../tests/test_demo.py)使用真实 loopback 连接和模型替身，覆盖公开字段、输入限制、HTTP 校验、模型切换与异常。
- [test_assistant_demo.py](../tests/test_assistant_demo.py)覆盖校准身份、alpha 变化、加载期间文件变化、全部候选不采信、工具独立运行与处理名额。
- [test_metrics.py](../tests/test_metrics.py)和[test_report.py](../tests/test_report.py)覆盖 mode 隔离、非法分母、整族重采样、配对方向、文本转义及 CSV。
- [test_release_verification.py](../tests/test_release_verification.py)和[test_optimization_verification.py](../tests/test_optimization_verification.py)覆盖归档身份、字段一致性、计时重算、证据覆盖和校准重放。
- [test_handbook.py](../tests/test_handbook.py)覆盖手册转义、图片嵌入、链接处理以及第 10、100 章的发现和生成。
- [test_package_source.py](../tests/test_package_source.py)在临时 Git 仓库测试 blob 打包、脏工作区拒绝、忽略文件排除、覆盖保护与损坏归档检测。

### 12.4 日志批次

首轮 161 项、第二轮既有 326 项，以及补充交付检查后的 337 项，是不同阶段的验收快照。[unit-tests.txt](../experiments/optimization-v2/acceptance/unit-tests.txt)记录第二轮最初 326 项通过，[followup-unit-tests.txt](../experiments/optimization-v2/acceptance/followup-unit-tests.txt)记录 337 项通过。最新修正的完整日志为 [review-unit-tests.txt](../experiments/optimization-v2/acceptance/review-unit-tests.txt)，各数量不跨阶段累加。52 项前端回归另存于[前端日志](../experiments/optimization-v2/acceptance/review-frontend-tests.txt)。

HTTP 替身测试、真实 GPU 离线评测、真实工作台 HTTP 验收与浏览器视觉检查具有各自证据。已有[browser.json](../experiments/optimization-v2/acceptance/browser.json)记录模型错例、FIFO 轨迹、滑块键盘操作和 390×844 视口。本轮获用户本机来源授权后的[浏览器复验](../experiments/optimization-v2/acceptance/review-browser-approved.json)核对当前工作台、390×844 窄屏、FIFO 下一步交互，以及整合手册的 11 章导航和新增三章。截图和单题模型请求不能替代统计准确率或性能基准。

## 13. 源码归档与可交付内容

### 13.1 从已提交 blob 打包

[package_source.py](../scripts/package_source.py)要求工作区通过 `git status --porcelain=v1 --untracked-files=normal` 的干净检查。默认 revision 为 `HEAD`，可用 `--commit` 显式指定。此条件来自打包脚本实现，文档编辑阶段不为生成归档擅自提交或清理其他工作。

```powershell
python scripts/package_source.py --output runs/deliverables/MiniMind-CSLab-optimization-v2-source.zip
```

脚本解析提交，使用 `git ls-tree -rz --full-tree` 枚举普通已提交文件，使用 `git cat-file --batch` 读取对应 blob。ZIP 内容来源为提交对象，不依赖工作树的换行转换。它拒绝符号链接、子模块等非普通文件条目及非法成员路径。

生成后重新读取 ZIP，要求成员名集合与 blob 集合相同、没有重复成员、每个成员字节都与对应 blob 一致，并执行 CRC 检查。ZIP 时间取提交时间，保存普通文件权限，在相同环境下可对同提交重复生成一致归档。压缩库和环境变化下的字节一致性不在这里扩展保证。

### 13.2 交付记录

归档旁边写出 `runs/deliverables/MiniMind-CSLab-optimization-v2-source.delivery.json`，已有 ZIP 或记录时拒绝覆盖。记录包含 `ok`、`commit`、`archive`、`archive_sha256`、`archive_bytes`、`file_count`、`all_members_equal_committed_blobs`、逐路径 SHA256 的 `files` 以及限制。记录本身在 ZIP 之外。

`.gitignore` 排除本机 `runs/`、虚拟环境、权重与 adapter 等未跟踪资源。打包只包含选定提交中的普通文件，不额外收集忽略资源，也不执行外部上传或 Git push。已提交文件是否在 ignore 规则中不会改变 blob 枚举行为，归档内容仍以实际提交为准。

`runs/main/qkvo-r8/adapter.pt`、基座权重和本机归档均只以代码路径记录。源码 ZIP 不携带这些本机资源。归档逐文件验证证明源码交付与提交一致，不代表依赖安装成功或 GPU 实验再现。实际 commit 与 ZIP 摘要由独立的交付 JSON 给出，避免在提交内部重复写入自身提交号。

### 13.3 手册与环境复现边界

[build_handbook.py](../scripts/build_handbook.py)发现名称匹配 `[0-9]{2,}-.+\.md` 的章节，按数字前缀排序，支持 10 和 100 等后续章节，并重写章节间链接。执行 `python scripts/build_handbook.py` 会写 `docs/handbook.html`。生成手册应与当前全部编号章节一并交付。

直接依赖固定为 PyTorch `2.6.0` 与 Transformers `4.57.6`，已测完整环境另存于[constraints-tested.txt](../environment/constraints-tested.txt)。[CI 配置](../.github/workflows/ci.yml)包含 Windows/Ubuntu CPU 流程，读取实际 requirements 与 constraints，并运行 [check_project_config.py](../scripts/check_project_config.py)检查直接依赖和源码资源。完整实验已测 Python 3.11。新的隔离环境联网安装、云端 CI 与独立 wheel 均未完成验收。

## 14. 已知限制与排查顺序

数据规模小、单训练 seed、AI 合成且尚无独立人类专家全面审阅，族间共享算法与基座预训练污染均未排除。模型只监督答案与 EOS，没有长解释正确性、真实考试、开放问答或通用助手质量证据。主候选知识准确率保持 19/72，温度和工具不改变这一事实。

校准复用已参与选择的 validation，温度达到网格上边界，阈值最终为 null。零覆盖没有提供非空接受集合的正确率，也不能表述为经验风险为零。模型身份不匹配时保留候选并返回未校准状态，不能冒用其他模型的概率。

性能证据只覆盖本机短提示、batch 1 和最多六个新 token。未验收多 GPU、Linux GPU、并发吞吐、长上下文或生产 SLA。HTTP 连接读取超时、前端请求期限和模型计算中断是不同机制，不能由其中一个推导另两个已实现。

遇到异常时先定位所属链路，再按以下顺序核对。

1. 输入错误先查 HTTP 状态、字段集合、字符上限、请求字节数和 token 窗口。
2. 模型 503 先查基座、adapter、相邻 JSON、设备与 dtype，再查终端异常。
3. `unavailable` 先查策略是否提供，再查模型名及三个文件摘要、dtype 和 CUDA 条件。
4. 工具 400 查结构与范围，工具 503 查两套求解器和完整轨迹核验。
5. 等价失败查逐题 equivalence、原文、token 数、四项分数及输入/源码身份，不继续使用该次速度结论。
6. 离线发布核验失败先保留当前证据，定位摘要、覆盖范围、metadata 与报告关联关系，使用最新核验记录确认实际失败阶段。
7. 打包失败查工作区是否干净、revision 是否存在、目标路径是否已使用，不能删除其他人的工作来满足打包条件。

全部运行结论应绑定源码、数据、权重配置和对应 artifact 版本。历史验收日志继续保留，最新验收与交付状态见[多维复核](11-review-and-roadmap.md)。
