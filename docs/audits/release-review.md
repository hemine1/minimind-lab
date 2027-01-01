**独立发布验收审阅**

本报告审阅 `F:/looking work/minimind-lab` 的核心实现、发布脚本、`experiments/local-3060-v1`、结果与协议文档，以及上游归属和原项目保留证据。数字和结论边界检查通过。初审发现的验证脚本身份核验缺口已由主流程修复，本审阅者新增的 12 项回归全部通过。主流程完整 161 项通过日志也已核对。Git 提交作为后续本地交付收尾，最终 Git 状态由主流程确认。初审历史发现保留在正文，本轮复核附录更新其状态和证据边界。

本次只写入 `docs/audits/release-review.md`。所有计算使用 `python -B -` 和 Python 标准库，未运行 GPU 训练或推理，未导入 PyTorch，未启动服务、监听端口或派生子任务。报告再生成的文件写入全部重定向至内存，未创建临时目录或字节码。没有修改核心、已记录哈希文件或验证脚本。

**已通过的实物和数字检查**

| 检查 | 直接复核结果 |
| --- | --- |
| 发布文件完整性 | `artifact-manifest.json` 中 53 个文件逐一 SHA256 相符，目录内没有遗漏登记的其他发布文件，manifest 自身除外 |
| 数据 | train/validation/test 为 168/48/72 行，56/16/24 个场景族。每族三个变体，三个 split 的题族互斥。各答案字母分别出现 42/12/18 次。现有数据审计通过 |
| 训练配置与记录 | 三组配置均为 seed 42、3 epochs，完成标记为真。每组累计 63 次更新、1,008 个监督 token。配置、数据和训练源码摘要与当前文件相符 |
| 参数与资源 | 从总参数扣除 adapter 均得到基座 63,912,192 个参数。qo-r4/qo-r8/qkvo-r8 可训练参数为 98,304/196,608/344,064。累计循环计时为 40.449313/38.642530/46.072825 秒，显存四舍五入后与结果表一致 |
| 恢复计时 | qo-r4 按明确登记的第 1、3 epoch 调用终点相加，得到 40.45 秒。没有把累计计时重复相加或漏掉第一段 |
| 实际二进制 | 只读重算本机基座与三份 `runs/main/*/adapter.pt`，均匹配发布记录。没有加载张量或执行模型前向 |
| 评测数据身份 | 15 份预测 JSONL 共 1,128 行，逐模式 ID 全集及每行题族、主题、参考答案、题干、选项均与对应主数据或挑战数据一致 |
| 评分 | likelihood 预测等于已记录四选项分数的 argmax。generation 原文用现有完整匹配规则重解析后一致。无效输出保留在分母 |
| 评测 metadata | 另行检查全部 10 份模型 metadata 和 1 份求解器 metadata。当前快照中的基座、adapter、数据摘要、split、模式名、解码配置、源码摘要和统计汇总相互一致。此项由本次额外检查完成 |
| 报告再生成 | 在内存中执行现有报告生成器，三组 `summary.json` 结构和 HTML、Markdown、CSV 文字与发布件一致，文本读取按通用换行规则比较 |
| 独立统计重算 | 另写标准库聚合和 bootstrap 逻辑，没有调用 `metrics.summarize` 或 `metrics.compare`，重现全部 15 个模式的准确率和区间，以及主配对差值 |
| 挑战求解器 | 重新执行固定种子 20270101 的 `validate_solvers(10000, SEED)`，20,000 次完整轨迹比较和 70,000 次 LRU 容量单调性比较通过，返回字典与归档 `validation.json` 完全一致 |

**验证 NLL 选型与测试结果**

训练损失源码对 shifted labels 使用交叉熵求和，再除以有效监督 token 数。prompt 和 padding 屏蔽，目标为答案加 EOS。每轮按严格更低的 validation NLL 更新最佳 checkpoint，因此平局保留早期 epoch。编排只在三份 adapter 中按 validation NLL 选主候选，并在调度 validation/test 评测之前写入选择记录。

| 候选 | 最佳验证 NLL | 最佳 epoch | 主测试 likelihood 正确数 |
| --- | --- | --- | --- |
| qo-r4 | 0.7268158582349619 | 3 | 18/72 |
| qo-r8 | 0.7233314048498869 | 3 | 20/72 |
| qkvo-r8 | 0.7114215269684792 | 3 | 19/72 |

`selection.json` 正确选择 qkvo-r8，`docs/06-results.md` 没有用测试较高的 qo-r8 替换主候选。选择记录、history、adapter、status 的 NLL 与 epoch 当前相符。本次核验的是保存值和执行逻辑，未重新计算模型前向 NLL。

本机原始 `runs/main/selection.json` 最后修改于 2027-01-01 06:34:09 UTC，首份最终测试 `base-likelihood.jsonl` 为 06:34:52 UTC，挑战基座预测为 06:35:45 UTC。命令日志、源码执行顺序和这些本地时间相互支持测试前锁定。选择文件没有独立可信时间戳，发布副本也不是不可修改的预注册记录，因此这些证据支持本地流程一致性。

| 模式 | 正确数 | 准确率 | 95% 题族 bootstrap 区间 | 无效数 |
| --- | --- | --- | --- | --- |
| base likelihood | 17/72 | 23.61% | [18.06%, 29.17%] | 0 |
| base generation | 0/72 | 0.00% | [0.00%, 0.00%] | 72 |
| qo-r4 likelihood 与 generation | 各 18/72 | 25.00% | [18.06%, 31.94%] | 各 0 |
| qo-r8 likelihood 与 generation | 各 20/72 | 27.78% | [19.44%, 36.11%] | 各 0 |
| qkvo-r8 likelihood 与 generation | 各 19/72 | 26.39% | [16.67%, 36.11%] | 各 0 |

主配对中改进 12 题、退化 10 题、共同正确 7 题、共同错误 43 题。差值为 2/72，即 +2.78 个百分点。按题族排序，以种子 42 整族有放回抽样 5,000 次，使用线性插值百分位数，差值区间为 [-4.17, +9.72] 个百分点，与文档完全一致。区间包含零，文档没有把它表述为稳定能力提升。测试四个答案各 18 条，固定猜任一字母确为 25%。

挑战上基座和主候选均为 30/120，求解器为 120/120。重算区间分别为 [18.33%, 30.85%]、[15.00%, 36.67%]、[100.00%, 100.00%]，与结果表一致。参考求解器被明确区分为构建答案的精确算法。

**单种子、数据和归属边界**

结果文档、实验协议、数据卡和发布记录对于以下限制一致。三组均只有训练种子 42，没有训练随机性估计。288 行来自 96 个命名场景族，主测试只有 24 族，同族变体相关，基础概念可能跨集合。题族 bootstrap 没有覆盖更高层共享概念的相关性，区间可能偏窄。数据由 AI 编写并二次 AI 审阅，缺少独立人类专家全面复核，预训练污染、干扰项难度和文本线索无法排除。q/o 与 q/k/v/o 比较同时改变目标层和参数量，文档没有把差异全部归因于 k/v。挑战标为探索性并禁止用于重选主模型。

`THIRD_PARTY_NOTICES.md` 保留 MiniMind 作者与上游链接，Apache-2.0 LICENSE 随 vendor 保留，模型架构和基础权重归属于上游。五个 vendor 文件的发布摘要和原始摘要均匹配，并逐字节确认只发生 CRLF 到 LF 的替换。新增实现与上游成果的贡献边界清楚。文档明确保留模型权重许可核对与新增代码、数据发布许可选择事项，本报告没有替这些事项给出授权结论。

对 `E:/MiniMindProject/minimind` 只读执行 Git 复核，HEAD 为 `6c774d858ac7069e89c45c9968420438df8d0bb8`，远端为 `https://github.com/jingyaogong/minimind.git`，包含未跟踪文件的 porcelain 输出为空，暂存与未暂存 diff 为空。与此前原始代码审计一致。另重算原项目的官方基座、两份旧 adapter、`lora_smoke.jsonl`，均与此前记录摘要一致。

上述证据足以支持上游受 Git 跟踪源码和已抽查资产保持一致。外层 `E:/MiniMindProject` 不是 Git 仓库，忽略文件与未抽查的大数据也没有完整的操作前后清单。因此 `docs/06-results.md` 中覆盖整个原项目的“保持不变”表述，其可独立证明的范围仍限于上述证据，无法据此证明所有原目录文件逐字节未变。这是证据范围缺口，本次没有观察到原文件被修改。

**初审历史发现的验证脚本缺口，已修复**

审阅的 `scripts/verify_release.py` SHA256 为 `1f00541de9e5a0450c3acb07eb3148ac5f7e69bc70ff8fc66af7596ac3782eeb`。第 35–37 行核对发布文件字节，第 43–56 行核对部分训练身份，第 65–74 行从 JSONL 重算报告。整个函数没有解析任一 `*-metadata.json`。文件哈希匹配只能表明文件与清单一致，无法建立这些记录之间的语义一致性。

| 级别 | 具体缺口及位置 | 可直接补充的核对 |
| --- | --- | --- |
| P1 | 第 43–56 行没有比较 `manifest.base_sha256` 与 `adapter.base_sha256`，也没有建立三组候选和 base 评测的共同基座身份 | 三组训练 manifest、adapter、全部模型评测 metadata 使用同一基座摘要。可选提供本机权重路径时再核对实际文件，源码发布可只核对一致性并披露未携带二进制 |
| P1 | validation/test/challenge 的模型 metadata 完全没有被读取，错误的 adapter、数据摘要或模式名不会触发身份错误 | 要求预定 metadata 文件齐全，核对 `name`、`split`、`dataset_kind`、`data_sha256`、`base_sha256`、`adapter_sha256`。base 的 adapter 摘要应为 null，候选摘要应匹配选择和训练记录，挑战数据应指向挑战 test 文件 |
| P2 | metadata 的 `seed`、`dtype`、`decoding` 和 `summaries` 不参与验证 | 对照已登记协议核对种子、精度、贪心设置、validation/challenge 的 0 token 与主 test 的 6 token，以及 metadata 汇总和实际逐题重算结果 |
| P2 | 第 55 行只验证训练源码，评测 `environment.source_hashes` 没有核对 | 核对评测涉及的 evaluate、runtime、data、LoRA、模型与 tokenizer 摘要，并与对应训练记录衔接。metadata 中记录的错误 evaluate 摘要当前不会被发现 |
| P2 | reference solver 的 metadata 也仅做文件字节核验 | 对照挑战数据和 `paging.py` 核对 `data_sha256`、`implementation_sha256`、求解器角色字段和重算 summary |
| P2 | 第 51 行只比选择记录 NLL 与 history 最低值，没有联查 adapter/status 的最佳 NLL 和 epoch | 将选择、adapter、status、history 的最低 NLL 与对应最早 epoch 一起核对，并检查有限值、请求 epoch 数和预定候选全集 |
| P2 | 第 66 行直接 glob JSONL，报告只约束模式彼此配对，没有把预测身份与原始数据逐行联查 | 核对预定模式集合、每份文件的 mode 与文件名、ID 全集以及题族、主题、答案、题干和选项，避免各模式共同带错参考数据仍自洽 |
| P2 | 当前 verifier 只检查结果文档链接，没有解析或重生成 `docs/06-results.md` 数字，也不核对 `execution.json` 计时分段 | 保留本报告的独立重算检查，或加入对应数字和计时一致性检查，避免把当前脚本通过等同于结果章节全部通过 |

为复核这些缺口，使用标准库 `unittest.mock` 把文件写入、临时目录和被变更的文件读取映射到内存。每次只在内存修改目标 JSON，并重新计算对应 artifact 清单摘要，其余输入保持原样。实际调用 `verify(snapshot)`，报告内容先真实再生成一次，随后在仅改 metadata 的案例复用该结果。没有跳过身份检查。

分别变更训练 manifest 基座、训练 adapter 基座、test 基座身份、test 候选 adapter 身份、validation 数据身份与模式、test 解码参数与 metadata 准确率、evaluate 源码摘要、求解器身份，以及 adapter 的最佳 epoch/NLL。九组案例均没有触发相应校验，且评测 metadata 的 JSON 解析次数为零。首次执行时原始基线和变更案例均在 README 断链处失败。协作者补齐文档后，本次又完整重跑同一套内存检查，原始基线与九组身份冲突案例全部返回 `ok=true`。这直接复现了身份冲突可以通过当前发布验证的问题。

**初审记录的其余发布事项，状态见复核附录**

1. 新仓库当前 `main` 尚无任何提交，`git status --short` 中源码与快照均为未跟踪项。`execution.json` 的 `source_archive` 写有 `versioned repository`，现时缺少对应提交或发布标签。现有训练源码哈希可核对内容，但没有替代缺失的版本历史。
2. 对整个 E 盘原项目未变的绝对表述，证据只覆盖上游 Git 跟踪范围和抽查资产。若保留该绝对表述，需要已有的完整前后清单作为支持。也可以据实限定为本次只读操作和已核验资产。收尾时新生成的 `docs/07-acceptance.md` 已披露没有外层完整前后快照，`docs/06-results.md` 的绝对表述仍需同样限定。

最初发现的发布文档断链已解决。首次执行因缺少 `docs/handbook.html` 失败，检查时缺少的 `docs/07-acceptance.md` 还产生多处引用。两文件随后由协作者生成，完整原始验证基线已在内存重定向文件写入的条件下通过。这项不再列为未解决缺陷。

本次没有重复整套模型测试、GPU 恢复、模型训练或推理，没有把既有 CPU/GPU 测试报告当成本次执行结果。求解器、统计和报告的重算已实际执行。补齐脚本身份校验、文档和版本记录后，可使用同一发布快照做只读复核，无需为这些审阅缺口重新训练模型。

**本次快照指纹**

| 文件 | SHA256 |
| --- | --- |
| `docs/06-results.md` | `6977147637345ed6e4917b8fbabb93b4b8e418a447d1a3c40a43a10086432f5a` |
| `experiments/local-3060-v1/artifact-manifest.json` | `c6327b98b3f9c19d34dd09526f709d3b89219afda7b0491b7b921dda923d78eb` |
| `experiments/local-3060-v1/selection.json` | `96951971778428dbff5c6e7c1bb361ee0c3e505ea90bccfc7d39f7796bdbafb8` |

初审唯一写入路径为 `F:/looking work/minimind-lab/docs/audits/release-review.md`。本轮追加授权与执行情况见下方附录。

**语义核验补丁与回归测试复核附录**

本附录更新前文初审问题的状态。用户授权新增 `tests/test_release_verification.py` 并更新本报告。本审阅者只写入这两个文件，没有改动 verifier、正式核心、数据或已记录哈希文件，没有 GPU 训练、模型推理、端口占用或嵌套委派，也没有操作 Git 暂存区或提交。后续 Git 导出复验、提交及最终状态由主流程确认。

**实际执行结果**

- 本审阅者实际执行 `python -B -m unittest discover -s tests -p test_release_verification.py -v`，最终为 `Ran 12 tests in 34.576s` 和 `OK`，没有 skip 或 expected failure。12 为新增测试方法总数，各项包含独立冲突子场景。
- 基线直接调用最新 `verify(snapshot)`，保留原始 artifact 清单，执行真实报告生成器。53 个发布文件摘要、三个 split、15 个模式共 1,128 行、全部 metadata、训练身份、评分与计时检查通过，三份报告的 JSON、HTML、Markdown、CSV 完整再生成成功。
- 主流程执行了包含新增 12 项的完整测试。已只读核对 `runs/main/final-with-release-tests.log` 与 `experiments/acceptance/unit-tests.txt`，均记录 `Ran 161 tests in 57.903s` 和 `OK`。这是主流程执行的全量结果，本审阅者没有另行运行全量套件。

**12 项回归覆盖**

| 项目 | 具体通过检查 |
| --- | --- |
| 01 完整基线 | 原始清单、数据审计、全部语义检查与真实三份报告再生成成功，共 12 个报告输出仅写内存 |
| 02 训练 manifest 与共同基座 | 单改 manifest 基座被拒绝，同步修改某候选 manifest/adapter 基座也被跨候选一致性检查拒绝 |
| 03 训练 adapter 基座 | 三个候选分别修改 adapter 基座均被拒绝 |
| 04 全部评测基座 | validation/test/challenge 共 10 份模型 metadata 分别修改基座均被拒绝 |
| 05 全部评测 adapter | base 错记非空 adapter、候选错记空 adapter，在 10 份模型 metadata 中分别被拒绝 |
| 06 数据与模式 | 三个 split 的 name、split、dataset_kind 和数据摘要分别错记均被拒绝 |
| 07 解码与 summary | seed、dtype、device、采样、cache、token 预算、summary 准确率、数量与方法集合冲突被拒绝 |
| 08 评测源码 | evaluate/runtime/data/LoRA/metrics/report/模型/tokenizer 共 10 个必需源码摘要分别冲突被拒绝，三个 split 清空评测源码表也被拒绝 |
| 09 求解器 | 数据、实现摘要、模型角色、参考标签使用角色及 summary 冲突分别被拒绝 |
| 10 epoch/NLL 与计时 | adapter/selection epoch、adapter/status NLL、请求轮数、history 顺序、非有限 NLL、错误主候选、NLL 平局错误选择较晚 epoch、负计时及错误调用分段分别被拒绝 |
| 11 逐行与评分 | 主数据和挑战的 family/topic/answer/question/choices 冲突，argmax、选项分数、生成解析、token 数、未知/缺失/重复 ID、未知模式及文件名错配分别被拒绝 |
| 12 必需集合 | 缺少候选、缺失 generation/solver 文件、额外 JSONL，以及清空训练 data_hashes、training_source_hashes、adapter compatibility_hashes 均被拒绝 |

每个冲突用例在内存中独立修改指定记录，再重算 artifact 清单全部文件摘要，并在调用前独立确认摘要匹配。没有绕过身份检查，SHA256 计算、`require`、metadata、逐行、评分与选型函数均保持真实执行。断言要求对应语义错误，摘要不匹配、报告错误或无关断链不能替代预期拒绝。

为提高速度，冲突用例仅缓存报告生成阶段，返回真实预读报告并将生成文本映射至内存。完整基线使用真实报告生成器，未采用缓存。畸形 JSON 和部分非法逐行数值会由现有严格输入校验先行拒绝，测试匹配这些具体错误。基线完成后逐字节确认发布快照未变，内存输出对应的磁盘目录不存在，未创建临时目录或字节码。

**历史发现与修复状态**

原九组身份冲突在初审脚本中均可返回 `ok=true`。本轮在新脚本下全部被拒绝，原 P1 基座及评测身份缺口、P2 解码/summary/源码/solver/epoch/逐行覆盖缺口均已修复，调用分段计时也已加入实际检查。

第一轮补丁仍允许清空 `data_hashes`、`training_source_hashes`、`compatibility_hashes` 后重算 artifact 并通过。此问题已直接反馈，主流程补齐必需键全集后，第 12 项确认三种清空场景全部被拒绝。这些属于已修复历史发现，没有保留失败测试或放宽身份断言。

`docs/06-results.md` 与 `scripts/publish_results.py` 已将原项目表述限定为只读来源和保留既有产物。`docs/07-acceptance.md` 及原源码状态记录明确披露外层目录没有完整前后字节快照。原先要求整个目录逐字节未变的绝对声明缺口已通过限定范围解决，既有证据仍只能支持受 Git 跟踪源码和已抽查资产。最初缺失手册和验收文档导致的断链已解决，完整基线的本地 Markdown 链接检查通过。

**仍保留的边界和收尾**

1. verifier 没有自动逐项解析或重建 `docs/06-results.md` 数字。结果章节的 NLL 选型、正确率、差值区间和局限一致性由本报告前文独立重算与人工复核支持。
2. 源码快照没有携带基座/adapter 二进制。脚本验证保存记录之间的一致性，初审另行核对了本机二进制摘要。未重新计算 GPU NLL，也没有外部可信时间戳证明预注册或真实执行经过。
3. 整个 E 盘外层原项目缺少完整前后字节清单。现有文档已披露此证据范围限制，本次没有发现原文件被改动。
4. Git 尚未提交作为后续本地交付收尾，不再列为此次语义补丁复审的未修复缺陷。主流程正在独立导出复验，最终提交和 Git 状态由主流程确认。本报告不提前宣称提交已完成。
5. 新增代码与数据的对外发布许可仍由所有者决定，现有文档已披露。本次技术验收没有替代授权决定。

本轮未发现所覆盖训练、评测与求解器身份检查仍有已复现的语义放行缺陷。不再新增测试或修改源码。

**本轮复核指纹**

| 文件 | SHA256 |
| --- | --- |
| `scripts/verify_release.py` | `04b589e133227375a78a51e28c010988b5d590e1205ca5b3b9d442472b2aab65` |
| `tests/test_release_verification.py` | `f1d3cbf607eb8800ec6e28eaa6281ac131ce1e96cc9e8ae89fd9d071b20ddf71` |
| `docs/06-results.md` | `f81cf763561d93145fdb32dea19d13377186aff681a408e83d6a1a69206e70de` |
| `scripts/publish_results.py` | `7c7eeb015bee5917a9b4731e4ba34fd9e6cfc105639a288d1a84612c20c80710` |
| `experiments/local-3060-v1/artifact-manifest.json` | `c6327b98b3f9c19d34dd09526f709d3b89219afda7b0491b7b921dda923d78eb` |
| `experiments/local-3060-v1/selection.json` | `96951971778428dbff5c6e7c1bb361ee0c3e505ea90bccfc7d39f7796bdbafb8` |

本轮写入路径为 `F:/looking work/minimind-lab/tests/test_release_verification.py` 与 `F:/looking work/minimind-lab/docs/audits/release-review.md`。
