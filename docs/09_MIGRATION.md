# 09 同级项目吸收矩阵与历史草案登记（V7.0 基线）

## 1. 五个同级项目吸收矩阵
原则：**吸收资产、契约、机制与已实证的窄组件，绝不整仓合并**（四个有代码仓库合计约 24.9 万行异构代码，整仓合并会破坏轻量化与可维护性）。吸收时绑定具体文件版本/commit，不写“采用最新版”。

| 项目 | 技术栈 | 吸收内容 | 明确不吸收 | 吸收方式与前置条件 |
|---|---|---|---|---|
| **classroom-answer-toolkit** | Node 24 ESM + WPF + PS7 + Pandoc | `tools/latex-renderer/` 的原生公式 DOCX/PPTX 导出器、拆题原型、LaTeX 校验；初中物理答案规范；Inno Setup 安装包脚本；2015–2026 广州真题黄金样本 | `tools/ai-gateway`（付费 API 网关）；WPF 桌面壳；75 KB 单文件 PS1 编排脚本 | **修补后窄组件复用**：吸收前必须修补 WMF/EMF 静默丢图、多图 `figures[0]` 截断、COM 脚本直接 `Quit()`；且确认其 PPTX 导出器不支持外部母版 |
| **physics-ppt-toolkit** | PS7 + COM + .NET 校验器 | `physics-symbols.json` 符号表；`PhysicsPpt.Common.ps1` COM 防误杀与重试范式；`FormulaOfficeMathValidator`（可选 CLI）；视觉审查 Skill 协议；交付目录三层命名 | 旧课件局改主线（禁止重排，与新组卷相反）；个人品牌硬编码；单课数值公式白名单；VBA | **保持原仓独立**（继续负责旧课件局改），按需抽取积木与独立调用 |
| **k12-question-graph** | .NET 10 + PostgreSQL + React 19 | 领域模型（知识点前置关系、版本化、映射分来源、估计与实测分列、短缺解释）；JSON Schema 契约；成绩小题分诊断流程；**经核对清洗后的**广州中考知识树/考点/年报得分率元数据 | PostgreSQL 与全栈平台；治理脚本；朴素贪心选题与合成草稿换题实现；`c003-question-item-full.csv` 脏文本题干（`production_eligible=false`） | **模型、Schema 与清洗后元数据吸收**，在主栈轻量重写 |
| **ai-content-delivery-studio** | .NET 10 WPF + SQLite + SkiaSharp | 内容修订后使下游批准失效机制（`ScientificFigureWorkflow.cs`）；暂存后整体交付范式；确定性 SVG vs 光栅分流与六维科学图审查方法论 | 9.4 万行 WPF 应用与 14 个专题硬编码渲染器 | **纯机制与方法论借鉴**（0 代码吸收） |
| **PhysicsVizLab** | React 19 + Three.js + Blender | 无 | 全部（不做科学边界元数据，不做可选资源包挂接） | **【已确认】保持完全独立**，成品按普通视频/链接由教师自行插入 |

## 2. 历史讨论与评审草案登记（已归档至 `docs/archive/`，非现行真源）
以下文件已统一归档至 `docs/archive/` 作为只读历史推导与证据档案，不再作为现行实施依据，避免被并行 AI 误读污染上下文；所有已采纳结论均已收口至 `DECISIONS.md`、`docs/01`–`09` 与 `plan/`：

| 文件 | 历史角色 | 现行状态 |
|---|---|---|
| `docs/archive/AI提案-产品与技术方案-2026-12-02.md` | V7 架构讨论底稿 | 已归档（核心框架已吸收，许可/图表/OLE/学生历史等已按多轮评审纠偏） |
| `docs/archive/产品需求与方案共识-2026-12-01.md` | 需求与红线讨论共识 | 已归档（核心红线已并入 `docs/01`、`03`、`04`、`DECISIONS.md`） |
| `docs/archive/v7_product_tech_blueprint_draft.md` | 产品交互与槽位草案 | 已归档（吸收产品抽象；Python Embeddable可用于内嵌分发，不因该机制本身否决Python。是否引入独立薄工具由当前需求、依赖和实证决定，旧稿的便携/兼容乐观假设不视为验证） |
| `docs/archive/全面深度审查评审.md` | 阶段性审查报告 | 已归档 |
| `docs/archive/Teacher AI V6.0 深度工程评审.txt` | V6.0 工程评审输入 | 已归档 |
| `docs/archive/deep-research-report.md` | 早期外部调研输入 | 已归档 |

## 3. 旧文档维护边界
- **保留归档**：上述6份草案保留原文与Git历史，不继续同步旧技术结论，不参与日常实施决策。需要核查原始推理或遗漏时按登记表定向读取，不全量加载。
- **维护活跃文件**：README为导航，START_HERE为启动与授权入口；DECISIONS保留裁决沿革，现行需求/架构/规范由docs/01–09和contracts承接；任务机器真源为plan/tasks.json，人读清单与路线图同步维护。
- **按职责更新资产**：profiles、templates、quality、workflows及5份活跃Skill保留各自职责（暂缓占位 `teacher-resource-workflow` 已归档至 `docs/archive/skills/`，避免进入宿主发现产生上下文噪点）；有冲突时修正具体条目。Skill当前仍是初稿，示例与验证报告不能冒充实际产品能力。
- **裁决与证据不覆写**：DECISIONS的D19中35项与旧纸型属于历史，现行以D20–D23及后续明确裁决为准；VALIDATION_REPORT记录的既往命令与范围不能被后来改动倒推为已验证。新证据追加范围与日期，不改写旧事实。
- **归档排除的边界**：当前.antigravityignore含docs/archive/；.gitignore没有该条目，且归档文件仍受Git跟踪。Git忽略本来也不能保证已跟踪内容不被AI读取；宿主是否遵循索引排除须分别验证。其他宿主默认按本登记定向读取，不声称归档实现访问隔离。
- **本轮无删除项**：未发现必须永久删除的唯一历史依据；不为减少文件数量丢掉原始讨论，也不新增一套重复规格。将来确证重复、无独立价值的文件才做可回滚清理。
