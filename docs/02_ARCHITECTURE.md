# 02 最终工程终态、架构与技术栈（V7.0 基线）

## 1. 逻辑架构：一个中间结构，五个模块，三个入口

```mermaid
flowchart TD
    subgraph Entries["三个入口（共用唯一内核与校验器）"]
        E1["本地 Agent 直连<br/>(CLI + 5 份活跃 Skill / 后期可选薄 STDIO MCP)"]
        E2["剪贴板接力 + 单页最小预览<br/>(本地 HTTP + 离线公式渲染 + 浏览器)"]
        E3["无 AI 规则兜底<br/>(离线/应急)"]
    end

    subgraph Core["确定性内核（TypeScript / Node.js 24 试行）"]
        M1["提取与配对"]
        M2["科学选题"]
        M3["答案处理"]
        M4["原生排版与交付"]
        M5["独立本地成绩与学生历史"]
        IR["任务快照 / 中间结构<br/>(语义块 + 源引用 + 三层版本状态)"]
        M1 --> IR
        M2 <--> IR
        M3 <--> IR
        IR --> M4
    end

    subgraph Storage["数据与外置工具（严格分离）"]
        S1["教学资产目录<br/>(SQLite 题库 / 媒体 / 规范 / 模板)"]
        S2["学生历史私密目录<br/>(避开云盘同步，不进分享包)"]
        T1["外置工具边界<br/>(Pandoc / OLE转换 / COM桥 / 校验器)"]
    end

    Entries --> Core
    Core <--> S1
    M5 <--> S2
    M5 -. "仅获准汇总得分率(可选)" .-> M2
    Core --> T1
```

## 2. 中间结构（IR）与核心数据语义
1. **混合表示（语义内容 + 原貌依据并存）**：
   - 每个任务目录使用普通文件保存快照（`input/`、`ir/paper.json`、`ir/items/<题ID>.json`、`assets/`、`checks.json`、`output/`），内核函数直接调用并在检查点持久化。
   - 每题同时保留**语义内容块**（供 AI 标注/精简与 PPT 排版）与**原始包/对象/区域引用**（供保真提取、OLE 转换与复核）。
   - 公式块采用三件套：`latex`（规范线性形式，AI 标注/精简/选题与本地预览的唯一输入）、`omml`（Office 输出形式，由 `latex` 经默认公式链派生或取自源文档）、`source_ref`（原始依据）；逐式等价与失效规则见 `contracts/README.md`。
2. **三层内容状态与版本绑定**：
   - 每题与答案严格分层：`source`（提取原值，只读） / `ai_draft`（AI 产出，可刷新） / `teacher_override`（教师手工修改/手绘/锁定）。
   - `teacher_override` **必须绑定来源版本号**；源题干、选项或条件变动时，保留人工修改但不自动覆盖，标记为“待复核”并使旧批准状态失效。
   - 科学批准及相关QA证据绑定当前生效题干、答案和决定语义的题图/手绘图的内容版本与哈希；同题干下重生成答案或替换手绘图，若生效科学内容改变，旧批准及相关证据立即失效，仅重做受影响复核与产物。被人工覆盖而未生效的草稿变化不影响当前批准；纯版式变化不撤销科学批准。
3. **原子单位与整体发布**：
   - 共享材料题组作为原子单位处理，不随意拆散；显示题号仅作渲染层，答案与手绘图永远绑定稳定题 ID。
   - 交付包先在暂存区完成校验，全部通过后再原子发布到 `01_交付物/`，杜绝新版学生卷混入旧版答案。

## 3. 技术栈选型（路线 A 暂定试行 + 独立工具边界）
原则：**以 TypeScript / Node.js 24 ESM 作为集成主线（最大程度复用 `classroom-answer-toolkit` 已验证组件），但不为统一语言强行用 JS 解决所有 Office/PDF/Excel 问题**。

| 能力域 | 选型方案 | 许可与边界 | 待实证复核点 |
|---|---|---|---|
| **内核与 CLI** | TypeScript + Node.js 24 ESM | MIT；CLI 与本地 HTTP 共用同一业务服务；若利用 Node 24 原生 type-stripping，须启用 `erasableSyntaxOnly`（禁用 `enum`/namespace/未解析 `paths` 别名）并保持 `tsc --noEmit` 门禁 | `M1-00` 脚手架冻结编译与测试规范 |
| **本地题库（阶段 2）** | SQLite（`node:sqlite`，Node 24.15+ Stability 1.2 RC；备选 `better-sqlite3`）+ 媒体目录 | 公有领域 / MIT；注意 `DatabaseSync` 同步阻塞事件循环、默认 `defensive` 与 `0/1` 布尔语义；检索优先结构化过滤 + 原文 `INSTR`/连续匹配（FTS5 `trigram` 不支持 1–2 字中文 `MATCH`） | 阶段 2 实测 `sqlite.backup()` 在线备份恢复与检索延迟 |
| **正文原生公式** | 保留 `Pandoc 3`（独立二进制调用，默认 `--sandbox` 与超时）为现行主链；`temml` + `mathml2omml` 列为条件候选 | Pandoc 为 GPL-2.0+（`--sandbox` 处理 `docx` 须 `embed_data_files` 编译版并显式传参）；`temml` 为 MIT，**`mathml2omml` 为 LGPL-3.0-or-later**（分发须保持独立未混淆外部模块满足重链接义务，不得静态打入单文件 bundle/SEA） | 阶段 0 实测公式覆盖、Word 与 PowerPoint `mc:AlternateContent` + `<a14:m><m:oMath>` 桌面双击编辑态与 `FormulaOfficeMathValidator`；不提前替换 Pandoc |
| **正文 MathType OLE** | 待阶段 0 实证，按已核实候选比较：**首选 Word 内置公式转换器**（点击公式对象的 `Convert Equation to Office Math`，可整卷 `Apply to all equations`；`riched20.dll` 另导出 `ConvertEquationFrom*`）；本机已装 MathType 7.8 时可经其 Convert Equations 转出 translator 文本（MathML/LaTeX）后接本机 `MML2OMML.XSL`/Pandoc；开源 MTEF 解码器（`mtef-go`、`mathtype_to_mathml`，均长期未维护）与 LibreOffice（官方 bug 33590 仍开放）仅作对照；Word VBA 无原生 `OLEFormat.ConvertToOMML` | 不预设自研 MTEF 解码器；允许主内核经子进程调用独立薄外置工具；MathType 为商业软件，仅本机人工使用、不随包再分发 | **阶段 0 第一复核点**（待 `M0-04` 后以 `2026广州中考` 及多源代表解析卷实测；各路线须同时产出逐式等价的 `latex` 线性形式） |
| **DOCX / PPTX 生成** | **双轨 DOCX**：R01 已选解析卷学生卷优先 **OOXML 原位安全剥离解析**（保留复杂实验表格与原图）；R02/R03 重组卷优先 **OOXML 片段搬运**或评估成熟库 `docx`（MIT）；精简答案与 PPTX 窄吸收 `classroom-answer-toolkit` 导出器（`fflate` 拼装 OOXML，先修补多图与 WMF 漏图，预检在 Pandoc 前直扫 ZIP XML 与全部 `_rels` 外链） | MIT；首期 PPT 走参数化主题槽 + 自生成 OOXML（盒模型保守权重估算公式高度），不承诺任意外部母版 | 阶段 1 真机 Word/PowerPoint 打开、实验表格保真与放映验收 |
| **WMF/EMF 代理与图片轻处理（`M1-03`/`M1-10`）** | **Windows 内置 PowerShell/.NET `System.Drawing`（GDI+）优先**：零第三方依赖，将 WMF/EMF 原生渲染为 300 DPI PNG 代理图（供 Web 预览、多模态 AI 看图与作图底图，同时保留原矢量供 Office 嵌入），并统一承担白边裁切、等比缩放与彩图饱和度检测；纯 JS 跨平台备选 `jimp`（MIT） | 零原生 `.node` / VC++ 运行库分发风险，避免 `sharp`/`@napi-rs/canvas` 打包隐患 | 阶段 1 实测 WMF/EMF 代理清晰度、虚线法线保留与干净办公机运行 |
| **PDF 解析与裁图** | `pdfjs-dist`（文本与坐标；页面渲染另核零原生依赖路线） | Apache-2.0；Node 端 `page.render()` 默认依赖原生 `canvas`/`@napi-rs/canvas`，若冲突或双栏提取不足允许浏览器渲染/独立窄工具补位 | 阶段 0 文字 PDF 文本坐标与裁图渲染双项实测 |
| **Excel 与原生图表** | 读写数据可用 `exceljs`（MIT）；**原生图表不采用 `exceljs` 模板读写往返**，优先评估 **`excelize-wasm`（BSD-3-Clause，零原生 `.node`）**、独立 Python `XlsxWriter`（BSD-2-Clause）、定向改 ZIP 与 Excel COM | `exceljs` 不支持创建原生 Chart 且不可默认往返保留图表；优先零 COM 方案降低桌面干扰 | 阶段 3 成绩模块单独验证 |
| **Office COM 桥** | PowerShell 7 薄脚本（交互桌面会话、单机串行、禁用宏、会话所有权防误杀） | MIT；借鉴 `physics-ppt-toolkit` 防误杀范式，Word/PPT/Excel 分别实测 | 阶段 0/1 本机已开 Office 窗口并发测试 |
| **结构与符号校验** | `physics-symbols.json` + 可选调用 `FormulaOfficeMathValidator` | 不强迫发布包携带 .NET SDK | 按需启用 |
| **本地预览界面** | Node 内置 HTTP + 单页静态页面 + **离线单文件 Temml/KaTeX（MIT，遵循严格 CSP `'self'`）公式实时渲染，输入为 IR 公式块的 `latex`**（Edge `--app` 优先，自动回落默认浏览器） | 无重型桌面壳（不做 Electron/WPF） | 阶段 1 最小预览页与公式可视化实测 |
| **打包与分发** | 资产包（轻量先行）+ **校内首选极简核心便携 ZIP/7z（首次运行引导检测/获取外置 Node/Pandoc，并校验 SHA-256 与 Authenticode 签名，不符即拒用；Pandoc 官方签名状态待 `M1-15` 实测）** + 对外正式安装器优先 **MSIX/MSI 或代码签名安装器**（MIT 可评估 SignPath.io 免费签名或 Azure Artifact Signing） | 程序目录与用户数据目录彻底分离；规避未签名 `.exe` SmartScreen 拦截与 220MB GPL 二进制重分发负担 | 阶段 1 内部试用与阶段 4 干净非开发者办公机验收 |

**长任务执行边界**：CLI 与 HTTP 复用业务服务，但 Pandoc/Office 与含同步调用的既有导出器或 `node:sqlite` `DatabaseSync` 重查询不得直接阻塞 HTTP 主事件循环。统一采用 Node 24 原生 **`node:worker_threads`** 承载同步计算/查询，用异步 **`child_process.spawn` + `AbortController`** 驱动 Pandoc / PowerShell COM 串行任务、超时与取消；页面可查询忙碌/完成/失败状态并请求取消。取消只清理任务拥有的子进程/临时文件，Office 仍遵守会话所有权护栏；超时、取消和失败不发布半成品并保留旧完整交付。M1-00 冻结执行接口，M1-12 验收转换期间页面状态可响应；不引入外部队列平台。

## 4. 目录布局与资产分层
- **程序安装目录**：`%LOCALAPPDATA%\Programs\TeacherAIWorkspace\`（`runtime/`、`app/`、`tools/`），升级可整体替换。
- **教学资产目录**（用户自选，与程序分离，支持备份与筛选导出）：`bank/`（SQLite + 哈希媒体）、`profiles/`（个人规范/蓝图/主题参数）、`templates/`、`golden/`（黄金样本）、`output/`（按任务分目录）。
- **学生历史私密目录**（独立于教学资产，**默认避开 OneDrive 等云盘同步目录**，不进任何分享包与联网 Agent 工作区）：保存学生稳定标识、考试版本、总分/小题分、缺考与订正记录；作为独立可选模块（M3）按需启用，不阻塞核心教学套件首个发行版。
- **Skill 划分与后期 MCP 演进**：`.agents/skills/` 维持 **5 份活跃 Skill**（`teacher-question-processing`、`teacher-exam-assembly`、`teacher-document-production`、`teacher-quality-review`、`learn-and-improve`），暂缓占位 `teacher-resource-workflow` 已归档至 `docs/archive/skills/` 以消除宿主发现噪点；Phase 2+ 可按需在同一内核上封装极薄 **Local STDIO MCP Server**（仅 3–5 个粗粒度工具，原生返回文本与 PNG `ImageContent` 供多模态看图及原子回写，零付费 API）。

## 5. 最终集成与能力边界
- 终态为可安装本地工作台、独立资产/Skill和专用薄工具；CLI与最小本地界面共用业务服务，不另建编排平台。三种业务入口共用题目身份、版本与后半链。
- PDF选型属于候选路线：M0-06完成且路线获采纳后由M1-06c接入；未验收前明确不支持。默认正文公式链无论是否进行轻量竞测，均须验证Word与PPT原生结构、编辑和渲染。
- 共享材料依赖完整性与物理分页分离；近似重复不自动合并。模块共同遵守contracts中的semantic_ready与失效语义。
- 发布采用不可变版本目录和完成清单，保留旧完整交付；私密历史数据库单独进行事务导入、幂等、审计、备份恢复与版本迁移，不随题库分享。
- 代码目录互斥只减少文件冲突；公共配置、CLI、依赖锁文件及共享接口由整合者逐波次接入并验证真实调用。最终发行物须由最终合并commit重建并登记哈希。
