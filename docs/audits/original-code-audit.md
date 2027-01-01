# MiniMind 原始代码与既有实验只读审计

本报告检查 `E:\MiniMindProject\minimind` 及 `E:\MiniMindProject` 已有脚本、配置、文档、数据说明、结果和权重。审计期间未下载内容，未运行原训练、安装或环境记录脚本，未修改原项目文件。验证使用现有 Python 环境、内存中的小模型和本地文件读取。本审计未派生子代理，未启动 GPU 训练。

本机审计时间为 2027-01-01，既有实验主要记录于 2026-12-24。本报告将直接读取或复现得到的内容标为“观察”，将既有材料中的数字标为“历史记录”，将尚未实施的工作标为“建议”。小模型测试数字仅用于说明实现行为，不代表 MiniMind 的训练效果。

以下源文件路径均相对于 `E:\MiniMindProject`，例如 `minimind/model/model_lora.py:23` 对应 `E:\MiniMindProject\minimind\model\model_lora.py` 第 23 行。行号对应本次审计固定提交。

核心判断是现有项目已经具备源码、环境、本地权重及两样本训练产物，能够作为继续开发的基础。正式领域训练、验证集选择、独立对照评测和自动化正确性测试仍有明确缺口。应先修复静默加载和训练状态问题，再形成有边界的领域实验及过程证据。

源码身份和工作区状态已经直接核对。

| 项目 | 观察 |
| --- | --- |
| 上游源码目录 | `E:\MiniMindProject\minimind` |
| HEAD | `6c774d858ac7069e89c45c9968420438df8d0bb8` |
| 分支 | `master`，本地跟踪引用为 `origin/master`，两者均指向该提交 |
| 提交说明 | `Merge pull request #1012 from arun-khatua/demo-system-history`，正文为 `fix: avoid repeating the system prompt in web demo history` |
| 提交时间 | 2026-12-17 21:10:40 +0800 |
| 远端配置 | `https://github.com/jingyaogong/minimind.git` |
| 工作树 | 首次 `git status --short --branch` 无变更项，复核 `status --porcelain=v1 --untracked-files=all` 为空，已暂存与未暂存 diff 均为空 |
| 忽略文件 | 仓库内数据 JSONL、权重、resume checkpoint 和既有 `__pycache__` 等存在于忽略列表，工作树干净不等于没有本地产物 |
| 外层目录 | `E:\MiniMindProject` 本身不是 Git 仓库，外层 scripts/configs/docs 的版本归属不能由上述上游提交证明 |

审计未执行 fetch，因此 `origin/master` 仅指本地已有引用，未核对服务器当前分支。

现有实现可以按下表理解其边界。

| 部件 | 现有实现和证据 | 对后续项目的意义 |
| --- | --- | --- |
| 模型 | `minimind/model/model_minimind.py:12–45,92–145,240–258`，默认 hidden 768、8 层、词表 6400、8 个 query head、4 个 KV head、head_dim 96 | 已有可阅读、可训练的轻量解码器及 GQA 实现 |
| 数据 | `minimind/dataset/lm_dataset.py:40–58,61–122`，Pretrain 文本与 SFT 对话 JSONL，SFT 按 assistant 标记生成监督标签 | 可保留数据接口，需要补输入验证和截断统计 |
| 训练 | `minimind/trainer/train_pretrain.py`、`train_full_sft.py`、`train_lora.py`，共用 `trainer_utils.py` | 已有前后向、AMP、梯度累积和保存流程，存在下面列出的状态与验收缺口 |
| 推理 | `minimind/eval_llm.py:13–32,54–94`，支持原生 PyTorch 和 Transformers 目录，内置八个提示词及手动输入 | 适合作为交互入口，正式评测需要独立的确定性批处理 |
| 外层工程 | `scripts/` 三份 PowerShell、`configs/` 两份 YAML、多份中文文档 | 路线和环境已有整理，配置尚未接入训练入口 |
| 领域实验 | `data/domain/DATA_CARD.md:5–38` 为待填模板，目录中未发现 train/validation/test JSONL | 正式领域数据和切分尚未形成 |
| 评测结果 | `results/evaluation/scorecard.csv:1` 只有表头 | 未发现已完成的正式基座与 LoRA 对照成绩 |

LoRA 的关键发现如下。P1 表示应在正式训练或对照评测前处理，P2 表示接口可靠性、可复现性或扩展性问题。优先级属于本审计建议。

1. **P1，适配器缺失内容可以静默加载成功。** 观察来自 `minimind/model/model_lora.py:37–44`。加载器逐层过滤键并执行 `load_state_dict(..., strict=False)`，没有核对全部目标是否命中，也没有处理 missing/unexpected keys。内存中将空字典序列化后传给原 `load_lora`，调用正常返回，B 仍全为零。因此“程序没有报错”不足以证明 adapter 生效。形状不匹配仍可能报错，不能据此说所有错误文件都会被接受。建议校验完整目标集合、A/B/scaling 键、形状和加载数量，并给出明确失败原因。

2. **P1，适配器缺少与基座身份绑定的元数据。** 观察来自 `minimind/model/model_lora.py:47–56`。保存结果只有各层参数和 scaling，未包含基座文件校验值、模型完整配置、tokenizer 身份、目标层清单和训练配置。相同结构的官方 full SFT 与 smoke full SFT 无法仅靠 tensor shape 区分。历史配对由 `docs/实验执行记录.md:47–51` 说明。建议在新实现中用 manifest 明确配对，并在加载时验证。既有两个 adapter 应分别保留其真实基座关系。

3. **P2，目标层由是否为方阵决定，缺少显式目标配置。** 观察来自 `minimind/model/model_lora.py:23–34`。默认模型的 q/o 为 768×768，k/v 为 384×768，MLP 投影也不是方阵，结构定义见 `minimind/model/model_minimind.py:22–26,100–103,140–142`。因此当前默认注入 q/o，每层两个，共 16 个目标。两份既有 adapter 均实际包含 16 个 q/o 目标，rank 为 8，A/B 参数共 196608。这个选择可以作为已有实验配置保留，但不能宣称它等同于 q/v、q/k/v/o 或所有线性层 LoRA。建议明确配置目标名称并记录实际命中清单，再通过验证集比较是否扩大范围。

4. **P2，重复调用 `apply_lora` 会留下未注册但仍参与前向的旧 adapter。** 观察来自 `minimind/model/model_lora.py:27–34`。第二次调用替换 `module.lora`，旧 forward 闭包仍引用第一次的 LoRA。在 4×4、rank 2 的内存测试中，旧 A 已经不在 `model.parameters()`，旧 adapter 对输出仍有 0.25 的最大绝对贡献。这会使实际计算、优化器参数和保存内容不一致。当前训练入口只注入一次，见 `minimind/trainer/train_lora.py:124–125`，该问题主要影响后续交互切换、重载和重复初始化。建议重复注入时拒绝执行或显式替换已有包装层。

5. **P2，新建 adapter 跟随 device，未跟随被注入层的 dtype。** 观察来自 `minimind/model/model_lora.py:12–13,26`。已经 half 的基座再调用 `apply_lora`，新 A/B 默认为 float32，未启用 autocast 时会报 Half/Float 类型不一致。CPU 小模型复现了该错误。现有 `eval_llm.py:25–32` 先注入、再整体 half，现有训练也使用 autocast，因此不能把该接口问题直接写成当前 smoke 推理失败。建议从被包装权重继承 device/dtype，并测试先后两种转换顺序。

6. **P1，Transformers 加载分支会忽略 LoRA 参数。** 观察来自 `minimind/eval_llm.py:15–29`。仅在目录末级名称为 `model` 的原生分支执行 `apply_lora/load_lora`，其他路径直接加载 Transformers 模型。若使用 `--load_from E:/MiniMindProject/minimind-3` 并同时传 `--lora_weight`，源码不会挂载 adapter，也不会提示忽略。这会破坏基座与 LoRA 对照的真实性。建议对不支持的组合立即报错，或实现显式、可验证的适配流程，并在运行记录中列出实际挂载层。

同时应保留已经正确的实现，避免后续重复修复。`minimind/model/model_lora.py:10–20` 使用 alpha/rank 缩放、A 随机初始化、B 零初始化，前向形式为 B(A(x))。`model_lora.py:53–54` 会保存 scaling buffer，`load_lora` 会恢复它。内存测试使用 rank 2、alpha 8，加载到默认 scaling 为 1 的新 adapter 后，scaling 恢复为 4，测试输出最大绝对差为 0。该测试采用可精确表示的小数，不能据此推导任意半精度模型都没有舍入误差。`model_lora.py:65–69` 的标准合并增量方向为 B@A，与前向一致。本次未进行真实模型的合并等价性验证。

训练与数据链路存在以下问题。

1. **P1，梯度累积最后一个不足窗口被固定除数缩小。** 观察来自 `minimind/trainer/train_lora.py:35–45`、`train_pretrain.py:34–45`、`train_full_sft.py:34–45`。每个 micro-batch 始终除以 `accumulation_steps`，但到 epoch 末即使窗口未满也更新。以 2 个 micro-batch、配置累积 4 为例，对单位梯度累加得到 0.5，窗口平均应为 1。建议按实际窗口大小归一化，若采用 token 平均目标则按有效监督 token 数处理，并测试样本数不能整除窗口的情况。

2. **P1，梯度累积中途保存的断点无法等价恢复。** 观察来自 `minimind/trainer/train_lora.py:41–64` 和 `minimind/trainer/trainer_utils.py:106–125`。保存条件独立于 optimizer 更新边界，checkpoint 不保存 `.grad`。从原 `train_epoch` 提取函数，使用内存中的单参数平方损失模型、SGD、6 个 micro-batch、累积 4，在第 3 步保存并恢复。该点梯度为 -1.5，连续运行最终参数为 0.2800000012，恢复运行为 0.1449999958。测试隔离了文件写入和学习率变化，确认差异来自未保存的累积梯度。建议只在 optimizer 更新完成后保存可恢复断点，或者完整保存并恢复累积状态。Pretrain/SFT 具有相同保存结构，见两文件第 59–68 行。

3. **P1，断点未记录随机数状态，数据随机增强不能按中断位置重放。** 观察来自 `minimind/trainer/trainer_utils.py:106–121`、`minimind/trainer/train_lora.py:166–174` 和 `minimind/dataset/lm_dataset.py:25–37,109–114`。checkpoint 只含模型、优化器、epoch/step/world_size、日志 ID 和 scaler 等状态，未保存 Python、NumPy、CPU/CUDA RNG。恢复时重新按 epoch 设种子并跳过 batch 索引，跳过的样本不会执行原随机 system/think 处理，因此后续增强序列可能变化。建议保存 RNG、采样器和 optimizer update 计数，测试中断前后的数据与参数轨迹。当前 num_workers=0 的流程可先完成这项验证。

4. **P1，截断可产生零有效标签，训练 loss 变成 NaN。** 观察来自 `minimind/dataset/lm_dataset.py:91–116` 和 `minimind/model/model_minimind.py:255–257`。先截取前 `max_length` 个 token，再找 assistant 标签，没有检查 shift 后是否存在有效标签。使用真实本地 tokenizer 和原数据方法，构造长 system/user、后接正常 assistant，max_length 为 32，得到有效 shift 标签数 0，交叉熵为 NaN。训练循环未拒绝这种 batch。建议记录原始/截断长度、有效监督 token 数，对零标签样本预先剔除或重新切片，出现非有限 loss 时停止并保存样本定位信息。

5. **P2，未闭合 assistant 片段可能把 padding 当作监督目标。** 观察来自 `minimind/dataset/lm_dataset.py:98–115`。找不到完整结束标记时，label 填充可以延伸到补齐后的末端，之后未按 pad mask 清理。直接测试 `generate_labels`，输入 assistant 起始标记、一个内容 token 和三个 pad，得到内容及三个 pad 均参与监督。此条件针对缺失结束标记或模板不匹配等输入。正常完整模板通常有结束标记，截断填满序列时也没有额外 padding，本次未证明已有两样本触发该问题。建议保留有效长度与 attention mask，并增加模板兼容性测试。

6. **P1，正式训练没有验证集执行及最佳模型选择。** 观察来自 `minimind/trainer/train_lora.py:143–176`，入口只构建训练数据并按 epoch 运行，没有验证 DataLoader、验证 loss、早停或 best checkpoint。`configs/domain_lora.yaml:6–7` 虽有 validation/test 路径，现有入口不会读取。建议实现固定验证周期、按有效 token 汇总的验证损失、完整数据覆盖计数及最佳 adapter 选择，test 留待最终评测。

7. **P2，配置文件尚未成为可执行实验入口。** 观察来自 `configs/domain_lora.yaml:4–21` 与 `minimind/trainer/train_lora.py:70–96,101,168`。YAML 含绝对基座路径、validation/test、seed，但训练入口使用 argparse，不消费该 YAML，LoRA 种子仍硬编码为 42。现有 PowerShell 也没有 YAML 解析。`configs/本机实验.yaml:28–34` 建议 float16，领域 YAML 第 18 行为 bfloat16，需由最终运行配置明确选择。建议增加配置校验与最终解析配置导出，使每次实验能证明实际使用了哪些值。

8. **P1，基础权重加载不严格，且路径依赖工作目录。** 观察来自 `minimind/trainer/trainer_utils.py:141–149`。加载使用 `strict=False`，未检查缺失或多余键，权重路径默认由 `../out/{from_weight}_{hidden}.pth` 拼接。`train_lora.py:124` 没有传入独立基座目录。`--save_dir` 只影响导出的权重，resume 仍固定写 `../checkpoints`，见 `train_lora.py:61–64,106`。因此外层 `checkpoints/` 为空而真实断点位于 `minimind/checkpoints/`。建议基座使用完整路径和严格校验，导出、断点和运行记录各自显式配置目录。

9. **P2，日志缺少训练资源与优化器更新口径。** 观察来自 `minimind/trainer/train_lora.py:48–56`。日志 loss 是当前一个 micro-batch 的值，没有窗口/epoch token 加权平均，没有有效 token、optimizer step、峰值显存、吞吐、实际耗时或非有限值统计。学习率按 micro-batch 推进，见第 30 行，这属于现有调度定义，后续改为按 optimizer update 时需同步调整总步数与 warmup，不能直接搬用原步数。建议保存结构化逐步日志和运行汇总，记录调度单位。

10. **P2，缺少有界训练预算及保存隔离。** 观察来自 `minimind/trainer/train_lora.py:70–95,166–176`。入口没有 max_steps/max_updates，直接对数据运行完整 epoch。相同 lora_name 反复运行会覆盖相同导出与 resume 文件，见第 61–64 行。现有 smoke 脚本 `scripts/run_lora_official_smoke.ps1:37` 每一步保存一次，且 LoRA resume 仍保存全基座状态，见 `trainer_utils.py:95–108`。建议加入 optimizer update 上限、唯一 run ID 和保存频率配置，短测试使用明确小子集。

评测、运行脚本和过程证据还存在以下缺口。

1. **P1，推理“自动测试”缺少确定性与评分。** 观察来自 `minimind/eval_llm.py:54–94`。八个提示词只执行生成，逐题 seed 来自 `random.randint`，且没有先固定起始随机状态，生成始终 `do_sample=True`。程序没有参考答案、断言、评分或原始输出 JSONL。`results/evaluation/scorecard.csv:1` 为表头，`results/evaluation/README.md:3–7` 仍是未来评测要求。建议新增非交互 batch evaluator，固定题集、模板、生成参数和每题种子，提供 greedy 模式，保存逐题完整输出与评分依据。

2. **P2，单条速度记录不能用于性能提升结论。** 观察来自 `minimind/eval_llm.py:83–94`。计时涵盖 generate、streamer 终端输出及解码等开销，没有区分 prefill、首 token 延迟与 decode，未设置预热和统一重复测量。历史记录 `results/baseline/official-model-smoke-test.md:7–13` 的 16.32 tokens/s 明确属于一次短回答，其他两份 smoke 报告中的速度区间也应保留为当次运行记录。建议在统一长度和设备状态下单独测量延迟与吞吐，并保留原始耗时。

3. **P1，推理包装脚本的 Prompt 参数没有传入程序。** 观察来自 `scripts/run_official_inference.ps1:2,19–25`。脚本声明 `$Prompt`，调用参数里没有使用它，`eval_llm.py:67–70` 仍会等待输入模式选择。用户传入 Prompt 不会自动得到对应回答。建议增加明确的 prompt/file/batch 参数，并提供可结束的非交互模式。

4. **P1，文档中的正式训练 Python 路径错误。** 观察来自 `docs/执行路线-从开始到完成.md:139–141`。切换到 `E:\MiniMindProject\minimind\trainer` 后，`..\.venv\Scripts\python.exe` 指向 `E:\MiniMindProject\minimind\.venv`，实际环境位于外层 `E:\MiniMindProject\.venv`。建议改为项目根目录解析的绝对路径，或在该工作目录使用 `..\..\.venv\Scripts\python.exe`。这是文档模板问题，现有 smoke 包装脚本第 8–10 行从项目根目录构造环境路径是正确做法。

5. **P2，PowerShell 包装脚本没有可靠传递原生命令失败。** 观察来自 `scripts/run_lora_official_smoke.ps1:22–49`、`scripts/run_official_inference.ps1:19–29`、`environment/install-windows.ps1:18–23`。这些位置没有对 Python 返回的 `$LASTEXITCODE` 做检查，也未显式配置原生命令错误行为。仅设置 `$ErrorActionPreference='Stop'` 无法跨 PowerShell 环境保证 Python 非零退出会抛出终止错误。`scripts/check_environment.ps1:11–13` 已有检查，可作为保留模式。建议每个关键调用后检查退出码并清晰返回失败。

6. **P2，外层过程证据尚不能完整回放。** 观察是 results 中现有文件仅三份 smoke 摘要、评测说明与空表，未发现逐步训练原始日志、完整命令与结构化生成输出。`docs/实验执行记录.md:40–51` 保存了历史 loss 和参数摘要，但部分训练的累积步数、完整 seed 等没有同时记录。外层 `.gitignore:10` 还忽略 `results/**/raw_outputs.jsonl`，未来若沿用，需另有明确的归档位置和 manifest。建议每次运行保存 resolved config、命令、源码版本、数据/基座/adapter 文件校验值、stdout/stderr、逐题结果与失败记录。

本次完成了以下轻量验证，均未训练真实 MiniMind 权重。Python 使用已有 `.venv` 的 3.11.9，PyTorch 为 2.6.0+cu124，使用 `-B` 禁止生成字节码，模型与 tokenizer 访问设置离线模式。小模型验证和提取的训练循环在 CPU 上执行，adapter/checkpoint 只读加载到 CPU 或使用 mmap。

| 验证 | 实际结果 | 能支持的结论 |
| --- | --- | --- |
| B 零初始化 | 注入前后测试输出完全相同 | 初始 adapter 不改变该测试输出 |
| scaling 保存/恢复 | rank 2、alpha 8，恢复 scaling=4，测试误差 0 | 当前保存格式包含缩放量 |
| 空 adapter | 加载正常返回，B 非零元素为 0 | 加载器缺少完整性拒绝逻辑 |
| 重复注入 | 旧 A 未注册，旧 adapter 输出贡献仍为 0.25 | 注册参数与实际前向可以不一致 |
| half 基座再注入 | 报 Half/Float 类型不一致 | API 未继承 dtype |
| 真实 tokenizer 长提示截断 | 长度 32，有效 shifted labels=0，loss=NaN | 零监督样本可以进入现有损失计算 |
| 缺失 assistant 结束标记 | 三个 pad token 被标为有效 label | 异常片段需要有效长度约束 |
| 累积尾窗 | 2/4 窗口产生梯度 0.5，窗口均值为 1 | 固定除数缩小末尾梯度 |
| 原 train_epoch 的中途断点 | 连续参数约 0.28，恢复约 0.145 | 累积中途恢复不等价 |
| 现有两份 adapter | 各 48 个键、16 个目标、rank 8、196608 个 A/B 参数、16 个 scaling、16 个 B tensor 非零 | 文件含真实非零低秩权重，目标为 q/o |
| 现有 resume | 官方 LoRA、SFT smoke、Pretrain smoke 均记录 epoch 0、step 2、world_size 1，含 model/optimizer/scaler 等键 | 已有训练状态文件存在，未发现 RNG/梯度状态键 |

验证程序通过 PowerShell stdin 临时执行，未写入测试脚本。上述结果已记录在本报告，后续正式实现应把关键行为转成持久测试。本次没有验证真实模型合并误差、完整数据去重、正式问答质量、跨进程精确恢复、DDP 或真实训练峰值显存。

本机资源为有界改进提供了以下依据。历史环境记录 `environment/runtime-check.txt:3–10` 为 Python 3.11.9、PyTorch 2.6.0+cu124、CUDA 可用、bf16 可用。审计时直接导入也确认 Python/PyTorch 和 CUDA 可用。一次 `nvidia-smi` 读取显示 RTX 3060 Laptop、6144 MiB 总显存、2335 MiB 已用、3660 MiB 空闲。一次 psutil 读取显示物理内存 17024741376 bytes，可用 1649197056 bytes。这些都是瞬时状态，不能视为训练资源保证。

下列改进均为建议，尚未由本审计实施，也不代表效果或耗时承诺。

| 顺序 | 有界交付 | 建议范围 | 验收证据 |
| --- | --- | --- | --- |
| 1 | 正确性修复 | 显式 LoRA 目标、加载完整性、基座身份、重复注入与 dtype、零标签处理、累积尾窗和恢复边界 | CPU 测试覆盖初始等价、梯度、save/load、merge、错误文件拒绝、连续/恢复对照 |
| 2 | 配置与运行入口 | 统一 YAML/CLI、路径独立于 cwd、run ID、max_updates、有效配置导出、原生命令退出码检查 | 同一配置可从不同 cwd 执行并留下相同解析参数，错误能可靠返回 |
| 3 | GPU 短验证 | 保留现有 768×8 dense 官方基座，rank 8，micro-batch 1，seq 先 128 后 256，累积 4，num_workers 0，compile 关闭，先约 10–20 个 optimizer updates | 有限 loss、有效 token、实际步数、峰值 allocated/reserved 显存、耗时和完整日志 |
| 4 | 一次领域主实验 | 可先从约 200–1000 条经核验训练样本、约 50–100 条验证样本和至少 50 条冻结测试题起步。按主题和近重复内容切分，数据不足时如实缩小并披露 | 数据卡、许可说明、去重/切分记录、固定题集、基座与 adapter 全部原始输出 |
| 5 | 小规模消融 | 主实验稳定后，至多追加一个对照，例如 rank 4 与 8，或 q/o 与显式 q/v。一次改变一个因素，按验证集选择 | 相同数据、相同预算口径和评测配置下的真实对照表 |
| 6 | 项目书与过程证据 | 汇总已有资产、实现边界、训练预算、验收标准、失败样例和已完成结果。交互演示展示真实基座/adapter 身份及固定演示题 | 可复现命令、运行 manifest、测试报告、原始输出与清楚的局限说明 |

上述样本数、更新步数和参数只是起步预算。学习率可从现有领域配置的 1e-4、warmup 0.05 开始验证，见 `configs/domain_lora.yaml:16–17`，应根据真实验证结果调整。bf16 可用时可沿用现有 smoke 路径，混合精度、参数存储类型与硬件支持应写入最终配置。梯度累积增加有效 batch，不降低单个 micro-batch 的激活峰值。

本机优先串行占用 GPU，CPU 正确性测试与文档工作可以独立进行。系统可用内存目前较紧，正式任务应先测量实际余量，再决定数据量与序列长度。已有两样本 smoke 不足以保证 seq 256 或更长任务不会 OOM。本轮审计不建议将全量预训练、MoE、多卡或 RL 纳入最短交付路径，该选择属于基于现有证据和资源的范围建议。

值得保留的既有资产如下，保留不等于重新确认其全部历史结论。

| 资产 | 已观察或已有记录 | 保留用途及限制 |
| --- | --- | --- |
| 上游源码与 LICENSE | 固定 HEAD，工作树干净 | 作为来源基线，新实现单独管理变更 |
| `.venv/`、`environment/runtime-check.txt`、三份 requirements 文件、本地 PyTorch wheel | 环境快照、Windows 依赖与完整/portable lock 已存在 | 保留环境复现资产，审计未重装、未重新验证所有依赖 |
| `minimind-3/` | 本地 Transformers 模型、config、tokenizer、chat template、safetensors 已存在 | 保留已有推理路径，不能默认与原生 LoRA 分支互通 |
| 官方 full SFT 三处副本 | `weights-pytorch/full_sft_768.pth`、`out/full_sft_768.pth`、`minimind/out/full_sft_768.pth` 均为 137683346 bytes，SHA256 一致 | 当前三处加载约定可追溯，后续用显式路径减少重复；本次未删除副本 |
| 官方 mini 数据 | Pretrain 为 1241043656 bytes，SFT 为 1739201170 bytes，与历史记录大小一致 | 本地数据可复用，行数和全文件哈希沿用历史记录，本次未重扫约 3 GB 数据 |
| `environment/artifact-checksums.txt:1–4`、`docs/实验执行记录.md:27–32` | 历史记载 Pretrain 1270238 行、SFT 905718 行及 SHA256 | 保留来源和完整性记录，明确历史记录与本次复核范围 |
| 三份 smoke JSONL | `data/processed/pretrain_smoke.jsonl`、`sft_smoke.jsonl`、`lora_smoke.jsonl`，后两者内容/哈希完全相同 | 作为链路回归样例，不能相互充当独立训练集和测试集 |
| Pretrain/SFT smoke 权重 | `out/smoke_pretrain_768.pth`、`out/smoke_full_sft_768.pth` 各为 137684570 bytes | 保留教学训练产物，不能视为正式能力模型 |
| 两份 adapter | `out/lora_smoke_768.pth` 为 408882 bytes，`out/lora_official_smoke_768.pth` 为 409414 bytes | 分别绑定 smoke full SFT 与官方 full SFT，保留可运行兼容性样例 |
| 原生 resume 文件 | `minimind/checkpoints/` 中四份 resume，官方 LoRA 约 277.7 MB，Pretrain/SFT smoke 各约 786.7 MB | 保留训练过程证据，存在上文恢复限制；外层 checkpoints 目录没有这些文件 |
| 三份 baseline Markdown | 保存一次固定问答、官方 PyTorch 自动提示词加载、官方基座 LoRA smoke 摘要 | 原样保留历史数字及其 smoke 定位，不能推导领域提升 |
| 中文项目书、技术文档、执行路线、数据卡和评分模板 | `docs/`、`data/domain/DATA_CARD.md`、`results/evaluation/` | 保留可用结构，修正路径并把待完成项与实测结果明确分开 |

本次对若干关键资产重新计算的 SHA256 如下。

| 文件 | SHA256 |
| --- | --- |
| 三处官方 `full_sft_768.pth` 副本 | `5b8c49f6c9d965092e651cafeeaeb8705558632b3fd4ac8ab319cbc5a3cbc4a0` |
| `out/lora_official_smoke_768.pth` | `9f544b75a7445e92e21ab2931631e9fbab9d938b53b0acd52f41aee6aa60e3b9` |
| `out/lora_smoke_768.pth` | `665168493286f5751c31be5fffd95ffac2368a7974ec75a9b8f33803b44481e3` |
| `data/processed/sft_smoke.jsonl` 与 `lora_smoke.jsonl` | `02317fb1ec78eb731fbb2c6b0c205a6667d044fb1875df0db4d5eba1e05013d3` |

历史结果的引用应继续保持原有限定。`docs/实验执行记录.md:40–51` 记载 Pretrain 两步 loss 为 8.8764、8.5003，SFT 为 8.4031、8.4801，smoke 基座 LoRA 为 8.2055、8.4792，官方基座 LoRA 为 2.1470、2.8495。这些来自不同样本或不同基座的短流程记录，无法构成模型能力提升或收敛结论。本审计未新增正式训练或评测成绩。

本报告唯一新增文件为 `F:\looking work\minimind-lab\docs\audits\original-code-audit.md`。为写入报告仅创建了该位置所需的目录，原项目源码、脚本、配置、文档、数据、权重与结果均未编辑。完整实现、交互演示和正式训练评测由其他工作单独完成，本报告仅交付只读审计及改进依据。
