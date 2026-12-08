# 02 最终工程终态、架构与技术栈（V7.0 基线）

## 1. 逻辑架构：一个中间结构，五个模块，三个入口

```mermaid
flowchart TD
    subgraph Entries["三个入口（共用唯一内核与校验器）"]
        E1["本地 Agent 直连<br/>(CLI + 5 份活跃 Skill / 阶段 1 后期可选薄 STDIO MCP)"]
        E2["剪贴板接力 + 单页最小预览<br/>(本地 HTTP + 离线公式渲染 + 浏览器)"]
        E3["无 AI 规则兜底<br/>(离线/应急)"]
    end

    subgraph Core["确定性内核（TypeScript / Node.js 24 试行）"]
        MOD_EXTRACT["提取与配对"]
        MOD_SELECT["科学选题"]
        MOD_ANSWER["答案处理"]
        MOD_DELIVER["原生排版与交付"]
        MOD_SCORES["独立本地成绩与学生历史"]
        IR["任务快照 / 中间结构<br/>(语义块 + 源引用 + 三层版本状态)"]
        MOD_EXTRACT --> IR
        MOD_SELECT <--> IR
        MOD_ANSWER <--> IR
        IR --> MOD_DELIVER
    end

    subgraph Storage["数据与外置工具（严格分离）"]
        S1["教学资产目录<br/>(SQLite 题库 / 媒体 / 规范 / 模板)"]
        S2["学生历史私密目录<br/>(避开云盘同步，不进分享包)"]
        T1["外置工具边界<br/>(Pandoc / OLE转换 / COM桥 / 校验器)"]
    end

    Entries --> Core
    Core <--> S1
    MOD_SCORES <--> S2
    MOD_SCORES -. "仅获准汇总得分率(可选)" .-> MOD_SELECT
    Core --> T1
```

## 2. 中间结构（IR）与核心数据语义
1. **混合表示（语义内容 + 原貌依据并存）**：
   - 每个任务目录使用普通文件保存快照（`input/`、`ir/paper.json`、`ir/items/<题ID>.json`、`assets/`、`checks.json`、`output/`），内核函数直接调用并在检查点持久化。
   - 每题同时保留**语义内容块**（供 AI 标注/精简与 PPT 排版）与**原始包/对象/区域引用**（供保真提取、OLE 转换与复核）。
   - 公式块采用三件套与单向分轨契约：`latex`、`omml`、`source_ref`——源文档原生 OMML 直接透传（`latex` 仅作给 AI 阅读/预览的只读语义投影），AI 生成与手改公式以 `latex` 为唯一真源单向生成 `omml`；失效与哈希绑定细则见 `contracts/README.md`。
2. **三层内容状态与版本绑定**：
   - 每题与答案严格分层：`source`（提取原值，只读） / `ai_draft`（AI 产出，可刷新） / `teacher_override`（教师手工修改/手绘/锁定）。
   - `teacher_override` **必须绑定来源版本**；源题干、选项或条件变动时保留人工修改、标“待复核”并使旧批准失效（绑定字段与失效细则见 `contracts/README.md`）。
   - 科学批准与 QA 证据绑定当前生效内容版本与哈希，生效科学内容改变即失效、纯版式变化不撤销批准（完整规则以 `contracts/README.md` 为唯一细则源）。
3. **原子单位与整体发布**：
   - 共享材料题组作为原子单位处理，不随意拆散；显示题号仅作渲染层，答案与手绘图永远绑定稳定题 ID。
   - 交付包先在暂存区完成校验，全部通过后再原子发布到 `output/01_交付物/`，杜绝新版学生卷混入旧版答案。

## 3. 技术栈选型索引（路线 A 暂定试行；详细许可与边界见 `docs/07_ECOSYSTEM.md`）
原则：**以 TypeScript / Node.js 24 ESM 作为集成主线，但不为统一语言强行用 JS 解决所有 Office/PDF/Excel 问题**。

| 能力域 | 选型摘要 | 关键复核点 |
|---|---|---|
| **内核与 CLI** | TypeScript + 固定小版本 Node.js 24 ESM（启用 `erasableSyntaxOnly` + `tsc --noEmit`，发行编译 JS） | `M1-00` 冻结编译、测试和运行时能力；原生 TS 运行仅作开发便利 |
| **本地题库（M2）** | SQLite（`node:sqlite` / 备选 `better-sqlite3`）+ 内容哈希媒体目录；检索用结构化过滤 + 原文 `INSTR`/连续匹配 | 阶段 2 实测在线备份恢复与检索延迟 |
| **正文原生公式** | **首选已测 `KaTeX`（MIT；`temml` 为候选）+ 本机 Office16 `MML2OMML.XSL`（经内置 `powershell.exe 5.1` `XslCompiledTransform` 批处理，零 220 MB Pandoc / 零 GPL/LGPL）**；`Pandoc 3`（`--sandbox`）退为开发对照/无 Office 兜底 | `M0-05`：KaTeX 转换 228/228，Word 识别 20 条，PPT 封装/导 PDF 探针通过；temml 未测 |
| **正文 MathType OLE** | 未装 MathType 同事机首选 Word 内置公式转换器（`Convert Equation to Office Math`）；已装 MathType 7.8 本机首选 `Convert Equations` 导出 translator 文本接本机 `MML2OMML.XSL`；`mtef-go`/`mathtype_to_mathml`/`transpect/mathtype-extension` 作离线对照；LibreOffice 已实证 0/117 淘汰 | `M0-02`/`M0-03` 实证广州中考双版 100% 为 `Equation.DSMT4`（20+97）；候选仍须整卷转换、对象映射、回填与真机核验；GUI 入口存在不等于可用 |
| **DOCX / PPTX 生成** | 双轨 DOCX（R01 OOXML 原位安全剥离含 Run 级填答清零；R02/R03 预制母版 + OOXML 节点片段搬运，复杂跨卷合并按需评估 .NET `DocumentFormat.OpenXml` 薄 CLI，放弃 `docx` npm 摇摆）+ `fflate`；PPTX 走参数化主题槽 + 自生成 OOXML（含分步出答案） | 阶段 1 真机 Word/PowerPoint 打开、表格保真与放映 |
| **WMF/EMF 代理与图片轻处理** | Windows 内置 `powershell.exe 5.1`（.NET Framework 4.8 `System.Drawing` GDI+，按 `MetafileHeader` 物理尺寸重绘 300 DPI PNG，零 PS7 依赖）优先；纯 JS 备选 `jimp` | 阶段 1 实测 300 DPI PNG 代理清晰度与虚线保留 |
| **PDF 解析与裁图** | `pdfjs-dist`（文本坐标 + 零原生 `.node` 裁图路线另核） | `M0-06` 双栏坐标与渲染实测（未过 `M1-06c` 前不支持） |
| **Excel 与原生图表（M3）** | 数据读写用 `exceljs`；原生图表禁用 `exceljs` 往返，优先评估 `excelize-wasm` / `XlsxWriter` / 定向改 ZIP / Excel COM | `M3-02` 实测图表可编辑性 |
| **Office COM 桥** | **兼容 Windows 内置 `powershell.exe 5.1`** 的薄脚本（单机串行、硬超时、禁用宏、会话所有权防误杀、`[ref]0` 关闭）；本机已装 MathType 时 DOCX→PDF 须防隐藏态挂起并支持 LibreOffice/降级兜底 | `M0-04` 已实证 Word/PPT 护栏与 MathType Add-in 隐藏态阻塞边界，`M1-04` 封装落地 |
| **结构与符号校验** | `physics-symbols.json` + 可选 `FormulaOfficeMathValidator`（均待从同级仓 `physics-ppt-toolkit` 吸收） | 开发/回归按需启用 |
| **本地预览界面** | Node 内置 HTTP + 单页静态页 + 离线 `KaTeX`/`temml`（MIT，与公式主链共用引擎） | `M1-12` 最小预览、分批定界剪贴板接力与严格 CSP/同源校验 |
| **打包与分发** | 资产包先行 + 校内首选便携 ZIP（摆脱 Pandoc 后可直接内置具 OpenJS Foundation 有效签名的 `node.exe` 实现零首次联网下载、零 PS7/Pandoc 依赖）+ 对外签名 MSIX/MSI 或签名安装器 | `M1-15`/`M4-02`/`M4-04` 实测（详细安全与分发规则见 `docs/08_SECURITY_DEPLOY.md`） |

**长任务执行边界**：CLI 与 HTTP 复用业务服务，但 Pandoc/Office 与含同步调用的既有导出器或 `node:sqlite` `DatabaseSync` 重查询不得直接阻塞 HTTP 主事件循环。统一采用 Node 24 原生 **`node:worker_threads`** 承载同步计算/查询，用异步 **`child_process.spawn` + `AbortController`** 驱动 Pandoc / PowerShell COM 串行任务、超时与取消；页面可查询忙碌/完成/失败状态并请求取消。取消只清理任务拥有的子进程/临时文件，Office 仍遵守会话所有权护栏；超时、取消和失败不发布半成品并保留旧完整交付。M1-00 冻结执行接口，M1-12 验收转换期间页面状态可响应；不引入外部队列平台。

## 4. 目录布局与资产分层
- **程序安装目录**：`%LOCALAPPDATA%\Programs\TeacherAIWorkspace\`（`runtime/`、`app/`、`tools/`），升级可整体替换。
- **教学资产目录**（用户自选，与程序分离，支持备份与筛选导出）：`bank/`（SQLite + 哈希媒体）、`profiles/`（个人规范/蓝图/主题参数）、`templates/`、`golden/`（黄金样本）、`output/`（按任务分目录）。
- **学生历史私密目录**（独立于教学资产，**默认避开 OneDrive 等云盘同步目录**，不进任何分享包与联网 Agent 工作区）：保存学生稳定标识、考试版本、总分/小题分、缺考与订正记录；作为独立可选模块（M3）按需启用，不阻塞核心教学套件首个发行版。
- **Skill 划分与轻量 MCP 演进**：`.agents/skills/` 维持 **5 份活跃 Skill**（`teacher-question-processing`、`teacher-exam-assembly`、`teacher-document-production`、`teacher-quality-review`、`learn-and-improve`；原暂缓占位 `teacher-resource-workflow` 已撤出并留存于 Git 历史 `02083c7`）；阶段 1 后期（紧随 `M1-12`）即可按需在同一内核上封装百行级极薄 **Local STDIO MCP Server**（仅 3–4 个粗粒度工具，原生返回文本与 PNG `ImageContent` 供多模态看图及原子回写，零付费 API）。

## 5. 集成边界
- CLI 与最小本地界面共用业务服务，三种业务入口共用题目身份、版本与后半链；所有模块统一遵守 `contracts/README.md` 的 `semantic_ready`、批准失效与不可变版本目录发布语义。
- 公共配置、CLI、依赖锁文件与共享接口由整合者逐波次合并并验证真实调用；最终发行物须由最终合并 commit 重建并登记包哈希。

> 2026-12-08 证据限定：M0-05 实测引擎为 KaTeX，temml 仍为候选；228/228 是该样本转换覆盖，Word 识别覆盖 20 条，PPT 为已记录封装/导 PDF 探针，不表示 228 条均经双端逐式语义与视觉验收。Node 实验版本 24.12.0 与生态表引用的 24.14/24.15 行为须分别对待。

## 6. 工程终态与模块依赖（设计基线）
终态是一套本地程序和同一套业务服务。入口只负责输入/展示，业务服务组织有限步骤，领域逻辑不引用浏览器、COM 或具体转换器；文件、数据库和外置进程是边界适配。采用普通模块和函数，不建立插件市场、通用 DAG 执行器或常驻 Agent 调度层。

| 模块 | 输入 → 输出 | 可依赖 / 不承担 |
|---|---|---|
| 任务与状态 | 输入副本、修改、批准 → 版本快照与影响集合 | 版本/权限契约；不解析 Office 或判教学科学性 |
| 提取与配对 | 文档/能力清单 → 双轨 IR、来源映射、局部异常 | 文档/公式/图代理适配；不擅自补答案 |
| 答案与选题 | 有效 IR、用途/蓝图 → 候选请求与经校验草稿 | 共享权限与回写校验；不管理账户或模型路由 |
| 生产与校验 | 有效快照、所选产物/版式 → 暂存产物与证据 | 窄文档/公式/COM 适配；不覆盖人工外改 |
| 发布与资产 | 校验结果 → 不可变版本包；确认条目 → 题库/导出包 | 只发布选定且达标产物；私密历史不混入资产 |
| 私密成绩 | 本地授权数据 → 本地统计、获准聚合 | 独立数据存储；不向 AI 入口暴露学生明细 |

CLI、HTTP 与可选 MCP 调用同一业务服务和权限/版本校验，不各建一套任务状态。私密模块即使复用界面组件，也保留独立存储与访问入口。

## 7. 未知技术的有限替换边界
适配边界仅覆盖已识别的不确定性：正文公式生成、OLE 转换、Office 导出、跨卷 OOXML 合并和后期图表。调用方只接收能力检测、输入源引用、结果映射、链版本、证据与局部失败，不依赖供应方菜单、临时路径或进程对象。接口细则见 `contracts/README.md`，代码与具体小版本未来 M1-00 冻结。
- OLE 未验证：保留 Word/MathType 候选，不能处理时只阻断受影响正式成果；可在未来裁决重定范围为原生 OMML 输入独立切片；启动前同步调整相应任务输入、依赖与验收，不把 M1-06b 的 OLE 接入标成功。设计不等待点菜单，实操不跳过质量红线。
- Office/PDF 不可用：可选择不生成 PDF，仅发布已请求且达标的 DOCX/PPTX；若 PDF 为本次必需则该包不标完整。
- 跨卷搬运不可靠：先交付单卷 R01；M1B 选择复用工具、窄适配或暂缓，不扩成通用文档引擎。
- 选型失败不改稳定题身份、三层内容和发布契约；只替换对应适配及其派生证据，不重写主架构。
