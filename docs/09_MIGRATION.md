# 09 同级项目吸收矩阵与历史草案登记（V7.0 基线）

## 1. 五个同级项目吸收矩阵
原则：**吸收资产、契约、机制与已实证的窄组件，绝不整仓合并**（四个吸收候选仓——除保持完全独立的 PhysicsVizLab 外——合计约 24.9 万行异构代码，整仓合并会破坏轻量化与可维护性）。吸收时绑定具体文件版本/commit，不写“采用最新版”。

| 项目 | 技术栈 | 吸收内容 | 明确不吸收 | 吸收方式与前置条件 |
|---|---|---|---|---|
| **classroom-answer-toolkit** | Node 24 ESM + WPF + PS7 + Pandoc | `tools/latex-renderer/` 的原生公式 DOCX/PPTX 导出器、拆题原型、LaTeX 校验；初中物理答案规范；Inno Setup 脚本参考（对外正式安装器须代码签名，校内首选便携目录，见 `docs/08_SECURITY_DEPLOY.md`）；2015–2026 广州真题黄金样本 | `tools/ai-gateway`（付费 API 网关）；WPF 桌面壳；75 KB 单文件 PS1 编排脚本 | **修补后窄组件复用**：吸收前必须修补 WMF/EMF 静默丢图、多图 `figures[0]` 截断、COM 脚本直接 `Quit()`；且确认其 PPTX 导出器不支持外部母版 |
| **physics-ppt-toolkit** | PS7 + COM + .NET 校验器 | `physics-symbols.json` 符号表；`PhysicsPpt.Common.ps1` COM 防误杀与重试范式；`FormulaOfficeMathValidator`（可选 CLI）；视觉审查 Skill 协议；交付目录三层命名 | 旧课件局改主线（禁止重排，与新组卷相反）；个人品牌硬编码；单课数值公式白名单；VBA | **保持原仓独立**（继续负责旧课件局改），按需抽取积木与独立调用 |
| **k12-question-graph** | .NET 10 + PostgreSQL + React 19 | 领域模型（知识点前置关系、版本化、映射分来源、估计与实测分列、短缺解释）；JSON Schema 契约；成绩小题分诊断流程；**经核对清洗后的**广州中考知识树/考点/年报得分率元数据 | PostgreSQL 与全栈平台；治理脚本；朴素贪心选题与合成草稿换题实现；`c003-question-item-full.csv` 脏文本题干（`production_eligible=false`） | **模型、Schema 与清洗后元数据吸收**，在主栈轻量重写 |
| **ai-content-delivery-studio** | .NET 10 WPF + SQLite + SkiaSharp | 内容修订后使下游批准失效机制（`ScientificFigureWorkflow.cs`）；暂存后整体交付范式；确定性 SVG vs 光栅分流与六维科学图审查方法论 | 9.4 万行 WPF 应用与 14 个专题硬编码渲染器 | **纯机制与方法论借鉴**（0 代码吸收） |
| **PhysicsVizLab** | React 19 + Three.js + Blender | 无 | 全部（不做科学边界元数据，不做可选资源包挂接） | **【已确认】保持完全独立**，成品按普通视频/链接由教师自行插入 |

## 2. 历史讨论与评审草案登记（已从工作区移除，保留于 Git tag `archive-docs-2026-12` / `02083c7`）
以下历史草案及早期暂缓占位 Skill 均已收口至现行真源（`DECISIONS.md`、`docs/01`–`09`、`contracts/README.md` 与 `plan/`），并按 D36 从工作区移除以消除冗余体积与上下文噪点；如需定向追溯原始推理，可通过 `git show archive-docs-2026-12:<路径>`（或 `02083c7`）只读查看，不再作为现行实施依据：

| 原路径（见 Git `02083c7`） | 历史角色 | 现行状态 |
|---|---|---|
| `docs/archive/AI提案-产品与技术方案-2026-12-02.md` | V7 架构讨论底稿 | 已吸收并按多轮评审纠偏 |
| `docs/archive/产品需求与方案共识-2026-12-01.md` | 需求与红线讨论共识 | 已并入 `docs/01`、`03`、`04`、`DECISIONS.md` |
| `docs/archive/v7_product_tech_blueprint_draft.md` | 产品交互与槽位草案 | 已吸收产品抽象（是否引入独立薄工具按实证裁决，不采信旧稿乐观假设） |
| `docs/archive/全面深度审查评审.md` | 阶段性审查报告 | 已落实 |
| `docs/archive/Teacher AI V6.0 深度工程评审.txt` | V6.0 工程评审输入 | 已留存于 Git 历史 |
| `docs/archive/deep-research-report.md` | 早期外部调研输入 | 已留存于 Git 历史 |
| `docs/archive/skills/teacher-resource-workflow/SKILL.md` | 暂缓的 V6 占位 Skill | 已撤出活跃目录，活跃 Skill 保持 5 份 |

## 3. 文档维护边界
- **单一真源**：`README.md` 为导航，`START_HERE.md` 为启动与授权入口，`DECISIONS.md` 保留裁决沿革（已覆盖旧条目带内联标注），现行规格由 `docs/01`–`09` 和 `contracts/README.md` 承接，任务真源为 `plan/tasks.json`（`plan/TASKS.md` 自动生成）。
- **按职责维护资产**：`profiles/`、`templates/`、`workflows/` 及 5 份活跃 Skill 保持各自职责；Skill 当前仍是初稿，示例与验证报告不能冒充实际产品能力。
- **证据不倒推**：`VALIDATION_REPORT.md` 仅记录已实际运行的命令与证明边界，早期逐轮流水账归 Git 历史。
