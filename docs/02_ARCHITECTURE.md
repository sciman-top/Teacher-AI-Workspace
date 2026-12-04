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
   - 公式块采用三件套：`latex`（规范线性形式，AI 标注/精简/选题与本地预览的唯一输入）、`omml`（Office 输出形式，由 `latex` 经默认公式链派生或取自源文档）、`source_ref`（原始依据）；逐式等价与失效规则见 `contracts/README.md`。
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
| **内核与 CLI** | TypeScript + Node.js 24 ESM（启用 `erasableSyntaxOnly` + `tsc --noEmit`） | `M1-00` 冻结编译与测试规范 |
| **本地题库（M2）** | SQLite（`node:sqlite` / 备选 `better-sqlite3`）+ 内容哈希媒体目录；检索用结构化过滤 + 原文 `INSTR`/连续匹配 | 阶段 2 实测在线备份恢复与检索延迟 |
| **正文原生公式** | `Pandoc 3`（`--sandbox` + 超时）为主链；`temml`（MIT）+ `mathml2omml`（LGPL-3.0-or-later）为 `M0-05` 条件候选 | 阶段 0 实测 Word/PPT `<a14:m><m:oMath>` 双端编辑态 |
| **正文 MathType OLE** | 首选 Word 内置公式转换器（`Convert Equation to Office Math`）；次选 MathType 7.8 translator 文本人工加速；`mtef-go`/`mathtype_to_mathml`/LibreOffice 仅对照；不预设自研 MTEF | **阶段 0 第一复核点**（`M0-03`，待 `M0-04` 后实测并产出逐式等价 `latex`） |
| **DOCX / PPTX 生成** | 双轨 DOCX（R01 OOXML 原位安全剥离；R02/R03 片段搬运或评估 `docx`）+ `fflate` 导出器；PPTX 走参数化主题槽 + 自生成 OOXML | 阶段 1 真机 Word/PowerPoint 打开、表格保真与放映 |
| **WMF/EMF 代理与图片轻处理** | Windows 内置 PowerShell/.NET `System.Drawing`（GDI+，零第三方依赖）优先；纯 JS 备选 `jimp` | 阶段 1 实测 300 DPI PNG 代理清晰度与虚线保留 |
| **PDF 解析与裁图** | `pdfjs-dist`（文本坐标 + 零原生 `.node` 裁图路线另核） | `M0-06` 双栏坐标与渲染实测（未过 `M1-06c` 前不支持） |
| **Excel 与原生图表（M3）** | 数据读写用 `exceljs`；原生图表禁用 `exceljs` 往返，优先评估 `excelize-wasm` / `XlsxWriter` / 定向改 ZIP / Excel COM | `M3-02` 实测图表可编辑性 |
| **Office COM 桥** | PowerShell 7 薄脚本（交互会话、单机串行、禁用宏、防误杀） | `M0-04`/`M1-04` 已开窗口并发实测 |
| **结构与符号校验** | `physics-symbols.json` + 可选 `FormulaOfficeMathValidator`（均待从同级仓 `physics-ppt-toolkit` 吸收） | 开发/回归按需启用 |
| **本地预览界面** | Node 内置 HTTP + 单页静态页 + 离线 Temml/KaTeX（渲染 IR `latex`） | `M1-12` 最小预览与严格 CSP/同源校验 |
| **打包与分发** | 资产包先行 + 校内首选极简核心便携 ZIP（引导获取并校验外置 Node/Pandoc）+ 对外签名 MSIX/MSI 或签名安装器 | `M1-15`/`M4-02`/`M4-04` 实测（详细安全与分发规则见 `docs/08_SECURITY_DEPLOY.md`） |

**长任务执行边界**：CLI 与 HTTP 复用业务服务，但 Pandoc/Office 与含同步调用的既有导出器或 `node:sqlite` `DatabaseSync` 重查询不得直接阻塞 HTTP 主事件循环。统一采用 Node 24 原生 **`node:worker_threads`** 承载同步计算/查询，用异步 **`child_process.spawn` + `AbortController`** 驱动 Pandoc / PowerShell COM 串行任务、超时与取消；页面可查询忙碌/完成/失败状态并请求取消。取消只清理任务拥有的子进程/临时文件，Office 仍遵守会话所有权护栏；超时、取消和失败不发布半成品并保留旧完整交付。M1-00 冻结执行接口，M1-12 验收转换期间页面状态可响应；不引入外部队列平台。

## 4. 目录布局与资产分层
- **程序安装目录**：`%LOCALAPPDATA%\Programs\TeacherAIWorkspace\`（`runtime/`、`app/`、`tools/`），升级可整体替换。
- **教学资产目录**（用户自选，与程序分离，支持备份与筛选导出）：`bank/`（SQLite + 哈希媒体）、`profiles/`（个人规范/蓝图/主题参数）、`templates/`、`golden/`（黄金样本）、`output/`（按任务分目录）。
- **学生历史私密目录**（独立于教学资产，**默认避开 OneDrive 等云盘同步目录**，不进任何分享包与联网 Agent 工作区）：保存学生稳定标识、考试版本、总分/小题分、缺考与订正记录；作为独立可选模块（M3）按需启用，不阻塞核心教学套件首个发行版。
- **Skill 划分与后期 MCP 演进**：`.agents/skills/` 维持 **5 份活跃 Skill**（`teacher-question-processing`、`teacher-exam-assembly`、`teacher-document-production`、`teacher-quality-review`、`learn-and-improve`；原暂缓占位 `teacher-resource-workflow` 已撤出并留存于 Git 历史 `02083c7`）；Phase 2+ 可按需在同一内核上封装极薄 **Local STDIO MCP Server**（仅 3–5 个粗粒度工具，原生返回文本与 PNG `ImageContent` 供多模态看图及原子回写，零付费 API）。

## 5. 集成边界
- CLI 与最小本地界面共用业务服务，三种业务入口共用题目身份、版本与后半链；所有模块统一遵守 `contracts/README.md` 的 `semantic_ready`、批准失效与不可变版本目录发布语义。
- 公共配置、CLI、依赖锁文件与共享接口由整合者逐波次合并并验证真实调用；最终发行物须由最终合并 commit 重建并登记包哈希。
