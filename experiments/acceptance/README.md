# 本机验收证据

本目录保存实际执行后的验收记录，不包含模型权重。

| 文件 | 用途 |
| --- | --- |
| [unit-tests.txt](unit-tests.txt) | 工作目录中的全量 CPU 测试逐项结果 |
| [data-audit.json](data-audit.json) | 主数据结构、场景族切分与答案分布检查 |
| [challenge-audit.json](challenge-audit.json) | 独立页面置换挑战数据检查 |
| [release-verification.json](release-verification.json) | 发布摘要、语义一致性与完整报告再生成检查 |
| [staged-source-verification.json](staged-source-verification.json) | 从 Git 暂存区导出源码后的测试、数据和发布检查及被测文件摘要 |
| [staged-unit-tests.txt](staged-unit-tests.txt) | 独立源码快照中的全量 CPU 测试 |
| [original-source-state.json](original-source-state.json) | 原上游 Git 源码状态及证据范围 |
| [demo-qkvo.jpg](demo-qkvo.jpg) | 真实 qkvo-r8 页面推理，保留错误答案 |
| [handbook-results.jpg](handbook-results.jpg) | 中文手册结果图表的浏览器排版验收 |

HTTP 自动测试使用模拟模型。真实模型页面推理和正式 GPU 训练分别有独立记录，单题演示不追加为测试样本。快照验收继续使用本机现有依赖环境，没有重新验证全新安装或重跑 GPU 训练。

详细范围见 [最终验收](../../docs/07-acceptance.md)与[独立发布审阅](../../docs/audits/release-review.md)。
