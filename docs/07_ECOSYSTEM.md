# 07 生态复核与技术组件准入清单（V7.0 基线）

核查日期：2026-12-02。原则：**公开文档核实 ≠ 安装实测 ≠ 生产准入**；不搬运未核实许可的第三方代码；所有外部组件均须记录版本、许可证、传递依赖与 Windows 实测表现。

## 1. V7.0 试行主栈与核心候选

| 组件 / 项目 | 角色与复用方向 | 已核查许可证 | 边界与实测要求 |
|---|---|---|---|
| **Node.js 24 ESM + TypeScript** | 统一内核、CLI 与本地最小 HTTP 服务 | MIT | 路线 A 试行主栈，最大化复用 `classroom-answer-toolkit` 已验证组件 |
| **`node:sqlite`**（备选 `better-sqlite3`） | 阶段 2 单文件 SQLite 题库与在线备份 | 随 Node（MIT）/ SQLite 公有领域 | Node 24.15+ 进入 RC；优先零原生编译链的 `node:sqlite`，并验证中文单字/两字词连续匹配与在线备份恢复 |
| **Pandoc 3** | 现行 LaTeX → Word/PPT 原生 OMML 转换主链 | **GPL-2.0-or-later**（已核查 `COPYRIGHT.txt`） | 独立二进制进程调用，约 220 MB；随包分发须附完整许可与源码获取声明；官方说明不保证复杂 DOCX 往返无损 |
| **`temml` + `mathml2omml`**（条件候选） | 轻量 JS LaTeX → MathML → OMML 备选链 | `temml`: **MIT**；`mathml2omml`: **LGPL-3.0-or-later**（导出函数名 `mml2omml`） | **不可宣称为纯 MIT 方案**；仅作 `M0-05` 条件竞测，须同时验证 Word 与 PowerPoint `<a14:m><m:oMath>` 及 LGPL 分发义务；与 OLE 提取试验独立 |
| **`fflate`** | 轻量 ZIP / OOXML 读写与拼装 | MIT | 随 `classroom-answer-toolkit` 导出器复用；配合 ZIP 压缩比/路径穿越/XML 实体防护 |
| **`pdfjs-dist`** | 文字型 PDF 渲染、文本与坐标提取 | Apache-2.0 | `M0-06` 实测双栏物理卷边界；不足时允许独立窄 Python 工具补位 |
| **`exceljs`** | `.xlsx` 成绩表与题库台账数据读写 | MIT | 建模图片 `drawing`（`oneCellAnchor`/`twoCellAnchor`），**不支持新建原生 Chart 且不可默认读写模板保留原生图表**；原生图表在 `M3-02` 单独实证 |
| **PowerShell 7 (`pwsh`)** | Windows MS Office COM 交互桌面桥接 | MIT | 仅限交互桌面会话、单机串行、禁用宏、会话所有权防误杀；Word/PPT/Excel 分别实测 |
| **Open XML SDK / `FormulaOfficeMathValidator`** | PPTX（可扩展 DOCX）OOXML 与公式结构校验 | MIT（SDK）/ 自有仓 | 来自 `physics-ppt-toolkit`，作为开发/回归可选 CLI 门禁，不强迫同事安装包携带 .NET SDK |
| **Inno Setup 6** | 免管理员用户态 Windows 安装器（`%LOCALAPPDATA%`） | Inno Setup License | 复用 `classroom-answer-toolkit` 脚本骨架，程序与用户数据彻底分离 |
| **图片轻处理（`M1-10` 选型）** | 手绘答案仅裁白边与等比缩放 | 待定（优先 MIT/Apache-2.0） | 优先评估纯 JS/WASM 方案，避免为简单裁边引入 `sharp`/`@napi-rs/canvas` 原生 `.node` 与 VC++ 运行库分发风险 |
| **SQLite FTS5** | 题库文本召回辅助 | 公有领域 | 结构化过滤为主；二字切片须防跨位假阳性且补齐单字词（如“力”）降级校验 |
| **OR-Tools CP-SAT**（条件备选） | 仅当真实组卷出现复杂多重硬约束冲突时引入 | Apache-2.0 | 首期不提前集成；AI 与教师仍决定教学价值 |

## 2. 已归档 / 降为参考的早期 V6.0 候选（不再作为首期必测矩阵）
- **切题与题库软件（`TeacherDB`、`ZhiTi`、`ExamSplit AI`、`AI Math Question Bank`）**：已不作为首期强制竞测任务；其中 `ExamSplit` / `PyMuPDF` 含 AGPL 许可风险，严禁引入。
- **Python Office 栈（`python-docx`、`python-pptx`、`docxtpl`）**：因主栈暂试行 Node 24 以复用 `classroom-answer-toolkit`，退为复核点备选（仅在 PDF 提取或 Excel 原生图表等独立窄边界实测确有优势时按独立工具评估）。
- **重型 OCR 与视觉平台（`PaddleOCR`、`MinerU`、`Docling`、`archibate visual-qa`、`PPT Master`）**：首期不主攻扫描拍照卷、不建通用视觉 QA 平台；`Anthropic Skills` 严禁复制其专有代码，仅可作开放格式参考。
- **音视频与通用桌面工具（`FFmpeg`、`LosslessCut`、`Playwright`、`ShareX`）**：超出首期组卷/答案/成绩核心闭环，按需由教师自行使用，不纳入核心依赖。
