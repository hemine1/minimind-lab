# MiniMind-CSLab 架构与代码导读

本文说明已执行系统的模块、张量路径与证据边界。本项目已完成三组 LoRA 训练、验证选型和四模式测试，接口约定见[项目约定](../CONTRACT.md)，实际证据见[开发流程](04-development-process.md)与[测试汇总](../experiments/local-3060-v1/test-report/summary.json)。

![MiniMind-CSLab 架构与验证边界](architecture.svg)

图中蓝色表示本项目负责的工程流程，灰色表示继承资源，橙色表示需要隔离的数据与选择边界。实线表示数据或产物流向，虚线表示元数据关联。图示对应本轮已执行的主流程，运行记录见[开发流程](04-development-process.md)。

## 1. 系统边界

系统以仓库根目录为命令执行位置，接受显式 `--weights` 参数和本地数据。模型与 tokenizer 从本地文件加载。核心包负责数据接口、LoRA、训练、评测和报告，第三方模型文件保持来源可追踪。

主数据流为题族定义、确定性构建、三份数据、统一提示词、基座或注入后的模型、逐题预测、统计报告。train 只进入优化器更新，validation 进入候选选择，test 在 `selection.json` 锁定后进入四模式最终评测。test 的 `answer` 由评分侧读取，`rationale` 与 `source_ids` 只供审阅。

本轮先完成数据审计和模块测试，再串行运行训练矩阵，按 validation NLL 保存选择记录，最后对四个锁定模式进行测试。报告读取已有预测，无需再次训练或加载模型。

## 2. 实现代码地图与归属

下表对应已执行流程。接口行为结合[161 项最终测试日志](../experiments/acceptance/unit-tests.txt)、[九项验收回归](audits/integration-review.md)和[运行清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json)核对。

| 位置 | 关键接口 | 实际作用与验证边界 |
| --- | --- | --- |
| [上游模型](../vendor/minimind/model/model_minimind.py) | `MiniMindConfig`、`Attention`、`MiniMindForCausalLM` | 上游结构，核对张量维度、causal shift 和 KV cache |
| `vendor/minimind/model/tokenizer.json`、`tokenizer_config.json` | 本地 tokenizer 与 chat template | 上游资源，记录摘要，A/B/C/D 均为单 token |
| [runtime.py](../minimind_lab/runtime.py) | `load_model`、`load_tokenizer`、`environment`、`source_hashes` | 本项目集成，严格加载、精度策略与离线资源 |
| 同上 | `chat_prefix`、`encode_example`、`collate_examples` | prompt/padding 屏蔽，答案与 EOS 有效，超长报错 |
| [data.py](../minimind_lab/data.py) | `load_rows`、`render_prompt`、`audit_dataset`、`build_dataset` | 本项目，字段、整族切分、确定性重建与去重 |
| [数据清单](../data/manifest.json)、[构建脚本](../scripts/build_dataset.py) | 版本化题族与固定种子构建 | 96 场景族、288 行，AI 编写并经二次 AI 审阅，尚无人类独立验证 |
| [lora.py](../minimind_lab/lora.py) | `LoRALinear`、`inject_lora`、`trainable_parameters` | 显式 qo/qkvo、矩形 k/v、冻结基座和重复注入拒绝 |
| 同上 | `adapter_state_dict`、`load_adapter_state_dict`、`merge_lora` | 严格键名、形状、有限值检查与合并生命周期 |
| [training.py](../minimind_lab/training.py) | `token_loss`、`normalize_gradients`、`train` | token 加权累积、尾窗口、epoch 恢复与 NLL checkpoint 选择 |
| [编排脚本](../scripts/run_experiments.py) | `verify_completed_run`、`main` | 完成状态与身份检查、固定平局规则、选型后测试、拒绝覆盖旧证据 |
| [evaluate.py](../minimind_lab/evaluate.py) | `predict_one`、`parse_generation`、`evaluate` | 两类逐题预测，输入隔离、同步计时与 adapter 身份校验 |
| [metrics.py](../minimind_lab/metrics.py)、[report.py](../minimind_lab/report.py) | `summarize`、`compare`、`build_report` | 整族重采样、配对差值、HTML 转义和离线报告 |
| [paging.py](../minimind_lab/paging.py) | FIFO/LRU 求解与挑战构建 | 独立实现交叉核验，test-only 探索性挑战 |
| [demo.py](../minimind_lab/demo.py)、[HTTP 测试](../tests/test_demo.py) | 本地模型管理和 HTTP 接口 | loopback HTTP 使用真实连接，测试中的模型调用使用替身 |
| [配置](../configs/qkvo-r8.json)、[环境约束](../environment/constraints-tested.txt)、[README](../README.md) | 固定矩阵、依赖与入口 | Windows 本机已测，未完成云端 CI 或 Linux GPU 实跑 |

## 3. 继承模型的前向路径

以下维度来自本地 vendored 配置，适用于 `hidden_size=768`、8 层、8 个 query heads、4 个 KV heads、每头 96 维的 dense 模型。运行时必须与权重结构一致。

设 batch 为 B、长度为 T、隐藏维度为 d。输入 ID 为 `[B,T]`，embedding 后为 `[B,T,768]`。每层执行两条 Pre-Norm 残差支路。

```text
h = x + Attention(RMSNorm(x))
y = h + FeedForward(RMSNorm(h))
```

在 `Attention.__init__` 中，PyTorch Linear 的权重按 `[out_features,in_features]` 存储。

| 层 | 权重形状 | 投影输出 |
| --- | --- | --- |
| `q_proj` | `[768,768]` | `[B,T,8,96]` |
| `k_proj` | `[384,768]` | `[B,T,4,96]` |
| `v_proj` | `[384,768]` | `[B,T,4,96]` |
| `o_proj` | `[768,768]` | 注意力结果恢复为 `[B,T,768]` |

源码对 Q/K 逐头执行 RMSNorm，再对 Q/K 应用 RoPE。`repeat_kv` 将较少的 KV heads 扩展到 query heads 数量，随后做带因果约束的注意力。缓存保存扩展前的历史 K/V。最后的门控前馈计算为 `down_proj(SiLU(gate_proj(x)) * up_proj(x))`。

`MiniMindForCausalLM.forward` 经过输出头得到 `[B,T,V]` logits，内部把 `logits[..., :-1, :]` 与 `labels[..., 1:]` 配对。调用方传入与 `input_ids` 对齐的 labels，重复手动位移会造成监督错位。参数量统计还应考虑 embedding 与输出头共享权重，使用去重后的参数对象统计。

这些结构由[固定提交的 MiniMind 源码](https://github.com/jingyaogong/minimind/blob/6c774d858ac7069e89c45c9968420438df8d0bb8/model/model_minimind.py)提供。本项目对其进行集成和分析，新增工程由对应模块测试和实际运行产物验证。

## 4. LoRA 设计与参数核算

对于 `W ∈ R^(d_out × d_in)`，低秩参数取 `A ∈ R^(r × d_in)`、`B ∈ R^(d_out × r)`。令 `s=alpha/r`，则前向和合并形式为

```text
y = x W^T + s · dropout(x) A^T B^T
W_merged = W + s · B A
新增可训练参数 = r · (d_in + d_out)
rank(B A) ≤ r
```

冻结完整基座，仅 A/B 进入优化器。设计采用 A 随机初始化、B 零初始化，使初始增量为零。首步 A 的梯度可能为零，因为链式求导包含 B，B 更新后 A 才可获得非零梯度。不能把首步 A 为零直接当作梯度故障。低秩更新与基座冻结的依据见 [LoRA 原论文](https://arxiv.org/abs/2106.09685)。

目标选择采用完整模块路径的显式后缀匹配。qo 对应 `q_proj`、`o_proj`，qkvo 对应四个注意力投影。注入返回完整替换路径，以便检查每层覆盖和保存元数据。不能依靠方阵尺寸来识别目标，否则矩形 k/v 会遗漏。

对于上述 8 层配置，qo 每层为 `3072r`，qkvo 每层为 `5376r`。以下推导已与三个训练 manifest 的实际计数逐项核对。

| 正式配置 | rank | 推导与实际可训练参数量 |
| --- | --- | --- |
| qo-r4 | 4 | 98,304 |
| qo-r8 | 8 | 196,608 |
| qkvo-r8 | 8 | 344,064 |

实际计数见 [qo-r4 清单](../experiments/local-3060-v1/training/qo-r4/manifest.json)、[qo-r8 清单](../experiments/local-3060-v1/training/qo-r8/manifest.json)和 [qkvo-r8 清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json)。相同 rank 下，qkvo 的新增参数为 qo 的 7/4。正式运行只有 qo-r4、qo-r8、qkvo-r8 三个配置。qo-r4 与 qo-r8 比较 rank，qo-r8 与 qkvo-r8 比较位置及参数预算的共同变化。不能单凭后者的优劣归因于 k/v 的独立贡献。

### 4.1 adapter 生命周期

1. 载入原始基座并记录摘要，确认没有残留 adapter。
2. 注入预定目标，记录路径、rank、alpha、dropout、基座摘要与模型配置。
3. 冻结检查通过后训练，只导出 adapter 张量并保存对应元数据。
4. 在独立进程重新加载同一基座，按同一配置注入，再严格加载 adapter。
5. 若需要合并，在评测模式关闭 dropout 后比较合并前后的 logits，在声明容差内检查。
6. 对重复注入、重复合并或合并后再次加载给出明确错误或经过测试的安全行为。

状态键、形状、目标位置和元数据必须相容。部分匹配后静默继续会使实验模式失真。合并误差容差需要结合实际 dtype 记录，低精度舍入允许数值小差异，不能承诺逐位一致。

## 5. 数据到监督张量

约定每行包含 `id`、`family_id`、`topic`、`question`、`choices`、`answer`、`rationale`、`source_ids`、`split`。`choices` 是 A/B/C/D 到文本的对象，`answer` 为其中一个字母。训练与评测共享 `render_prompt(row)`，再由 tokenizer 的 chat template 添加角色与 assistant 前缀。

`runtime.py` 中，`encode_example` 将 chat prefix 编码，再拼接单独编码的答案与 EOS。labels 对 prefix 全部赋 `-100`，答案与 EOS 保持有效。`collate_examples` 在右侧补齐，padding 的 labels 为 `-100`，attention mask 为零。该编码约定也必须用于选项评分，不能在另一条路径改用不同的前缀或拼接方式。

实现对超长样本直接报错，禁止静默截掉选项或答案。正式训练 manifest 记录最长训练输入为 207 tokens，低于冻结的 384 上限。各 split 的编码与监督检查见[集成审阅](audits/integration-review.md)。EOS 或 padding 即使共用 token ID，也要通过位置构造 label mask，不能按 token ID 全局屏蔽答案末尾。

按 token 记监督掩码为 `m_t`，目标为

```text
L = - sum_t m_t log p(x_t | x_<t) / sum_t m_t
```

`m_t` 在答案和 EOS 位置为 1，其余为零。只有一个字母并不保证只有一个 token，应检查 A/B/C/D 的实际编码。`ignore_index=-100` 排除相应 label 对 loss 的直接贡献，但 prompt 仍参与前向与上下文计算。[PyTorch 交叉熵文档](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html)说明了此掩码的含义。

## 6. 训练与评测接口边界

训练模块对 train 计算梯度，对 validation 计算答案与 EOS 的 token NLL，固定训练三轮，保存最低 validation NLL 的 epoch，不使用提前停止。三个配置间只按最低 validation NLL 选一个主候选，相同值按 qo-r4、qo-r8、qkvo-r8 的固定顺序选取。test 文件可由数据审计检查结构与摘要，其题目、答案和解析不得进入优化或选型分数。评测时调用 `model.eval()` 并关闭梯度。

闭集选项评分和自由生成具有不同含义。先单独进行 validation likelihood 评测，再对 base 和三个候选进行 test likelihood 与最多 6 个新 token 的 greedy 生成，主候选始终沿用 `selection.json`。`mode` 字段区分模型与策略，报告不得将两类行混算。

逐题记录至少为 `id,family_id,topic,answer,prediction,mode,latency_ms`，可附加 `output,token_count,correct,option_scores`。`prediction` 是规范化后的单字母或显式非法值。`correct` 若存在，应与标准答案重新核对，不能只信调用方传入的布尔值。

`summarize` 计算单模式指标，`compare` 对同题的两个模式计算配对差值。`compare` 必须拒绝题目缺失、重复 ID 或答案不一致。报告使用标准库读取这些产物，输出可离线打开的 HTML 与机器可读汇总。

## 7. 运行、资源与溯源

已读运行时通过 `torch.load(..., weights_only=True)` 接收 state dict，使用严格键匹配，仅对明确可重算的 RoPE buffer 名称作兼容处理并返回记录。模型保持基础权重为 float32，在计算处使用显式 autocast。实际显存因此不能按一份半精度权重文件推算，精度参数也不能直接解释为所有参数的存储类型。

运行时记录 Python、PyTorch、Transformers、CUDA、设备和源码摘要，并设置随机种子。相同种子在不同平台、版本与算子后端下仍可能得到不同浮点结果，复现要求应区分数据一致、流程一致和数值容差。[PyTorch 可复现性说明](https://docs.pytorch.org/docs/stable/notes/randomness.html)提供了这些限制。

显存峰值需要在对应阶段重置计数再读取，计时需要明确是否含加载、预热、tokenization 和设备同步。本轮 GPU 实验串行执行。CPU 小模型测试可独立开展，GPU 测试与正式实验的并发会影响显存和延迟，不能作为受控对照。

## 8. 读码路线与失效边界

建议依次阅读数据字段与 `render_prompt`、运行时编码、`MiniMindForCausalLM.forward` 的 loss 位移、`Attention` 的投影、LoRA 注入、训练循环、逐题评测和聚合报告。每一步写出输入形状、输出形状、允许接触的数据 split 和失败条件。

需要重点排查的接口故障包括提示词不一致、答案掩码错位、梯度累积尾组缩放错误、k/v 漏注入、adapter 对错基座、测试用于选型、配对样本不齐以及报告将未运行项当成零。三个训练清单的总参数减去 adapter 参数均为 63,912,192，A/B/C/D 的单 token 前提由编码检查和实际 likelihood 评测满足。验证依据见[集成审阅](audits/integration-review.md)、[训练清单](../experiments/local-3060-v1/training/qkvo-r8/manifest.json)与[测试 metadata](../experiments/local-3060-v1/test/base-metadata.json)。本轮三个候选均完成 3 轮、63 次更新，qkvo-r8 在 test 前由最低验证 NLL 选出。

CPU tiny model 在 dropout 0.15、累积尾窗口 2/3 的具体测试中恢复后 adapter 逐位一致。qo-r4 的真实 GPU 记录为首轮结束后停止并续训到第三轮，未与 GPU 不中断训练作逐位对照，见[执行记录](../experiments/local-3060-v1/execution.json)。完整数值见[实验结果](06-results.md)，161 项全量测试、53 个发布摘要校验与三份报告再生成均已通过，网页真实 base/qkvo 推理已验收，详见[验收记录](07-acceptance.md)。

该架构没有验证通用知识提升、完整预训练、云端 CI 或 Linux GPU。主数据为 AI 编写并经二次 AI 审阅的单种子小样本，跨 family ID 仍共享算法，尚未完成人类独立验证。
