# 第二轮推理效率与可靠性交付

## 1. 目标、基线与交付范围

本轮在既有 MiniMind CSLab 上增加共享 prefill 推理、四选项温度校准、候选答案采信策略和确定性 FIFO/LRU 工具。原始 baseline commit `6c2886bd1e619792f8f2359016b159e7d82ac33c` 保留。训练、数据构建、`runtime.py`、`lora.py`、`evaluate.py` 和 `vendor/` 沿用原实现，既有权重、adapter、数据与首轮报告保持原样。本轮没有重训。固定配置见[优化配置](../configs/optimization-v2.json)。

优先优化推理效率与可靠性，依据来自已有实验。验证集预选的 qkvo-r8 在主测试上为 19/72、26.39%，基座为 17/72、23.61%，差值 +2.78 个百分点，配对题族 bootstrap 95% 区间为 −4.17 至 +9.72 个百分点，尚未证明显著或稳定的知识能力提升。原有评测同时调用选项评分与独立生成，重复处理同一提示，存在可以直接验证的计算开销。原始四选项归一化分数也需要明确概率范围与采信条件。首轮证据见[主测试结果](06-results.md)和[主测试原始汇总](../experiments/local-3060-v1/test-report/summary.json)。

本轮把耗时、输出等价、校准指标与知识准确率分别报告。速度提升只说明固定本机请求的处理效率。正温度保持选项排序。确定性工具结果有独立来源，不能计为模型答题收益。

## 2. 共享 prefill、KV cache 与最后位置输出

[原评测入口](../minimind_lab/evaluate.py)先对完整提示做一次 forward，取得最后位置的 A/B/C/D 分数，随后独立调用 `model.generate(..., do_sample=False, use_cache=True)`。生成调用会再次 prefill 同一提示，vendor 生成入口默认还会计算所有输入位置的词表投影。

[新推理入口](../minimind_lab/fast_inference.py)通过公开 forward 接口完成以下步骤。

1. 使用原 `chat_prefix` 构造提示，保留相同的 512-token 实验窗口和默认 6 个新 token 预算。
2. 首次 forward 传入 `past_key_values=None`、`use_cache=True`、`logits_to_keep=1`，同时取得最后位置 logits 和各层 KV cache。提示的上下文计算仍然完整执行，`lm_head` 只投影最后位置的隐藏状态。
3. 对该位置的全词表 logits 转为 float32，再执行全词表 `log_softmax`，从中取 A/B/C/D 原始分数并排序。四个字母必须各对应一个互不相同的 token。
4. 直接复用首次 forward 的 logits 选择第一个生成 token。后续每步只输入一个新 token，并传回上一轮 cache。缓存按 vendor 的 GQA 布局验证，单层 K/V 形状为 `[1, 已处理长度, KV头数, head_dim]`。
5. 遇到 EOS 或耗尽预算即结束。EOS 计入预算与 `token_count`，文本解码可以隐藏 EOS。缓存仅供当前请求使用。

生成每步都在原始全词表 logits 上执行 `argmax`，保留 vendor 的 greedy 语义和最小 token ID 平局顺序。生成没有 A/B/C/D 词表限制，也没有采样或为了通过解析而改写输出。选项分数平局按 A/B/C/D 顺序处理。原始文本继续使用原 `parse_generation`，只接受单个大写选项及允许的一个结尾标点，其他输出保留为 `INVALID`。

等价检查逐项比较 `prediction`、`output`、`generation_prediction`、`token_count` 和 `prompt_tokens`，要求完全相同。A/B/C/D 四个分数必须有限，最大绝对误差上限为 `1e-5`。字符串与计数检查覆盖当前公开输出字段，原始生成 token 序列的对照另见[推理回归测试](../tests/test_fast_inference.py)。这些检查只覆盖已测配置与输入。

输入或运行状态不满足约束时会显式失败，包括训练模式、设备不匹配、非有限 logits、非法 token ID、超长提示和不支持的 cache 结构。实现使用 `torch.inference_mode()`，不会替调用方切换模型模式或修改权重。

## 3. validation 专用校准与验证集接受阈值

[校准实现](../minimind_lab/calibration.py)只处理原始 A/B/C/D scores。对四项执行带正温度的 softmax，得到给定四个选项内的条件概率。完整词表中其他 token 的概率质量不在这个分布内，因此不能把最大选项概率解释成通用正确率保证。

温度只使用历史[validation 预测](../experiments/local-3060-v1/validation/qkvo-r8-likelihood.jsonl)拟合。固定对数网格从 0.25 到 8，共 121 个温度，选择四选项条件 NLL 最小的一项，精确平局时选择较小温度。正温度保留原始 argmax 与平局顺序，预测字母和准确率随之保持。

接受阈值同样只由 validation 选择。候选包括 0、1 和所有不同的校准后验证集最大选项概率，另记录 `null`，表示对全部候选建议暂不采信。最大条件概率大于等于阈值时接受，接受集合必须同时覆盖至少 8 个不同 `family_id`，且按样本加权的经验准确率至少为 80%。在合格候选中选择接受样本最多的一项，平局时选择较小阈值。8 个 family 按不同题族计数，同族的多个变体不能重复计为多个 family。

所有数值阈值都不合格时，最终 `threshold=null`，对全部模型候选设置 `accepted=false`。工作台继续保留真实候选字母、原始分数和全词表 greedy 文本，明确显示建议暂不采信。该处理不把错误候选隐藏，也不把未接受集合的准确率写成 100%。接受样本为零时，选择性准确率和经验风险均为 `null`，非空测试集覆盖率为 0。

[离线校准脚本](../scripts/evaluate_calibration.py)先按历史选择记录锁定 qkvo-r8，校验 validation 预测、数据与 metadata，拟合后在内存中完成策略的确定性序列化，再打开 test 标签。测试阶段只报告冻结策略的表现，不重新拟合温度或阈值。脚本复用首轮预测，不加载模型，也不发起模型推理。validation 与 test 的 ID 和 family 必须隔离。

策略通过必需字段 `adapter_metadata_sha256` 绑定[归档 adapter 旁车 JSON](../experiments/local-3060-v1/training/qkvo-r8/adapter.json)的完整字节。alpha 决定 LoRA 增量的缩放，仅检查 adapter 张量文件无法识别 alpha 变化。离线脚本先按[首轮文件摘要](../experiments/local-3060-v1/artifact-manifest.json)核对旁车 JSON 和[训练 manifest](../experiments/local-3060-v1/training/qkvo-r8/manifest.json)，再检查完整 config、目标模块、基座与 adapter 身份的一致性。

服务加载实际基座、adapter 及相邻的 `adapter.json` 时计算三个文件的 SHA256，并用加载前后的文件状态检查发现加载期间的变化。应用策略前核对模型名、三个摘要、dtype 与 CUDA 运行条件。旁车配置与策略不一致时返回未校准状态和 `accepted=false`。策略缺失或其他身份不匹配时同样建议暂不采信，也不冒用其他模型的校准概率。base 没有套用 qkvo-r8 策略。策略格式损坏会导致启动失败，应先核查输入文件。

validation 已用于首轮模型选择，又用于本轮温度和阈值选择，存在适应性。family 内变体相关，不同 family 之间的独立性也未获证明。至少 8 个 family 与 80% 经验准确率是本项目的经验条件，不提供总体风险、线上风险或分布变化后的保证。

## 4. 确定性 FIFO/LRU 工具

[工具入口](../minimind_lab/assisted.py)只接受显式结构化请求，请求必须且只能包含 `algorithm`、`frame_count`、`references`。算法取大写 `FIFO` 或 `LRU`，页框数为 1 至 32 的整数，引用串包含 1 至 256 个页号，页号范围为 0 至 1000000。整数项拒绝布尔值与浮点数。工具不会从自由题干猜测参数。

工具将不可变输入快照同时交给[页面置换实现](../minimind_lab/paging.py)中的 `solve_paging` 与 `naive_reference`。核对算法、页框数、引用串、缺页和命中总数，并逐步比较索引、访问页、是否命中、淘汰页、驻留页集合和置换顺序。任一步不一致或返回结构损坏，均拒绝给出已核验结果。两个实现共享输入校验与数据类，交叉核验的范围不包含形式化证明。

成功响应带有 `mode=verified-tool`、`verification.passed=true` 和完整 `steps`。FIFO 命中保持入队顺序，LRU 命中更新最近使用顺序。驻留页按页号排序，`policy_order` 从下一个淘汰候选排到最新页，页框初始为空，首次装入计缺页。

该结果来自本地确定性计算。工具不读取数据集或参考答案，不调用模型或网络，也不依赖权重文件。模型候选、是否建议采信和工具计算结果有各自的字段与来源。工具成功不能用来宣称模型学会了 FIFO/LRU，也不追加到原模型知识准确率。

## 5. 测量协议与 latency 字段

正式性能测量由[配对基准脚本](../scripts/benchmark_inference.py)执行。两套模型分别固定为 base 与已选 qkvo-r8，沿用既有权重和 adapter，在每套模型内部比较 `reference` 与 `shared_prefill`。本机环境为 Windows、Python 3.11.9、PyTorch 2.6.0+cu124、Transformers 4.57.6、CUDA 12.4、RTX 3060 Laptop GPU 6 GiB，配置为 CUDA 与 bfloat16 autocast，Torch CPU 线程数为 4。精确环境、输入与源码摘要以正式 summary 为准。

每种实现先预热 2 次。正式计时使用 48 道 validation 题，重复 3 轮，每种实现取得 144 条计时。每题把两个实现配对，按题目索引与重复轮次之和的奇偶交替执行顺序。脚本解析 `--device` 并设置实际 CUDA 设备，`synchronize`、`reset_peak_memory_stats` 和 `max_memory_allocated` 均显式传入该设备。重复测量仍来自同一批题，不能解释成新增独立样本。

主留出 test 的 72 题和 paging challenge 的 120 题只进行输出等价检查，不进入性能汇总，不参与温度、阈值或实现选择。这里的“只做等价”指新 GPU 基准，第三节的校准评估另行复用既有 test 预测报告冻结后的概率指标。每模型等价记录为 `48 × 3 + 72 + 120 = 336` 对，不同题目为 `48 + 72 + 120 = 240` 道。两模型共 672 对检查，包含重复 validation，不能表述成 672 道独立题目。

正式基准在模型加载和推理前固定 `source_hashes` 与 `input_hashes` 列出的文件以及基座、adapter、旁车配置的 SHA256。源码范围包含评分与推理入口、runtime、LoRA、数据读取、vendor 模型、tokenizer 文件和基准脚本。数据范围包含 validation、主 test 与 paging challenge。加载前、加载后和完整测量结束后再次检查，发现变化即抛错。正式 summary 的 `identity` 记录检查阶段，adapter 配置摘要单列为 `adapter_metadata_sha256`。这些检查比较指定阶段的文件摘要。

| 字段 | 原实现的计时范围 | 共享 prefill 实现的计时范围 |
| --- | --- | --- |
| `latency_ms` | 首次评分 prefill、最后位置全词表 log-softmax 与四项分数传回主机 | 唯一一次带 cache 的共享 prefill、float32 全词表 log-softmax、有效性检查与分数传回主机 |
| `generation_latency_ms` | 独立生成中的再次 prefill 与后续 greedy 解码 | 从已有 logits 开始的 token 选择、增量解码、EOS/cache 检查与 token 传回主机，共享 prefill 已计入上一字段 |
| `total_latency_ms` | 原返回值没有此字段，基准脚本累加两个阶段 | `latency_ms + generation_latency_ms` |
| 基准的 `model_ms` 与 `model_p50_ms` | 累加评分和生成阶段后逐条汇总 | 以相同累加规则汇总，共享 prefill 只计算一次 |
| 基准的 `wall_ms`、`wall_p50_ms` 与 `wall_p95_ms` | 模型已加载后，一次完整 `predict_one` 调用及外层 CUDA 同步 | 相同调用边界，包含分词、输入校验与放置、模型计算、文本解码和解析，排除模型加载 |
| 工作台的 `wall_time_ms` 与 `load_time_ms` | 本轮报告不使用原网页耗时作性能依据 | 服务请求的 `wall_time_ms` 包含首次或切换模型的加载，`load_time_ms` 单列加载耗时 |

本轮主要报告 `wall_p50_ms`。它包含分词与模型推理，排除模型加载，能覆盖新增输入检查等调用开销。两个实现的 `generation_latency_ms` 承担的 prefill 工作不同，单独拿该字段计算加速比会遗漏工作转移。`total_latency_ms` 排除分词、输入校验与放置、文本解码以及加载，也不能替代完整调用 wall 指标。工作台响应继承的公开字段包含两个分阶段 latency，函数直接返回的 `total_latency_ms` 与 `tokens_per_second` 未直接透传到 HTTP 响应。

`wall_median_speedup` 为原实现 wall 中位数除以共享 prefill wall 中位数。`serial_questions_per_second` 为计时请求数除以所有 wall 耗时之和，按全部 wall 耗时累计计算。它描述逐题串行调用，不能据此推出批处理或并发吞吐。函数级 `tokens_per_second` 则以包含 EOS 的新 token 数除以模型两个阶段总时长，生成关闭时为 0。

## 6. 实测对照与结果限制

### 6.1 同模型推理对照

下表来自增强身份与完整性检查后重新运行的正式[base 汇总](../experiments/optimization-v2/benchmarks/base/summary.json)与[qkvo-r8 汇总](../experiments/optimization-v2/benchmarks/qkvo-r8/summary.json)，按显示精度四舍五入。两模型的每种实现均有 144 条 validation 计时，精确值以 JSON 为准。正式数值已取代开发期间的第一次测量，修正过程见[独立审阅与修正记录](audits/optimization-v2-review.md)。

| 模型 | 原实现 wall p50 / ms | 共享 prefill wall p50 / ms | wall 中位加速比 | 原实现 wall p95 / ms | 共享 prefill wall p95 / ms | 原实现串行题/秒 | 共享 prefill 串行题/秒 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base | 126.98375 | 112.35335 | 1.13022× | 162.87628 | 143.25273 | 7.60794 | 8.56044 |
| qkvo-r8 | 71.47900 | 49.21350 | 1.45243× | 91.90366 | 72.39999 | 13.47594 | 19.08292 |

| 模型 | 原实现 model p50 / ms | 共享 prefill model p50 / ms | 等价记录数 | 所有记录等价 | 最大选项分数绝对误差 |
| --- | --- | --- | --- | --- | --- |
| base | 125.93830 | 110.34835 | 336 | true | 0 |
| qkvo-r8 | 70.36725 | 47.21350 | 336 | true | 0 |

逐条耗时与执行顺序可查[base timings](../experiments/optimization-v2/benchmarks/base/timings.jsonl)和[qkvo-r8 timings](../experiments/optimization-v2/benchmarks/qkvo-r8/timings.jsonl)。记录同时保存 `prefill_ms`、`generation_ms` 和 `model_ms`，前两项分别对应推理返回的 `latency_ms` 与 `generation_latency_ms`。逐题对照可查[base equivalence](../experiments/optimization-v2/benchmarks/base/equivalence.jsonl)和[qkvo-r8 equivalence](../experiments/optimization-v2/benchmarks/qkvo-r8/equivalence.jsonl)。各自的[base 文件摘要](../experiments/optimization-v2/benchmarks/base/artifact-manifest.json)与[qkvo-r8 文件摘要](../experiments/optimization-v2/benchmarks/qkvo-r8/artifact-manifest.json)覆盖该次写出的证据文件。

两套正式 summary 的 `identity` 检查项均为 true。qkvo-r8 的 `adapter_metadata_sha256` 与正式校准策略一致，绑定实际参与加载的旁车 JSON。两模型合计 672 对记录全部通过等价检查，最大选项分数绝对误差均为 0。

加速比来自同一套模型的实现配对。base 与 qkvo-r8 的生成长度和输出内容可以不同，两套实验也在不同时间运行，因此不能从两行绝对耗时推出 adapter 使模型本身更快。已测输入上的行为保持不能证明候选答案正确。

### 6.2 qkvo-r8 校准与采信结果

[正式校准策略](../experiments/optimization-v2/calibration/calibration.json)在 48 条、16 个 family 的 validation 上选出 `temperature=8`，达到固定网格上边界。所有数值接受阈值均未同时达到至少 8 个 family 与 80% 经验准确率，最终为 `threshold=null`。没有继续扩大网格，也没有按 test 重新选择温度。

下表来自[冻结策略测试报告](../experiments/optimization-v2/calibration/report.json)，使用历史 72 条、24 个 family 的 qkvo-r8 test 预测。正式产物已包含 `adapter_metadata_sha256`，校准重放没有重新运行模型。

| 测试指标 | 原始 T=1 | 校准后 T=8 |
| --- | --- | --- |
| 四选项条件 NLL | 1.400007363 | 1.385755365 |
| 四类总和 Brier | 0.757415484 | 0.749745414 |
| 10 等宽区间 ECE | 0.044988185 | 0.006764605 |
| 候选准确率 | 19/72，26.39% | 19/72，26.39% |

NLL 按样本取平均，使用稳定 log-sum-exp。Brier 对四类误差平方求和后按样本平均。ECE 使用十个等宽区间，左闭右开，最后一区间包含 1。测试接受数为 0、接受 family 数为 0、覆盖率为 0%，对全部候选均建议暂不采信，选择性准确率和风险均为 `null`。完整验证阈值表见[校准文字报告](../experiments/optimization-v2/calibration/report.md)。

校准后四选项概率更接近均匀分布，72 条测试样本全部落在 ECE 的同一个 0.2 至 0.3 区间。较低 ECE 因而需要结合低准确率和分箱粒度解读，不能表述成模型获得高置信度正确作答能力。全部候选均不接受也不能表述成风险为零或答题成功率 100%。

### 6.3 适用范围

本轮只测单台本地 GPU 上的短提示、batch size 1、固定最多 6 个新 token 请求。桌面负载、GPU 功耗和温度没有受控，48 题的三次重复共享题目及运行环境，当前没有独立运行之间的性能置信区间。p95 是这 144 条调用的插值分位数，无法代表生产长尾 SLA。

没有批量推理、并发压测、长上下文、其他 GPU 或跨平台性能保证。bfloat16 配置沿用既有 autocast 策略，不能由该配置推断全部模型参数都按 bfloat16 存储。显存字段仅记录当前进程的 CUDA allocator 峰值，包含驻留模型，不等同于整机显存或新增 cache 的独立成本。

原主测试知识能力仍为 26.39%，差值区间包含零。本轮的速度和校准结果都不提供知识能力显著提升证据。工具交叉核验、CPU 回归、真实 GPU 等价与网页交互验收各自覆盖不同执行范围，不能互相替代。

## 7. 可复现命令

在现有工作目录直接执行以下 PowerShell 命令，使用本机已存在的 Python、基座权重和已选 adapter。命令不启动训练。

```powershell
Set-Location -LiteralPath 'F:/looking work/minimind-lab'
$ProjectPython = 'E:/MiniMindProject/.venv/Scripts/python.exe'
$BaseWeights = 'E:/MiniMindProject/weights-pytorch/full_sft_768.pth'
$SelectedAdapter = 'runs/main/qkvo-r8/adapter.pt'
```

下列目录专门承接新的复现输出，不覆盖正式报告。每个输出目录可以尚不存在，也可以已经存在且为空。如果已有结果，应换一个空目录保留两次运行证据。正式报告路径用于阅读，无需为了复现删除。

```powershell
& $ProjectPython -B scripts/benchmark_inference.py --weights $BaseWeights --device cuda --dtype bfloat16 --repeats 3 --output runs/reproduction-optimization-v2/base
& $ProjectPython -B scripts/benchmark_inference.py --weights $BaseWeights --adapter $SelectedAdapter --device cuda --dtype bfloat16 --repeats 3 --output runs/reproduction-optimization-v2/qkvo-r8
```

基准的 `--adapter` 接收一个 adapter 文件路径。每次运行加载对应模型后，内部配对调用两个实现。脚本固定读取 validation、主 test 与 paging challenge，并写出 summary、逐条计时、等价记录和文件摘要。输出等价失败时仍保留对照证据，并以错误结束。复现耗时会随本机状态波动。

校准命令使用 Python 标准库读取首轮归档预测，不占用 GPU，也不要求权重路径。`--selected` 固定为已选 qkvo-r8。`--output` 可指定任意新的或已有空目录，脚本没有限制必须位于正式 calibration 目录。

```powershell
& $ProjectPython -B scripts/evaluate_calibration.py --selected qkvo-r8 --output runs/reproduction-optimization-v2/calibration
```

该命令写出 `calibration.json`、`report.json` 和 `report.md`。比较结果时先核对模型身份、输入与源码 SHA256，再核对温度、阈值和指标。历史预测与数据不一致、模型身份不一致或输入在执行中变化都会使计算失败。

## 8. 工作台启动与使用

使用正式策略启动[工作台服务](../minimind_lab/assistant_demo.py)。这里的 `--adapter` 接收 `NAME=PATH`，与基准脚本的路径参数格式不同。模型按需加载，切换模型会重新加载。

```powershell
& $ProjectPython -B -m minimind_lab.assistant_demo --weights $BaseWeights --adapter "qkvo-r8=$SelectedAdapter" --device cuda --dtype bfloat16 --calibration experiments/optimization-v2/calibration/calibration.json --port 8765
```

服务只监听本机 `127.0.0.1`。浏览器访问 `http://127.0.0.1:8765`，在[新版工作台页面](../web/assistant.html)提交题干和四个不同选项后，可查看模型候选、greedy 原文与采信状态。正式策略下 qkvo-r8 仍显示候选，采信状态为“建议暂不采信”。base 显示没有匹配校准。首次加载与切换模型时的网页 wall 耗时不能填入第六节性能对照表。

如使用上一节新复现的策略，启动时可把 `--calibration` 改为 `runs/reproduction-optimization-v2/calibration/calibration.json`。省略该参数也可启动模型服务，此时对全部候选均建议暂不采信。模型请求仅允许一个在处理，工具请求有两个处理名额，超额返回 HTTP 429。

工具可直接通过本机 API 使用。以下请求在服务启动后执行，权重缺失不影响这个工具接口。

```powershell
$PagingBody = @{
    algorithm = 'FIFO'
    frame_count = 3
    references = @(1, 2, 3, 1, 4)
} | ConvertTo-Json -Compress
Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8765/api/tool/paging' -ContentType 'application/json' -Body $PagingBody
```

检查返回的工具来源、`verification.passed` 与完整步骤，再解释命中、缺页和淘汰顺序。工具不会自动代替模型回答四选一题，也不会把计算结果写回模型预测或主测试报告。

## 9. 失败处理

| 现象或条件 | 实际处理与排查方式 |
| --- | --- |
| 基准中任何等价项失败或分数误差超过 `1e-5` | 基准写出对照证据后抛错。检查对应 ID 的原文、计数、分数、dtype 与源码摘要，停止使用本次优化结论 |
| 基准发现源码、数据、模型或旁车文件在执行中变化 | 抛错并停止写出正式结果。保留现场，核对输入身份后在新的空目录重跑 |
| `threshold=null` | 对全部候选建议暂不采信，保留候选与原始生成。接受部分准确率和风险保持 `null` |
| 校准缺失或模型身份、dtype、设备条件不匹配 | 返回未校准状态和 `accepted=false`。核对启动参数与已有文件身份，包括参与加载的 adapter 旁车配置 |
| 策略 JSON 损坏或格式不合要求 | 启动失败。检查策略来源与完整性，需要复现时写入新的空目录 |
| 权重、adapter 缺失或加载身份检查失败 | 模型请求返回 HTTP 503。检查本机路径、相邻 metadata 与摘要，工具接口可独立使用 |
| 训练模式、非有限 logits、cache 结构错误或超长输入 | 推理函数显式拒绝。工作台将输入相关 `ValueError` 映射为 HTTP 422，详细原因查看终端，不能仅按页面的通用提示判断根因 |
| 工具请求字段、类型或范围错误 | 返回 HTTP 400，按显式结构化参数修正，不从题干补猜参数 |
| 工具求解器异常、返回结构损坏或任一步交叉核验失败 | 抛出 `ToolVerificationError`，接口返回 HTTP 503，不返回带已核验标记的计算结果，原因查看服务终端 |
| 模型或工具处理名额耗尽 | 立即返回 HTTP 429，等待现有请求完成后再试 |
| 主页资源缺失或无法读取 | `/` 返回 HTTP 503。检查服务终端与页面资源，不能据模型基准通过就声称页面验收完成 |
| 基准或校准输出目录已有文件 | 拒绝覆盖。选择另一个空目录，保留已有证据 |
| GPU 不可用或 bfloat16 不受支持 | 核对原环境。CPU float32 可用于功能排查，无法复现本次 GPU 性能数字，现有 CUDA/bfloat16 策略也不会自动建议采信 |

## 10. 源码与验证映射

| 交付内容 | 源码或配置 | 已有验证入口 |
| --- | --- | --- |
| 共享 prefill、GQA cache、最后位置 `lm_head`、全词表 greedy | [fast_inference.py](../minimind_lab/fast_inference.py)及保留的[vendor forward/generate](../vendor/minimind/model/model_minimind.py) | [test_fast_inference.py](../tests/test_fast_inference.py)覆盖真实小型 vendor 模型、原始 token、EOS、平局、预算、cache 与失败分支 |
| 配对顺序、wall 范围、文件身份与逐题等价 | [benchmark_inference.py](../scripts/benchmark_inference.py) | [test_benchmark_inference.py](../tests/test_benchmark_inference.py)覆盖分位数、等价字段、分数有限性和输入文件变化，第六节保留两套真实 GPU 逐题证据 |
| 条件概率、121 点网格、阈值与冻结评估 | [calibration.py](../minimind_lab/calibration.py)、[evaluate_calibration.py](../scripts/evaluate_calibration.py) | [test_calibration.py](../tests/test_calibration.py)覆盖边界、题族隔离、测试标签不参与决策、任意空输出目录与身份校验 |
| FIFO/LRU 结构化请求与完整轨迹核验 | [assisted.py](../minimind_lab/assisted.py)与[paging.py](../minimind_lab/paging.py) | [test_assisted.py](../tests/test_assisted.py)覆盖枚举小轨迹、输入边界、结果篡改与无文件/模型依赖 |
| 模型身份、采信状态、工具 HTTP 与过载 | [assistant_demo.py](../minimind_lab/assistant_demo.py)及沿用的[demo.py](../minimind_lab/demo.py) | [test_assistant_demo.py](../tests/test_assistant_demo.py)覆盖身份不匹配、旁车 alpha 变化、加载中变化、全部候选暂不采信、保留候选和 loopback HTTP |
| 固定实验约束 | [optimization-v2.json](../configs/optimization-v2.json) | 与正式基准 summary 的 protocol、校准策略的 fit/refusal 字段核对 |

第二轮首次集成的完整 CPU 测试共 326 项全部通过，运行时间为 124.994 秒，包含真实本机 HTTP 回环请求和隔离模型替身。新增离线验收通过 672 对记录、计时摘要、输入与源码身份核验，三个校准文件逐字节重放一致。原有 53 个发布产物和三份报告再生成检查仍通过。

实际服务另完成 base 与 qkvo-r8 两次真实推理，以及全部 120 道结构化页面置换请求。保留原验收失败题 scheduling.006.v1，模型候选 D，参考答案 A，页面提示暂不采信。页面置换工具的 120 个结果均与挑战标签一致，标签仅由验收端用于评分，没有发送给工具接口。工具成绩单独报告。

浏览器验收覆盖桌面模型结果、FIFO 完整轨迹、滑块键盘跳到第 12 步，以及实际 390 × 844 视口下的卡片堆叠布局。当前浏览器未记录控制台错误。响应式检查只覆盖这一窄屏尺寸，桌面 GPU 测量、HTTP 集成和视觉验收分别保留证据。

| 验收范围 | 证据 |
| --- | --- |
| 326 项完整测试 | [unit-tests.txt](../experiments/optimization-v2/acceptance/unit-tests.txt) |
| 新增 GPU 记录与校准重放核验 | [verification.json](../experiments/optimization-v2/acceptance/verification.json) |
| 原有实验与报告保留核验 | [baseline-verification.json](../experiments/optimization-v2/acceptance/baseline-verification.json) |
| 真实模型与 120 个工具 HTTP 请求 | [live-http.json](../experiments/optimization-v2/acceptance/live-http.json) |
| 实际页面交互与尺寸记录 | [browser.json](../experiments/optimization-v2/acceptance/browser.json) |
| 桌面模型、工具与窄屏画面 | [模型截图](../experiments/optimization-v2/acceptance/workbench-model.jpg)、[工具截图](../experiments/optimization-v2/acceptance/workbench-tool.jpg)、[窄屏截图](../experiments/optimization-v2/acceptance/workbench-mobile.jpg) |

Windows/Ubuntu CPU CI 已增加新版离线核验步骤，云端运行尚未执行。

## 11. 简历与面试表述

以下表述需按个人实际参与范围使用，并明确 AI 辅助。只认领能够独立解释、定位源码和复核证据的工作。

> 在 AI 辅助下完成 MiniMind CSLab 第二轮推理工程优化，复用既有权重与 adapter，实现共享 prefill、GQA KV cache 和最后位置词表投影。在 RTX 3060 Laptop GPU 的 48 道验证题、3 轮交替配对测量中，qkvo-r8 完整推理调用 wall 中位数从 71.47900 ms 降至 49.21350 ms，加速比为 1.45243×，计时包含分词并排除模型加载。

> 为 base 与 qkvo-r8 保留 672 组成对等价证据，其中包含重复 validation，每模型覆盖 240 道不同题目，已测输出字段完全一致且最大选项分数误差为 0。基于 validation 的 121 点温度网格和验证集接受阈值实现候选采信策略，未达到至少 8 个 family 与 80% 经验准确率时建议暂不采信，继续保留全部候选。集成带完整轨迹交叉核验的确定性 FIFO/LRU 工具。

> 原主候选的知识准确率仍为 19/72、26.39%，相对基座的配对区间包含零，尚无显著提升证据。正温度不改变选项排序，工具计算结果也不计入模型知识能力。

面试中解释加速时，应说明原调用重复 prefill、新调用如何共享 logits 与 cache，以及 `generation_latency_ms` 的工作分配变化。解释可靠性时，应说明四选项条件概率、validation 复用、网格边界温度 8 和最终对全部候选建议暂不采信的实际结果。解释工具时，应沿显式输入与两套求解器的逐步核验过程说明结果来源。不得把本轮描述为重新训练出更强模型、生产并发优化或统计风险保证。

## 12. 后续多维复核

本轮补充审阅修正了历史预测、metadata 与 selection 的归档摘要覆盖，以及校准数值容差路径中的报告关联摘要。保留复核前的三个校准文件和对应源码文本，使用相同预测重建当前版本。统计、温度和采信策略完全相同，report.md 仍逐字节相同，两个 JSON 仅来源字段更新。详见[重建记录](../experiments/optimization-v2/acceptance/calibration-rebuild.json)与[当前重放核验](../experiments/optimization-v2/acceptance/review-verification.json)。正式基准源码、逐题计时和推理算法保持不变，本轮没有重新测量 GPU 加速比。

前端增加请求期限、工具来源与核验标记检查、输入上限。最新完整工作区回归为 364 项 Python 测试通过，另有 52 项前端脚本测试通过。服务重新加载当前校准后再次完成两个模型请求和全部 120 个工具请求。浏览器首次访问曾因缺少来源授权被自动审批拒绝。用户明确授权后，已通过当前工作台的模型错例、FIFO 轨迹、下一步交互和 390 × 844 窄屏复验，手册的 11 章导航及新增三章也已检查，详见[新浏览器记录](../experiments/optimization-v2/acceptance/review-browser-approved.json)。

[技术参考](09-technical-reference.md)给出接口与实现，[开发日志](10-development-log.md)记录问题与处理，[多维复核](11-review-and-roadmap.md)列出后续优化和最新交付边界。现有 672 对正式记录支持已保存输出字段的一致性，未保存原始生成 token ID 与停止原因，不扩展为逐 token 序列等价证明。
