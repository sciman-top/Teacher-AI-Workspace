# 07 生态复核与技术组件准入清单（V7.0 基线）

核查日期：2026-12-03（口径复核：2026-12-05）。原则：**公开文档核实 ≠ 安装实测 ≠ 生产准入**；不搬运未核实许可的第三方代码；所有外部组件均须记录版本、许可证、传递依赖与 Windows 实测表现。

## 1. V7.0 试行主栈与核心候选

| 组件 / 项目 | 角色与复用方向 | 已核查许可证 | 边界与实测要求 |
|---|---|---|---|
| **Node.js 24 ESM + TypeScript** | 统一内核、CLI 与本地最小 HTTP 服务 | MIT | 路线 A 试行主栈，最大化复用 `classroom-answer-toolkit` 已验证组件；原生 TS type-stripping 不做类型检查且不支持 `enum`/namespace/`tsconfig` `paths` 别名，须在 `M1-00` 启用 `erasableSyntaxOnly` 并配 `tsc --noEmit` 门禁；长任务以原生 `node:worker_threads` + 异步 `child_process.spawn` + `AbortController` 隔离 |
| **`node:sqlite`**（备选 `better-sqlite3`） | 阶段 2 单文件 SQLite 题库与在线备份 | 随 Node（MIT）/ SQLite 公有领域 | Node 24.15+ 为 Stability 1.2 RC，内置异步 `sqlite.backup()` 且 v24.14+ 默认启用 `defensive`；注意 `DatabaseSync` 同步查询避免阻塞 HTTP 主循环（重查询置入 `node:worker_threads`）、`0/1` 布尔语义与安全整数边界 |
| **`KaTeX` + 本机 Office16 `MML2OMML.XSL`（已测首选；`temml` 为候选）** | LaTeX → MathML → Office 原生 `<m:oMath>` 与 PowerPoint `<a14:m>`；`KaTeX`/`temml` 兼作 `M1-12` 离线预览引擎；反向提取可用本机 `OMML2MML.XSL` | `KaTeX`/`temml`: **MIT**；`MML2OMML.XSL`/`OMML2MML.XSL`: 随用户本机 Office 自带，**绝不随包再分发** | `M0-05` 实测 12 年广州中考答案 228/228（100%）覆盖、单位正体与中文下标准确、Word 16.0 识别 `20/20 OMaths`、PowerPoint `<a14:m>` 导出 PDF 零弹窗；经内置 `powershell.exe 5.1` `XslCompiledTransform` 批处理，**零 220 MB Pandoc、零 GPL/LGPL 分发义务、不启 Word COM** |
| **Pandoc 3（降为开发对照/无 Office 兜底）** | 开发期公式对照校验与无 Office 环境备选 | **GPL-2.0-or-later**（已核查 `COPYRIGHT.txt`） | 独立二进制进程调用，约 220 MB；`M0-01` 实测官方 `pandoc.exe 3.8.3` **未代码签名（`NotSigned`）**，启用 `--sandbox -f markdown -t docx` 可正常运行；校内常规运行链不再强制依赖 Pandoc，降低包体与校园网拦截风险（沙箱与签名细则见 `docs/08_SECURITY_DEPLOY.md`） |
| **`temml` + `mathml2omml`（降为次选备选）** | 纯 JS 无 Office 环境备选链 | `temml`: **MIT**；`mathml2omml`: **LGPL-3.0-or-later** | 在目标机均安装 Windows+Office 的前提下优先考虑已实测的 `KaTeX + 本机 MML2OMML.XSL`，以降低随包依赖；LGPL 不等于全面禁止静态打包，具体分发须另核许可合规条件；仅作无 Office 环境的备选保留 |
| **Word 内置公式转换器（未装 MathType 机首选）** | 正文 MathType / 旧公式编辑器 OLE → OfficeMath（OMML）；点击公式对象后 `Convert Equation to Office Math`，可整卷应用 | 随 Office（要求 Office 2019 / M365 `16.0.10730`+，本机实测 `16.0.20625.20142`） | 无 VBA/COM 无头 API，不直接 P/Invoke 未公开 `riched20.dll`；在已装 MathType 7.8 的机器上右键入口常被 MathType 注册表接管，须区分已装/未装 MathType 两类机器；不随包分发任何组件 |
| **MathType 7.8（已装 MathType 本机首选加速）** | 整卷 `Convert Equations` 转出 translator 文本（本机实测含 278 `.tdl`，含 `LaTeX.tdl`/`MathML3`）→ 批量接本机 `MML2OMML.XSL` 回填原生 OMML | 商业许可，不随包再分发 | 官方目标为 OLE 对象与 translator 文本（不含直接输出 OMML）；与本机 `MML2OMML.XSL` 组合仅为已装 MathType 教师机优先实测候选；整卷 OLE 解码、对象映射、回填与渲染尚未闭环，不称最稳 |
| **开源 MTEF / 公式互转对照** | `mtef-go`（Go，MTEF→LaTeX，2020）、`mathtype_to_mathml`（XSLT，2022）、`transpect/mathtype-extension`（MTEF→MathML）；`plurimath`（仅 MathML/OMML/LaTeX 互转，不直接解二进制 MTEF） | Apache-2.0 / MIT / BSD-2-Clause | 仅作无 Word UI 离线解码对照与逐式容错参考；不预设自研 MTEF 解码器 |
| **`fflate` + `.NET DocumentFormat.OpenXml`（薄 CLI 候选）** | `fflate` 负责 ZIP / R01 OOXML 原位剥离与 PPTX 拼装；复杂 R02/R03 跨卷片段搬运与结构校验优先评估 `.NET DocumentFormat.OpenXml`（MIT） | MIT | 放弃 `docx` (npm) 摇摆（经核查官方机制不支持原始 `<m:oMath>` XML 注入且不能无损改旧模板）；`fflate` 配合 ZIP 压缩比/路径穿越/XXE 防护 |
| **Windows 内置 `powershell.exe 5.1`（.NET 4.8 `System.Drawing` / `XslCompiledTransform`）/ 备选 `jimp`** | WMF/EMF → 300 DPI PNG 代理图（按 `MetafileHeader` 物理尺寸重绘防 96 DPI 模糊）、手绘白边裁切缩放、彩图检测与 XSLT 公式批处理 | Windows 10/11 原生内置零安装 / `jimp`: **MIT** | `M0-01` 实测 `powershell.exe 5.1` 原生可用 `System.Drawing` 与 `XslCompiledTransform`；消除校内普通教师办公机未预装 PowerShell 7 (`pwsh`) 及 `.node` 原生插件打包风险 |
| **`pdfjs-dist`** | 文字型 PDF 文本与坐标提取（渲染需另核） | Apache-2.0 | `getTextContent()` 无原生依赖，但 Node 端 `page.render()` 默认依赖原生 `canvas`/`@napi-rs/canvas`（与零 `.node` 分发存在张力）；`M0-06` 须同时验证双栏文本坐标与零原生依赖页面裁图路线，不足时允许浏览器渲染/独立窄工具补位 |
| **`exceljs` + `excelize-wasm` / `XlsxWriter`（`M3-02` 候选）** | `exceljs` 读写成绩与台账数据；原生图表优先评估 `excelize-wasm` 或独立 `XlsxWriter` | `exceljs`: **MIT**；`excelize-wasm`: **BSD-3-Clause**；`XlsxWriter`: **BSD-2-Clause** | `exceljs` **不支持新建原生 Chart 且不可默认往返保留图表**；`excelize-wasm`（Go Excelize 官方 WASM 版）零原生 `.node` 依赖且原生支持柱状/折线图表与公式，纳入 `M3-02` 优先对比，减少对 Excel COM 的依赖 |
| **Windows 内置 `powershell.exe 5.1`（兼容 `pwsh 7`）** | Windows MS Office COM 交互桌面桥接 | Windows 内置 / MIT | 仅限交互桌面会话、单机串行、硬超时、禁用宏、会话所有权防误杀与 `[ref]0` 关闭；`M0-04` 实证本机已装 MathType Add-in 时 Word 隐藏态 `ExportAsFixedFormat` 易挂起，须配合超时降级或 LibreOffice 无头导出 PDF |
| **Open XML SDK / `FormulaOfficeMathValidator`** | PPTX（可扩展 DOCX）OOXML 与公式结构校验 | MIT（SDK）/ 自有仓 | 来自 `physics-ppt-toolkit`，作为开发/回归可选 CLI 门禁，不强迫同事安装包携带 .NET SDK |
| **绿色离线便携包 + 签名 MSIX/MSI（或签名 Inno Setup 6）** | 面向同行的分层分发与安装升级 | MIT / Inno Setup License | 公式主链摆脱 220 MB 未签名 Pandoc 后，校内首选便携包可直接内置具 `OpenJS Foundation` 有效签名的 `node.exe`（`M0-01` 实测 Valid）+ 纯 JS + 离线单页 HTML，实现零首次联网下载、零 PS7/Pandoc 依赖；不保证便携包免 MOTW/SmartScreen 拦截；对外正式安装器须代码签名且 MSIX 须将用户数据写入 `%LOCALAPPDATA%` 或自选目录（见 `docs/08`） |
| **Local STDIO MCP Server（阶段 1 后期可选）** | 同一内核上百行级极薄 MCP 适配层（仅 3–4 粗粒度工具） | MIT | 紧随 `M1-12` 按需评估，向支持 MCP 的宿主原生返回题图 PNG `ImageContent` 块与原子回写校验，解决物理读图题低摩擦看图，零付费 API |
| **SQLite FTS5**（仅条件评估） | 大规模题库文本召回备选 | 公有领域 | SQLite 官方 `trigram` 分词器对 `<3` 个 Unicode 字符（即所有 1–2 字中文物理高频词）`MATCH` 返回 0 行；个人题库（$10^3\text{–}10^4$ 题）优先“结构化索引筛选 + 规范化原文 `INSTR`/连续匹配（或轻量 2-gram 索引）”，仅实测延迟超阈值再评估 FTS5 |
| **OR-Tools CP-SAT**（条件备选） | 仅当真实组卷出现复杂多重硬约束冲突时引入 | Apache-2.0 | 首期不提前集成；AI 与教师仍决定教学价值 |

## 2. 已归档 / 降为参考的早期 V6.0 候选（不再作为首期必测矩阵）
- **切题与题库软件（`TeacherDB`、`ZhiTi`、`ExamSplit AI`、`AI Math Question Bank`）**：已不作为首期强制竞测任务；其中 `ExamSplit` / `PyMuPDF` 含 AGPL 许可风险，严禁引入。
- **Python Office 栈（`python-docx`、`python-pptx`、`docxtpl`）**：因主栈暂试行 Node 24 以复用 `classroom-answer-toolkit`，退为复核点备选（仅在 PDF 提取、OLE MTEF 解码或 Excel 原生图表等独立窄边界实测确有优势时按独立薄工具评估）。
- **重型 OCR 与视觉平台（`PaddleOCR`、`MinerU`、`Docling`、`archibate visual-qa`、`PPT Master`）**：首期不主攻扫描拍照卷、不建通用视觉 QA 平台；`Anthropic Skills` 严禁复制其专有代码，仅可作开放格式参考。
- **音视频与通用桌面工具（`FFmpeg`、`LosslessCut`、`Playwright`、`ShareX`）**：超出首期组卷/答案/成绩核心闭环，按需由教师自行使用，不纳入核心依赖。
- **LibreOffice（受限转换对照与可选无头 PDF 备选）**：`M0-03` 已在广州中考双版真卷实测确认其 MathType OLE 转 OMML 为 **0/20 与 0/97（0%）**（bug 33590 复现），彻底排除在 OLE 转换路线之外；仅在用户机已安装时可作为本机 Word 隐藏态导 PDF 遇 MathType Add-in 阻塞时的可选无头 PDF 兜底（不随包分发）。

> 2026-12-08 证据限定：M0-05 实测引擎为 KaTeX，temml 仍为候选；228/228 是该样本转换覆盖，Word 识别覆盖 20 条，PPT 为已记录封装/导 PDF 探针，不表示 228 条均经双端逐式语义与视觉验收。Node 实验版本 24.12.0 与生态表引用的 24.14/24.15 行为须分别对待。

## 3. 设计决策与未来验证边界
| 决策状态 | 当前取舍 | 改变条件 / 所属任务 |
|---|---|---|
| 设计确定 | 单内核、文件快照、稳定题 ID、三层覆盖、版本化发布、私密模块独立 | 只因明确需求或实证失败调整，不因新工具热门更换 |
| 主线试行 | TS/Node 24、编译 JS、本地 HTTP、窄 PowerShell 桥 | M1-00 固定支持版本与依赖锁，M1-12 验证响应和取消 |
| 有限实验支持 | KaTeX + 本机 Office XSL | M1-06b/08/09 验证目标输入/输出覆盖；不等于 OLE 转换或 temml 通过 |
| 候选未冻结 | Word/MathType OLE、复杂跨卷合并 | M0-03/07 与 M1-06b/08 按整链证据选；失败限制输入或保留 R01 |
| 延后条件选型 | 文字 PDF、M2 SQLite 驱动、M3 原生图表、正式签名安装器 | 分别由 M0-06/M1-06c、M2-01、M3-02、M4 裁决；当前不安装与竞测 |

组件进入实现时才核对固定版本、维护状态、许可、锁文件和 Windows 适用性。分发同时核对字体、离线公式资源及第三方 notices；Node 签名不能替代应用与其余资产的来源核验。不为凑齐候选提前引入多语言运行时。
