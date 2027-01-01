# 第三方组件与贡献边界

本项目使用 MiniMind 的模型实现及 tokenizer，作者和上游归属保留。

| 组件 | 来源 | 本地文件 | 许可记录 |
| --- | --- | --- | --- |
| MiniMind 模型 | [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | `vendor/minimind/model/model_minimind.py` | `vendor/minimind/LICENSE` |
| MiniMind tokenizer | 同上，本机已有副本 | `vendor/minimind/model/tokenizer*.json` | 随上游代码保留 Apache-2.0 声明，未单独声称拥有词表权利 |
| PyTorch 与 Transformers | 官方发布包 | 依赖安装，不随源码复制 | 各组件原许可 |
| 官方 full SFT 模型权重 | 用户本机已取得的 MiniMind 权重 | 通过 `--weights` 只读引用，未纳入 Git | 权重许可应以其实际发布页为准，代码许可不能替代模型许可审查 |

原本机仓库的 HEAD 为 `6c774d858ac7069e89c45c9968420438df8d0bb8`，独立源码审计确认原仓库工作树干净。本项目将复制文件的 CRLF 统一为 LF，未修改模型算法。`vendor/minimind/provenance.json` 同时保留原文件及本项目文件 SHA256。

本项目新增的数据管道、LoRA 包装层、训练管理、评测统计、报告、演示、测试及文档为本轮构建内容。MiniMind 架构和预训练权重属于上游成果。合成题目由 AI 辅助编写，自动结构校验不能代替独立专家审题。

本项目新增代码与合成数据的发布许可尚待所有者选择。当前文档没有额外授予开源或商业使用许可。未选择许可不影响本机运行与验收。
