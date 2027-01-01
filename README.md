# MiniMind CSLab

面向小显存设备的 MiniMind 领域适配与可复现实验平台。以操作系统和计算机系统中文单选题为受限任务，完成数据构建、LoRA 训练、验证选择、独立评测、统计报告和本地演示。

模型架构与基础权重来自 [MiniMind](https://github.com/jingyaogong/minimind)。本项目新增了显式目标层 LoRA、按监督 token 归一化的训练器、带恢复状态的检查点、题族隔离数据、配对统计和工程验收。LoRA 方法依据 [原始论文](https://arxiv.org/abs/2106.09685)。

三组本机训练已完成。验证集预选的 qkvo-r8 在主测试上的选项排序准确率为 26.39%，基座为 23.61%，差值区间包含零，尚未证明稳定知识能力提升。独立页面置换挑战中，两者均为 25%，精确算法为 100%。单字母生成格式在固定六 token 预算内明显改善，质量结论与工程完成情况分别报告。

## 第二轮优化

本轮保留首轮训练、数据和报告，新增共享 prefill 推理、验证集温度校准与拒答策略，以及带完整计算轨迹的 FIFO/LRU 工具。模型候选、建议是否采信、确定性工具结果分别展示。详细设计、实测对照和限制见[第二轮优化记录](docs/08-optimization-v2.md)。

本机 RTX 3060 Laptop 上，qkvo-r8 的完整请求中位耗时从 71.48 ms 降至 49.21 ms，约加速 1.45 倍。两种模型的 672 组成对检查全部一致，最大选项分数误差为零。测试知识准确率仍为 26.39%；当前验证集没有合格的接受阈值，工作台对模型候选提示暂不采信。

新版工作台使用已有本机环境与已选 adapter。页面置换功能无需加载模型，也不访问外部服务。

```powershell
& 'E:/MiniMindProject/.venv/Scripts/python.exe' -m minimind_lab.assistant_demo --weights 'E:/MiniMindProject/weights-pytorch/full_sft_768.pth' --adapter qkvo-r8=runs/main/qkvo-r8/adapter.pt --calibration experiments/optimization-v2/calibration/calibration.json --port 8765
```

打开[本地工作台](http://127.0.0.1:8765)。原演示仍保留，启动时同样需要显式传入 `--weights`，完整命令见后文。离线运行 `python scripts/verify_optimization.py` 可核验新增证据并重放校准计算。

## 从这里阅读

- [项目书](docs/01-project-book.md)说明需求、范围、价值和验收条件。
- [全流程手册](docs/handbook.html)整合项目书、实现、实验、过程和答辩材料，可在浏览器中打印。
- [架构与源码说明](docs/02-architecture.md)区分上游实现与新增贡献。
- [实验协议](docs/03-experiment-protocol.md)固定数据、训练、选型和测试规则。
- [实际实验结果](docs/06-results.md)给出测量值、负结果与能力边界。
- [最终验收](docs/07-acceptance.md)链接测试和复现证据。
- [详细技术参考](docs/09-technical-reference.md)说明模块、算法、API 和复现操作。
- [开发日志与问题处理](docs/10-development-log.md)记录问题原因、采用策略和验证方式。
- [多维复核与优化路线](docs/11-review-and-roadmap.md)区分本轮修正和仍需新实验的方向。
- [原始代码审计](docs/audits/original-code-audit.md)与[原项目评估](docs/audits/original-project-assessment.md)保留改造依据。

## 核心实现

| 部件 | 实际功能 |
| --- | --- |
| 数据管道 | 原创合成题族、确定性选项变体、主题分层整族切分、格式与摘要审计 |
| LoRA | `nn.Module` 包装、显式 q/o 或 q/k/v/o、矩形 GQA 投影、冻结基座、严格加载与一次性合并 |
| 训练器 | prompt/padding 屏蔽、拒绝静默截断、token 加权累积、AMP、有限值检查、验证 NLL 选型 |
| 断点恢复 | epoch 边界保存 adapter、优化器、scaler、Python/Torch/CUDA RNG，并核对配置和数据身份 |
| 评测 | A/B/C/D 单 token 条件概率排序、独立短贪心生成、同步 CUDA 计时、逐题输出 |
| 统计与报告 | 分主题准确率、无效输出率、题族 bootstrap 区间、配对差值、离线 HTML 和原始数据审阅 |
| 参考算法挑战 | FIFO/LRU 独立实现交叉核验与独立分布挑战，检查算法推理边界 |
| 本地演示 | 仅监听 `127.0.0.1`，实际基座/adapter 推理，不提供伪造模型输出 |

## 运行环境

使用 Python 3.11。已测直接依赖为 PyTorch `2.6.0+cu124`、Transformers `4.57.6`。完整本机环境由实验清单记录，未声称所有新版依赖和平台均经过验证。项目元数据将 Python 范围限定为 `>=3.11,<3.14`，与固定 PyTorch 版本的二进制发行范围协调。当前完整实验仅在 Python 3.11 验证。[PyTorch 2.6.0 发行文件](https://pypi.org/project/torch/2.6.0/#files)

从源码目录执行命令。先按 [PyTorch 官方安装说明](https://pytorch.org/get-started/previous-versions/)安装适合设备的 2.6.0 wheel，再安装其余依赖。以下使用 PowerShell。

当前交付方式为完整源码目录，包含 `vendor/`、`data/` 和 `web/`。独立 wheel 的资源打包与安装后路径解析尚未完成验收，`pip install .` 不替代完整源码交付。本轮没有完成新的隔离环境联网安装，CI 云端运行也尚未执行。

```powershell
python -m venv .venv
$Python = Join-Path $PWD '.venv/Scripts/python.exe'
# 完成与设备匹配的 PyTorch 安装后继续
& $Python -m pip install -c environment/constraints-tested.txt -r requirements.txt
& $Python scripts/check_project_config.py --check-installed
& $Python -m minimind_lab doctor
& $Python -m minimind_lab audit-data
& $Python -m unittest discover -s tests -v
```

前端回归使用 Node.js 22 或更高版本的内置测试运行器，仅用于开发验收，工作台运行无需 Node.js。

```powershell
node --test tests/frontend/workbench.test.cjs
```

本电脑可以直接复用既有环境，无需重新安装。下面的路径只用于本机快捷运行，程序本身通过参数读取权重位置。

```powershell
$Python = 'E:/MiniMindProject/.venv/Scripts/python.exe'
$Weights = 'E:/MiniMindProject/weights-pytorch/full_sft_768.pth'
& $Python -m minimind_lab doctor
```

权重必须是匹配 768 hidden、8 层、6400 词表配置的可信 MiniMind 原生 `full_sft_768.pth`。本仓库不附带模型权重，不会自动执行远程模型代码或下载权重。不要把 Transformers `model.safetensors` 直接作为 `--weights` 输入。

## 数据与测试

```powershell
& $Python scripts/build_dataset.py --help
& $Python -m minimind_lab audit-data
& $Python -m unittest discover -s tests -v
```

[数据卡](data/DATA_CARD.md)记录来源、合成方式、切分和限制。`data/manifest.json` 固定数据与生成器摘要。每族的选项与问法变体存在相关性，统计单位采用题族。测试集没有参与参数更新或模型选择。

## 完整实验

```powershell
& $Python scripts/run_experiments.py --weights $Weights --output runs/reproduction-v1
```

该命令串行完成三组 LoRA 训练，先写入验证 NLL 选型记录，再评测 validation/test 并生成报告。每组固定三轮、seed 42、batch 1、累积 8、bf16、长度上限 384。q/o 的 rank 4 与 8 比较容量，同 rank 8 的 q/o 与 q/k/v/o 比较目标层及相应参数预算。

单组训练与恢复示例如下。`--stop-after-epoch` 提供可控中断点，checkpoint 只承诺 epoch 边界恢复。

```powershell
& $Python -m minimind_lab.training --weights $Weights --config configs/qo-r4.json --output runs/single --stop-after-epoch 1
& $Python -m minimind_lab.training --weights $Weights --config configs/qo-r4.json --output runs/single --resume
```

推理时同时校验基座与 adapter 摘要。adapter 元数据与权重分别为 `adapter.json`、`adapter.pt`，需要放在同一目录。

```powershell
& $Python -m minimind_lab.evaluate --weights $Weights --split test --output runs/manual-test --experiment base=base --experiment qo-r4=runs/single/adapter.pt
& $Python -m minimind_lab.report --input runs/manual-test/base-likelihood.jsonl --input runs/manual-test/qo-r4-likelihood.jsonl --output runs/manual-report --csv
```

## 本地演示

```powershell
& $Python -m minimind_lab.demo --weights $Weights --adapter qo-r4=runs/single/adapter.pt --port 8765
```

打开 [本地演示页面](http://127.0.0.1:8765)。候选分数仅在 A/B/C/D 内归一化展示，不能当作经过校准的正确概率。独立贪心输出单独保留，排序正确不代表自由生成遵循格式。

## 目录与证据

```text
minimind_lab/    数据、LoRA、训练、推理、统计、报告和演示
configs/         三组固定实验配置
data/            题族目录、三份数据、来源、数据卡及摘要
challenges/      页面置换独立挑战
tests/           CPU 自动测试与回归检查
scripts/         数据构建、串行实验、手册及证据工具
docs/            项目书、架构、协议、过程、结果、验收和答辩
experiments/     可版本化的真实运行记录与预测快照
vendor/          上游模型、tokenizer、原许可和来源记录
runs/            本机训练 adapter、恢复文件和临时日志，Git 忽略
```

生成手册使用 `python scripts/build_handbook.py`。生成评测报告仅需标准库和已有预测文件，不要求 GPU。CI 配置执行 Windows/Ubuntu CPU 测试，云端实际通过情况以运行记录为准。

运行 `python scripts/verify_release.py` 可离线核对全部已发布证据摘要、训练输入与源码、选型规则以及三份报告的完整再生成。独立挑战可用 `python scripts/build_paging_challenge.py --audit-only` 检查，精确算法基线通过 `python scripts/evaluate_reference.py --output runs/reference-reproduction` 重跑。

## 结论边界

- 合成题规模小，未经独立人类专家完整审题，无法代表真实考试或生产问答。
- 每个主题只留出少量题族，相近基础概念仍可能出现在不同集合。结构去重不能证明语义无泄漏，基座预训练污染无法排除。
- 单种子训练无法刻画优化随机性，bootstrap 区间反映当前题族采样的不确定性。
- 训练只监督答案字母与 EOS，没有验证长回答或解释正确性。
- 本轮没有完整从零预训练，也没有证明通用助手能力。原 E 盘 smoke 产物保持不变。
- 内存测量为 PyTorch allocated/reserved 峰值，排除驱动和桌面进程开销。机器负载未隔离，性能值只作本机描述。
- 本地 HTTP 演示尚未建设生产鉴权、并发调度、服务监控或公网部署。

新增代码与数据的对外发布许可待所有者选择。第三方来源与适用范围见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
