# JL Insurance Cross-Audit Harness

**版本：V2.4｜ISOM6200C 小组作业｜Windows Portable**

## 0. 版本说明

从 V2.4 起，整个项目只用一个版本号。所有带版本号的文件都写 V2.4：`AGENTS.md`、`constraints/AI_AUDIT_PROMPT.md`、`constraints/CROSS_AUDIT_WORKFLOW.md`、`tools/consult_models.py`、`tools/check_report_format.py`。报告里记录的提示词版本也是 V2.4。修改任何文件都要升级项目版本，并在下表登记。

| 项目版本 | 日期 | 主要变化 | 当时的旧版本号 |
|---|---|---|---|
| V2.0 | 2026-11-29 | 规则文件移入 `constraints/`，用 `AUDIT_RUN.txt` 启动 | 提示词 1.2.1 |
| V2.1 | 2026-11-30 | 文件整理，详见 GitHub release | 提示词 1.2.1 |
| V2.2 | 2026-12-03 | 固定报告标题和表格列；改进 Qwen、DeepSeek 的复核指令 | 提示词 1.2.1 |
| V2.2.1 | 2026-12-03 | 加入 10 个课程审计概念 C1–C10 | 提示词 1.3.0 |
| V2.3 | 2026-12-06 | 证据质量、控制识别、跟进与关闭、人工复核要求 | 提示词 1.3.1，流程 1.2.0，桥接 1.2.1 |
| V2.4 | 2026-12-09 | 报告拆成审计报告和交叉审计复核记录两份；统一版本号；桥接增加取值校验和一次重试；API key 路径可用环境变量设置；新增报告格式检查脚本 | — |

### V2.4 修改说明（相对 V2.3）

**报告拆分（凯珩）：** 一份报告拆成《审计报告》和《交叉审计复核记录》，各自导出 PDF，文件名共用同一个时间戳。改动了 `AUDIT_RUN.txt`、`AGENTS.md`、`SKILL.md`、`CROSS_AUDIT_WORKFLOW.md`、`AUDIT_REPORT_TEMPLATE.md`、`README.md`，新增 `CROSS_AUDIT_REVIEW_RECORD_TEMPLATE.md`。

**版本统一与优化：**

| 文件 | 改了什么 |
|---|---|
| `AGENTS.md` | 加版本号 V2.4；附上 `AUDIT_RUN.txt` 时可加一句启动指令；临时文件一律放系统临时文件夹 |
| `README.md` | 版本号 V2.4；本节版本说明；启动消息可以留空，Codex 不启动时再补一句话；附可直接粘贴的授权；没有 D 盘时如何设置 key；故障处理新增两项 |
| `constraints/AI_AUDIT_PROMPT.md` | 版本号 1.3.1 → V2.4；修正最后一处小写模板文件名，并列出两个模板 |
| `constraints/CROSS_AUDIT_WORKFLOW.md` | 版本号 1.2.0 → V2.4；说明桥接重试要在复核记录中写明；出 PDF 前运行格式检查 |
| `tools/consult_models.py` | 版本号 V2.4；分类、评级取值不对或发现没附证据时报警告；429、5xx、断线时 5 秒后重试一次，超时不重试；key 路径可用环境变量 `JL_QWEN_API_KEY_FILE`、`JL_DEEPSEEK_API_KEY_FILE` 设置 |
| `tools/check_report_format.py`（新增） | 对照模板检查报告的章节标题和表格列 |
| `.gitignore`（新增，在仓库根目录） | 防止 `audit_logs/`、`reports/`、临时文件和 key 文件被提交 |

没有改动：两个报告模板（凯珩版本）、`SKILL.md`、`AUDIT_RUN.txt`、`run_bridge.cmd`、背景 PDF、`runtime/`。

**测试：** 离线测试 19 项全部通过（重试、取值校验、key 路径、格式检查）。2026-12-09 用 Codex（gpt-6-luna，推理强度 high，未开加速）跑样例案例一次：结论正确，两份报告编号一致，格式检查通过；日志核对确认两个外部模型收到同一份原文，且没有夹带初审意见或 API key。用时约 36 分钟，因模型设置与组内不同，不代表现场用时。

## 1. 项目用途

面向虚构保险公司 JL Insurance Limited 的 AI 系统变更审计。Codex 自主识别未知数量、格式和用途的当前案例文件，选择适当的分析工具，完成独立初审；Qwen 与 DeepSeek 对相同的获准原始证据进行独立盲审；Codex 再进行强制三模型交叉比对、证据裁定及报告交付。

多模型审计不是可选工具。外部意见仅供分析，不是原始证据；最终结论由证据支持，而非模型投票决定。报告是内部审计决策支持，不是合规认证或管理层批准。

## 2. 项目结构与职责

```text
JL-Codex-CrossAudit-Portable/
├── .agents/skills/jl-cross-audit/SKILL.md
├── runtime/
├── tools/consult_models.py
├── tools/check_report_format.py
├── constraints/
│   ├── AI_AUDIT_PROMPT.md
│   ├── CROSS_AUDIT_WORKFLOW.md
│   ├── AUDIT_REPORT_TEMPLATE.md
│   └── CROSS_AUDIT_REVIEW_RECORD_TEMPLATE.md
├── background/
│   └── 00 JL Insurance - Company Background.pdf
├── AGENTS.md
├── run_bridge.cmd
├── README.md
├── audit_logs/             # 仅最近一次调试记录（默认启用）
└── reports/                # PDF 导出时生成
```

Keep the supplied `AUDIT_RUN.txt` where you can attach it in Codex. It may be stored outside the project folder. Keep the hidden `.agents/` directory and the full `runtime/` directory in the project.

| 文件或目录 | 职责 |
|---|---|
| `AGENTS.md` | 全局运行契约、安全与授权边界、强制多模型机制 |
| `.agents/skills/jl-cross-audit/SKILL.md` | 技能触发、加载与执行编排 |
| `constraints/AI_AUDIT_PROMPT.md` | 专业审计判断、自主规划、工具选择；Evaluation 组维护 |
| `constraints/CROSS_AUDIT_WORKFLOW.md` | 执行顺序、数据包协议、质量门槛及失败处理 |
| `constraints/AUDIT_REPORT_TEMPLATE.md` | 审计结论、原始证据、验证结果及人工跟进事项 |
| `constraints/CROSS_AUDIT_REVIEW_RECORD_TEMPLATE.md` | 独立复核、材料覆盖、证据裁定及执行验证 |
| `background/` | 老师提供的固定背景 PDF；不存放练习案例 |
| `tools/consult_models.py` | 双模型并行通信、容量控制、引用与取值校验、一次重试、本地调试日志 |
| `tools/check_report_format.py` | 对照模板检查报告的章节标题和表格列 |
| `run_bridge.cmd`、`runtime/` | 便携式 Windows Python 启动入口及运行环境 |
| `AUDIT_RUN.txt` | Uploadable audit launcher and run profile |
| `audit_logs/`、`reports/` | 本地调试与报告产物；不是案例知识库 |

## 3. Start an audit

1. Extract the complete project to a writable folder on Windows x64. Use the bundled Python runtime. Put each API key, on one line, in `D:\API\Qwen_api.txt` and `D:\API\deepseek_api.txt`. On a computer without a D: drive, save the key files elsewhere and set the environment variables `JL_QWEN_API_KEY_FILE` and `JL_DEEPSEEK_API_KEY_FILE` to their full paths. Run `.\run_bridge.cmd --check-config` to confirm both keys are found.
2. In the Codex app, select Local mode and open the folder that directly contains `AGENTS.md` and `run_bridge.cmd`. Use Ask for approval for any actions that require sandbox approval.
3. In a new chat, attach `AUDIT_RUN.txt` and send. The message may be left empty. If Codex replies that there is no request (this happened once on 9 Dec with gpt-6-luna; an empty message worked with GPT 6.2), send: `Please start the JL cross-audit using the attached AUDIT_RUN.txt.` Typing this line from the start works with either model. If you share the case evidence or a ZIP of the case evidence in the same message, Codex starts the audit once it loads the launcher. Otherwise, Codex confirms it loaded the launcher and waits for the case files in the same chat. If Codex cannot read the launcher, attach a readable copy.
4. The audit defaults to practice. For an official live assessment, first send the launcher by itself, then identify the run as an official live assessment when you provide the case evidence.
5. Provide any outstanding authorization for external disclosure and replacement of previous generated logs before the bridge runs. Enable trace only if local retention is authorized. To avoid a pause, send this with the case files (edit it for a live assessment): `This is a practice audit of fictional course material. You may send the official background and these case files to both configured reviewers through run_bridge.cmd. You may replace previous logs under audit_logs/latest/. Enable trace; local retention is authorized. You may save both PDFs under reports/.`
6. Review the Audit Report and Cross-Audit Review Record in the chat and their PDFs under `reports/`. The matching files share an export timestamp, for example `AI-AUDIT-REPORT_2026-11-30_14-30-05.pdf` and `AI-CROSS-AUDIT-REVIEW-RECORD_2026-11-30_14-30-05.pdf`. Check the Cross-Audit Review Record for each reviewer's execution status and the rulings on material findings.

## 4. 审计执行机制

```text
官方背景 PDF + 当前动态案例文件
    ↓
证据发现、读取及 Source Manifest
    ↓
Codex 自主规划、按需工具验证、独立初审
    ↓
同一获准原始证据包 → Qwen + DeepSeek（并行独立盲审）
    ↓
三模型强制交叉比对、原文核验、必要的进一步客观验证
    ↓
单轮批判性复核 → 审计报告与交叉审计复核记录 → 两份本地 PDF
```

Agent 自主决定文件用途、审计重点及具体分析方法。对可客观验证的重要数值或逻辑声明，优先使用可复现的计算或比对；不针对示例案例硬编码答案。正常运行仍为两次外部调用；任一审查员缺失或结果不可用时，标记 `INCOMPLETE CROSS-AUDIT`，不得冒充完整交叉审计。材料、权限或工具受限时如实披露。

## 5. 通信日志（默认启用）

日志默认启用，仅供人工调试，不建立持久化历史日志库。固定使用 `audit_logs/latest/`，每次 Bridge 正式审计命令在读取或解析输入之前先清除上次已知日志文件，再写入本次记录；失败也不会混入上次成功响应。关闭日志时清除该目录中的上次记录，不生成新日志。仅支持顺序测试，不要同时启动多个 Bridge 实例。旧版本时间戳目录不会被自动删除，升级时请人工清理（如存在）。

```text
audit_logs/latest/
├── source_packet.json
├── source_packet_metadata.json
├── qwen_request.json
├── qwen_request_metadata.json
├── qwen_response.json
├── qwen_response_metadata.json
├── qwen_result.json
├── deepseek_request.json
├── deepseek_request_metadata.json
├── deepseek_response.json
├── deepseek_response_metadata.json
├── deepseek_result.json
└── execution_summary.json
```

以上为正常完成的结构。失败时文件可能缺失，HTTP 错误响应另存为 `*_response_error.json`；超过读取上限的响应以 `*_partial.bin` 标识，不作为完整结果。摘要记录实际状态、发现数量、校验警告、耗时及服务端返回的 Token 用量（如有）。

| 调试任务 | 查看文件 |
|---|---|
| 验证输入完整性 | `source_packet.json`、Source Manifest |
| 检查独立盲审及双方输入一致性 | 两份 `*_request.json` 的 user message |
| 检查原始模型输出与最终裁定 | `*_response.json`、`*_result.json`、交叉审计复核记录 |
| 分析耗时、失败和资源使用 | `execution_summary.json` |

日志只保存消息体和必要元数据，不采集 HTTP Authorization Header；意外回显的当前服务凭据会尝试进行字面脱敏。脱敏不是完整的数据防泄漏机制，日志包含完整案例文本和模型输出，应限制本地访问，禁止上传 GitHub 或共享 ZIP。摘要与哈希用于调试，不是独立防篡改证明。Windows 文件权限依赖本机配置。

**日志只写规则：** 对整个 Harness（包括 Codex、Skill、分析脚本及通信桥），日志是只写调试产物，不允许读取、检索、解析、上传或作为任何审计输入；只有人工 Evaluation 成员可以查看。Codex 必须通过本次 Bridge 的 stdout 或临时传输文件取得模型结果，而不是读取日志。此为行为约束，并非 Windows 文件系统访问控制。日志仍会在磁盘保留到下次运行或人工删除，不是内存日志；不需要保留时请人工删除。

**开启/关闭位置：** 打开 `tools/consult_models.py` 顶部 `DEBUG LOG SWITCH / 调试日志开关` 注释区：

```python
TRACE_ENABLED = True   # 默认开启，仅保留最近一次
# TRACE_ENABLED = False  # 关闭日志（修改上一行为 False）
```

单次关闭可在原有 Bridge 调用后附加 `--no-trace`。关闭不影响双模型并行审查。`--check-config` 和 `--help` 不属于审计运行，不清理日志；正式审计命令即使输入文件不存在、JSON 无法解析或数据包不合规，也会先清除旧日志。若目录权限或安全检查阻止清理，则停止运行并报告错误。临时提取及传输文件仍须按 Workflow 清理。

Authorize replacement of the previous generated logs before the bridge runs, including runs with trace disabled. Enable trace only when the user has authorized local retention of the case material. Sandbox approvals still apply.

## 6. Evaluation 组维护

风险严重度与上线决策分开评价：低或中风险缺陷也可能阻止上线；不应仅因暂缓上线或证据不足而评为高或极高风险。引用校验排除空白、大小写和直弯引号差异，保留来源错误及无法匹配的引用警告；匹配不代表语义支持。Bridge 的 `status=ok` 仅表示双方返回可供裁定的结果，不代表所有发现正确。

日常专业提示词优化集中在 `constraints/AI_AUDIT_PROMPT.md`，保持既有报告接口；修改后按第 0 节升级项目版本并登记。

检查报告格式：把对话里的报告存成 UTF-8 Markdown 文件，在项目根目录运行 `.\runtime\python.exe tools\check_report_format.py constraints\AUDIT_REPORT_TEMPLATE.md <报告文件>`；复核记录则换成 `constraints\CROSS_AUDIT_REVIEW_RECORD_TEMPLATE.md`。只检查章节标题和表格列，不检查内容对错。外部审查员使用 Bridge 内各自独立指令，不接收 Codex 专业提示词或初审结论。

保存基线版本、相同测试输入及获准的审计报告与交叉审计复核记录，在新对话中复测并进行回归检查；人工评价风险遗漏、误报、引用准确性、风险评级、跨文档验证及整改建议。人工在下一次运行覆盖前检查当前日志中的证据传输和外部模型实际贡献，不把模型共识视为真值。避免针对老师的某个样本过度优化。通过 GitHub Commit History 记录版本，不需要额外管理平台。

## 7. 故障处理

| 现象 | 处理 |
|---|---|
| 找不到 Skill 或约束文件 | 检查项目根目录、隐藏 `.agents/` 和 `constraints/` 路径 |
| 无法启动 Python | 检查 `runtime/python.exe` 及完整运行时目录 |
| 附件无法读取 | 提供可读文件；报告明确未读取范围 |
| 找不到 API key | 运行 `.\run_bridge.cmd --check-config`；确认 `D:\API\` 下的文件，或设置 `JL_QWEN_API_KEY_FILE`、`JL_DEEPSEEK_API_KEY_FILE` |
| 外部调用临时失败（429、5xx、连接中断） | Bridge 会在 5 秒后自动重试一次，并在结果的 `attempts` 里记录；超时不重试 |
| 外部审查未完成 | 检查实际状态；人工可检查获授权的当前日志，保留有限范围报告，不伪造结果 |
| 输出过长或终端截断 | 按 Workflow 使用临时 UTF-8 JSON 文件并分段读取完整结果 |
| 日志未生成或写入失败 | 检查授权、目录写权限、实际 trace 状态；不得声称日志已保存 |
| PDF 导出失败 | 保留对话中的两份定稿及已验证的 PDF。使用原定稿重试失败的导出 |

## 8. 分享与正式评估

共享项目时保留运行时、Skill、约束及官方背景，排除 `audit_logs/`、`reports/`、凭据、临时文件及练习案例。仅在课程和资料授权允许的范围内共享老师的 PDF。正式评估保留首次完成的两份文档，后续修订另行标记和保存。

本版保留双模型并行机制，双方网络超时参数均为 300 秒（不是整个审计的严格总时限）；扩大输入输出容量不代表服务端一定接受所有规模的输入。实际运行能力取决于 Codex 工具、权限与服务状态。
