# 交付验收与复现证据

本章保留首轮交付验收。第二轮实测见[优化记录](08-optimization-v2.md)，最新复核、364 项 Python 测试、52 项前端测试和交付边界见[多维复核](11-review-and-roadmap.md)。

本轮交付 MiniMind CSLab 的源码、数据、实验、报告、演示与全流程文档。基于已有计算机基础方向，将任务收窄为中文计算机系统四选一领域适配。新增实现与文档使用 AI 辅助开发和多子任务交叉审阅，模型架构、tokenizer 和基座权重归上游。

## 交付清单

| 范围 | 已交付内容 | 证据入口 |
| --- | --- | --- |
| 立项与解构 | 原实现审查、问题优先级、目标及贡献边界 | [项目书](01-project-book.md)、[原代码审计](audits/original-code-audit.md) |
| 项目本体 | 数据、LoRA、训练恢复、独立评测、统计报告、本机 HTTP 演示 | [架构说明](02-architecture.md)、仓库 `minimind_lab/` |
| 数据 | 168/48/72 行，56/16/24 个场景族，整族留出与答案均衡 | [数据卡](../data/DATA_CARD.md)、[修订记录](audits/data-review-resolution.md) |
| 正式训练 | qo-r4、qo-r8、qkvo-r8 三组各三轮，单训练种子 42 | [快照摘要](../experiments/local-3060-v1/artifact-manifest.json)、[实际结果](06-results.md) |
| 独立挑战 | 120 道页面置换题，60 族，精确算法单独计分 | [挑战说明](../challenges/paging/README.md)、[挑战报告](../experiments/local-3060-v1/challenge-report/index.html) |
| 过程记录 | 数据修订、真实断点恢复、集成缺陷与回归检查 | [开发过程](04-development-process.md)、[集成审阅](audits/integration-review.md) |
| 展示与答辩 | 真实模型页面、可打印手册、演示顺序及问答 | [演示与答辩](05-demo-and-interview.md)、[全流程手册](handbook.html) |

## 自动化验收

完整 CPU 测试共 161 项全部通过，逐项结果保存在 [unit-tests.txt](../experiments/acceptance/unit-tests.txt)。测试使用现有 Python 3.11 环境并设置 `CUDA_VISIBLE_DEVICES=-1`，覆盖数据、LoRA、标签屏蔽、恢复、推理接口、统计、报告、参考算法、本机 HTTP 和手册渲染。HTTP 用例使用模拟模型，真实 GPU 页面推理单独记录。

CPU 小模型恢复用例覆盖 dropout 0.15 与不足梯度累积窗口，并核对连续训练与恢复后 adapter 逐位一致。真实 qo-r4 在第一轮停止后恢复完成三轮，其成功记录不能外推为跨 GPU 逐位确定性证明。

独立发布审阅发现的元数据一致性缺口已补齐。新增 12 项发布回归在内存中修改记录并重新计算匹配的文件摘要，确认基座、adapter、数据、源码、解码、最佳 epoch/NLL、预测参考和模式冲突仍被拒绝。原始基线实际再生成三份报告，变更案例复用既有报告以减少重复统计，见[回归代码](../tests/test_release_verification.py)与[独立发布审阅](audits/release-review.md)。

运行以下命令可以复查发布记录。无需加载基座，也无需 GPU。

```powershell
python -m unittest discover -s tests -v
python -m minimind_lab audit-data
python scripts/build_paging_challenge.py --audit-only
python scripts/verify_release.py --output runs/release-verification.json
```

[发布核验结果](../experiments/acceptance/release-verification.json)核对数据、53 个发布文件摘要、训练输入与源码、配置、选择记录和三份报告的完整再生成。基座与 adapter 二进制未纳入源码发布，离线检查只能核对记录中的身份，不能证明一个缺失的权重文件真实存在或重新完成 GPU 测量。

提交前还从 Git 暂存区导出独立源码快照，在导出目录重新执行全部 CPU 测试、数据审计和发布核验。该过程使用同一 Python 依赖环境，验证源码、tokenizer、数据和报告不依赖原工作目录，未验证全新依赖安装或离线 GPU 重训。结果见 [独立快照验收](../experiments/acceptance/staged-source-verification.json)。

## 浏览器真实推理验收

实际打开 `http://127.0.0.1:8765/`，载入 `scheduling.006.v1`，分别运行基座与预选 qkvo-r8。页面显示实际四项分数、原始生成、模型切换加载耗时及推理计时。两者均排序选择 D，本题参考答案为 A，保留错误输出。基座原始生成为 `D. 只增加任务`，六 token 内未满足单字母解析规则。qkvo-r8 原始生成为 `D`，格式有效。

![真实适配器推理验收页面](../experiments/acceptance/demo-qkvo.jpg)

这次单题操作用于验收完整推理链路，不加入主测试或修改选型。浏览器单次延迟包含预热、首次加载和当时机器负载影响，不据此比较模型速度。服务仅监听本机，未公开部署。

全流程手册的中文正文、长表和嵌入图表已在浏览器查看，见[结果章节截图](../experiments/acceptance/handbook-results.jpg)。临时手册预览服务验收后关闭，手册可直接以本地 HTML 打开。本次浏览器尺寸覆盖没有生效，因此没有将窄屏布局列为已完成的视觉验收。

## 统计结论验收

主候选严格由最低验证 answer+EOS NLL 选择为 qkvo-r8。其测试选项排序准确率 19/72，即 26.39%，基座 17/72，即 23.61%。差值为 +2.78 个百分点，配对场景族 bootstrap 95% 区间为 [-4.17, +9.72] 个百分点，尚未证明稳定知识能力提升。qo-r8 测试达到 27.78%，未据此改变主候选。

冻结模型后的探索性页面置换挑战中，基座与主候选均为 25%，独立精确求解器为 100%。工程验收通过与模型能力目标分别记录。单种子、小规模 AI 合成数据、共享概念及缺少独立人类专家全面审题仍限制外推。

## 原项目、版本控制与发布范围

原 `E:/MiniMindProject` 作为只读来源保留。最终复核其内层上游仓库 `minimind` 的 HEAD 为 `6c774d858ac7069e89c45c9968420438df8d0bb8`，porcelain、暂存与未暂存 diff 均为空，见[原源码状态](../experiments/acceptance/original-source-state.json)。外层目录没有 Git 仓库，未对其全部大数据和历史输出建立前后字节快照。

新仓库位于 `F:/looking work/minimind-lab`，复用电脑已有 Git 身份进行本地提交。未配置远端、未推送、未上传模型或数据。`runs/` 中保留实际 adapter、恢复文件和原始运行记录，源码 Git 排除大权重与二进制训练产物。复制文件的上游许可和摘要保存在 [第三方说明](../THIRD_PARTY_NOTICES.md)及 `vendor/minimind/provenance.json`。新增代码与合成数据的对外发布许可仍待所有者选择。

上游模型文件保留两处既有行尾空白，以维持已记录的来源与训练源码摘要。`.gitattributes` 仅对该文件豁免行尾空白检查，其余提交内容执行正常空白检查。

Windows 本机测试与 GPU 实验已执行。GitHub Actions 已配置 Windows/Ubuntu CPU 检查，云端尚未运行。未宣称 Linux GPU 验证、生产鉴权、外网服务、完整从零预训练或通用问答质量。
