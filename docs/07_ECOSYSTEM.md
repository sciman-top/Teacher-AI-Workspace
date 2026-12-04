# 07 生态复核与技术组件准入清单（V7.0 基线）

核查日期：2026-12-03（口径复核：2026-12-05）。原则：**公开文档核实 ≠ 安装实测 ≠ 生产准入**；不搬运未核实许可的第三方代码；所有外部组件均须记录版本、许可证、传递依赖与 Windows 实测表现。

## 1. V7.0 试行主栈与核心候选

| 组件 / 项目 | 角色与复用方向 | 已核查许可证 | 边界与实测要求 |
|---|---|---|---|
| **Node.js 24 ESM + TypeScript** | 统一内核、CLI 与本地最小 HTTP 服务 | MIT | 路线 A 试行主栈，最大化复用 `classroom-answer-toolkit` 已验证组件；原生 TS type-stripping 不做类型检查且不支持 `enum`/namespace/`tsconfig` `paths` 别名，须在 `M1-00` 启用 `erasableSyntaxOnly` 并配 `tsc --noEmit` 门禁；长任务以原生 `node:worker_threads` + 异步 `child_process.spawn` + `AbortController` 隔离 |
| **`node:sqlite`**（备选 `better-sqlite3`） | 阶段 2 单文件 SQLite 题库与在线备份 | 随 Node（MIT）/ SQLite 公有领域 | Node 24.15+ 为 Stability 1.2 RC，内置异步 `sqlite.backup()` 且 v24.14+ 默认启用 `defensive`；注意 `DatabaseSync` 同步查询避免阻塞 HTTP 主循环（重查询置入 `node:worker_threads`）、`0/1` 布尔语义与安全整数边界 |
| **Pandoc 3** | 现行 LaTeX → Word/PPT 原生 OMML 转换主链 | **GPL-2.0-or-later**（已核查 `COPYRIGHT.txt`） | 独立二进制进程调用，约 220 MB；调用外部输入默认启用 `--sandbox` 与超时；沙箱启用条件（`embed_data_files` 编译 + 全部输入显式传参）与安全调用细则以 `docs/08_SECURITY_DEPLOY.md` §2 为唯一规范源；校内便携包优先引导首次运行下载/复用官方发行版并校验 SHA-256 与 Authenticode 签名以缩小包体并免除重分发 GPL 源码负担（Pandoc 官方安装页未说明是否代码签名且仅经 GitHub Releases 等分发，签名状态与校园网可达性待 `M1-15` 实测登记）；官方说明不保证复杂 DOCX 往返无损 |
| **`temml` + `mathml2omml`**（条件候选） | 轻量 JS LaTeX → MathML → OMML 备选链；**`temml`/KaTeX 兼作 `M1-12` 离线前端公式渲染** | `temml`/`KaTeX`: **MIT**；`mathml2omml`: **LGPL-3.0-or-later**（导出函数名 `mml2omml`） | **不可宣称为纯 MIT 公式转换方案**；`mathml2omml` 仅作 `M0-05` 条件竞测，须同时验证 Word 与 PowerPoint `mc:AlternateContent` + `<a14:m><m:oMath>` 及 LGPL 分发义务（分发须保持独立未混淆外部模块满足 LGPL-3.0 §4(d) 重链接义务，禁静态打入单文件 bundle/SEA，并附 LGPL-3.0 与 GPL-3.0 全文）；纯前端离线渲染可独立引入 MIT 的 `temml` 或 `KaTeX` |
| **Word 内置公式转换器（`M0-03` 首选候选）** | 正文 MathType / 旧公式编辑器 OLE → OfficeMath（OMML）；点击公式对象后 `Convert Equation to Office Math`，可整卷应用；`riched20.dll` 另导出 `ConvertEquationFromStorage/OleStream/StdVector`（`bVersion=5` 对应 MathType） | 随 Office（转换器要求 Office 2019 / Microsoft 365 内部版本 16.0.10730 及以上） | 依据：微软官方支持文档（描述针对已移除的公式编辑器对象）与 2018 年官方博文（称可转换 most MathType/MEE OLE 对象，已归档）；现行 Word 在已装 MathType 本机的入口、整卷批量成功率、不可转清单与程序化触发方式须 `M0-03` 实测；不随包分发任何组件 |
| **MathType 7.8（本机已装，商业软件）Convert Equations + translator** | 人工前置加速备选：整卷转出 translator 文本（本机 `Translators/` 含 `LaTeX.tdl`、`MathML3 (m namespace).tdl` 等）→ 本机 `MML2OMML.XSL`/Pandoc → OMML | 商业许可，不随包再分发 | 官方文档列出的转换目标仅 “MathType 7 equations (OLE objects)” 与 “Text using MathType 7 translator”，OMML 仅作来源类型；**未见直接转出 OMML 的官方依据**，以本机对话框实测为准 |
| **开源 MTEF 解码器（仅对照）** | `mtef-go`（Go，MTEF → LaTeX）、`mathtype_to_mathml`（XSLT，MTEF → MathML），输出可接本机 `MML2OMML.XSL`/Pandoc | Apache-2.0 / MIT（GitHub 仓库元数据核查于 2026-12-03） | 分别自 2020-02、2022-07 后无提交，仅作对照与逐公式错误隔离参考；不预设自研解码器，若采纳则作为独立薄外置工具由主内核经子进程调用 |
| **`fflate` + `docx`（可选候选）** | `fflate` 负责 ZIP / OOXML 原位剥离、片段搬运与 PPTX 拼装；`docx` 供复杂重组 Word 试卷评估 | MIT | `fflate` 随 `classroom-answer-toolkit` 复用（配合 ZIP 压缩比/路径穿越/XML 实体防护）；需从语义 IR 生成复杂实验表格/双栏 Word 试卷时，评估 `docx`（MIT，原生支持 `Math` OMML/Table/Columns）避免手拼 XML 维护黑洞 |
| **Windows 内置 `.NET System.Drawing`（GDI+）/ 备选 `jimp`** | WMF/EMF → 300 DPI PNG 代理图、手绘白边裁切缩放与彩图饱和度检测 | Windows 内置零第三方依赖 / `jimp`: **MIT** | 彻底解决浏览器/多模态 AI/纯 JS 库无法渲染 WMF/EMF 的断层，同时避免 `sharp`/`@napi-rs/canvas` 原生 `.node` 与 VC++ 运行库打包风险 |
| **`pdfjs-dist`** | 文字型 PDF 文本与坐标提取（渲染需另核） | Apache-2.0 | `getTextContent()` 无原生依赖，但 Node 端 `page.render()` 默认依赖原生 `canvas`/`@napi-rs/canvas`（与零 `.node` 分发存在张力）；`M0-06` 须同时验证双栏文本坐标与零原生依赖页面裁图路线，不足时允许浏览器渲染/独立窄工具补位 |
| **`exceljs` + `excelize-wasm` / `XlsxWriter`（`M3-02` 候选）** | `exceljs` 读写成绩与台账数据；原生图表优先评估 `excelize-wasm` 或独立 `XlsxWriter` | `exceljs`: **MIT**；`excelize-wasm`: **BSD-3-Clause**；`XlsxWriter`: **BSD-2-Clause** | `exceljs` **不支持新建原生 Chart 且不可默认往返保留图表**；`excelize-wasm`（Go Excelize 官方 WASM 版）零原生 `.node` 依赖且原生支持柱状/折线图表与公式，纳入 `M3-02` 优先对比，减少对 Excel COM 的依赖 |
| **PowerShell 7 (`pwsh`)** | Windows MS Office COM 交互桌面桥接 | MIT | 仅限交互桌面会话、单机串行、禁用宏、会话所有权防误杀；Word/PPT/Excel 分别实测 |
| **Open XML SDK / `FormulaOfficeMathValidator`** | PPTX（可扩展 DOCX）OOXML 与公式结构校验 | MIT（SDK）/ 自有仓 | 来自 `physics-ppt-toolkit`，作为开发/回归可选 CLI 门禁，不强迫同事安装包携带 .NET SDK |
| **轻量核心便携包 + 签名 MSIX/MSI（或签名 Inno Setup 6）** | 面向同行的分层分发与安装升级 | MIT / Inno Setup License | 校内首选核心便携包 + 引导获取外置 Node/Pandoc 并校验签名与 SHA-256（`node.exe` 官方签名为 OpenJS Foundation，已本机核验；Pandoc 签名状态与校园网可达性待 `M1-15` 实测登记，见 `docs/08`），评估实际 SmartScreen/脚本策略表现与包体；不保证便携包免拦截；对外正式安装器须规划代码签名（SignPath.io / Azure Artifact Signing 方案评估见 `docs/08`） |
| **Local STDIO MCP Server（Phase 2+ 可选）** | 同一内核上极薄 MCP 适配层（仅 3–5 粗粒度工具） | MIT | 仅在 Phase 2+ 按需评估，用于向支持 MCP 的宿主原生返回题图 `ImageContent` 块与原子回写校验，零付费 API，遵守渐进披露 |
| **SQLite FTS5**（仅条件评估） | 大规模题库文本召回备选 | 公有领域 | SQLite 官方 `trigram` 分词器对 `<3` 个 Unicode 字符（即所有 1–2 字中文物理高频词）`MATCH` 返回 0 行；个人题库（$10^3\text{–}10^4$ 题）优先“结构化索引筛选 + 规范化原文 `INSTR`/连续匹配（或轻量 2-gram 索引）”，仅实测延迟超阈值再评估 FTS5 |
| **OR-Tools CP-SAT**（条件备选） | 仅当真实组卷出现复杂多重硬约束冲突时引入 | Apache-2.0 | 首期不提前集成；AI 与教师仍决定教学价值 |

## 2. 已归档 / 降为参考的早期 V6.0 候选（不再作为首期必测矩阵）
- **切题与题库软件（`TeacherDB`、`ZhiTi`、`ExamSplit AI`、`AI Math Question Bank`）**：已不作为首期强制竞测任务；其中 `ExamSplit` / `PyMuPDF` 含 AGPL 许可风险，严禁引入。
- **Python Office 栈（`python-docx`、`python-pptx`、`docxtpl`）**：因主栈暂试行 Node 24 以复用 `classroom-answer-toolkit`，退为复核点备选（仅在 PDF 提取、OLE MTEF 解码或 Excel 原生图表等独立窄边界实测确有优势时按独立薄工具评估）。
- **重型 OCR 与视觉平台（`PaddleOCR`、`MinerU`、`Docling`、`archibate visual-qa`、`PPT Master`）**：首期不主攻扫描拍照卷、不建通用视觉 QA 平台；`Anthropic Skills` 严禁复制其专有代码，仅可作开放格式参考。
- **音视频与通用桌面工具（`FFmpeg`、`LosslessCut`、`Playwright`、`ShareX`）**：超出首期组卷/答案/成绩核心闭环，按需由教师自行使用，不纳入核心依赖。
- **LibreOffice（受限转换对照）**：受旧 MathType 3.1 规范限制（官方 bug 33590 仍开放），仅作 OLE 转换结果对照，不引入；对照前须另行核查其许可与版本登记。
