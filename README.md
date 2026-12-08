# Teacher AI Workspace V7.0 — 初中物理教师 AI 教学与办公效率套件

**2026-12-05 | 规划基线已完成多轮评审、终态优化与事实纠偏（见 `DECISIONS.md`），当前聚焦框架设计收口，历史 M0 实证有限，关键路线待未来验证（尚无生产代码） | 代码许可：MIT**

## 项目定位
打造一套面向初中物理教师（Windows + MS Office 主力环境）的轻量化本地教学与办公效率套件：**以有限确定性内核、可替换三轨入口与开放资产包，打通“多源试题与答案 → 科学选题 / 已选解析卷直入 → 答案精简 → 学生卷 / 答案 / 自适应讲评课件 + 可选学生历史成绩分析”的可靠交付链**，并支持向校内同行分享、升级与个人资产长期沉淀。

## 七条核心前提（已确认）
1. **正文公式原生**：正式可编辑 DOCX/PPTX 的正文公式必须为 Office 原生公式（OMML，含正文 MathType OLE）；图片内部公式与标注暂缓。
2. **保存学生历史明细（独立可选私密模块）**：本地独立保存学生历史明细（绑定题目版本、考试版本、群体与时间），支持个体趋势与题目实测数据积累；默认不进分享包和联网 Agent 目录，且不阻塞核心教学套件首个发行版。
3. **可沉淀可分发**：积累、迁移、升级和便捷分发是正式产品目标（程序、资产包、个人数据分离；校内首选轻量核心便携包+引导获取并核验签名与哈希的外置工具，对外正式安装器优先签名方案）。
4. **已选卷捷径与科学选题并存**：支持**任意合规来源的已选解析卷直接进入后半链**（教研/校本卷、模拟卷、个人整理卷或题库网站下载卷等），同时支持多卷精选与长期题库科学选题；M1 拆分为 `M1A（直入快轨）` 与 `M1B（多卷精选+最小预览工作台）`。
5. **教师修改受保护**：`source / ai_draft / teacher_override` 三层分离，人工修改绑定内容版本，源内容变更时标“待复核”而不静默覆盖。
6. **实证驱动技术路线**：OLE 转原生公式、轻量公式链、Excel 原生图表均由限定实证决定，不预设自研重型解析器或提前替换 Pandoc。
7. **诚实交付状态**：正式成果必须达标，局部不满足则明确标为草稿/缺项，不静默标合格。

## 文档导航（单一真源）
- `AGENTS.md`：项目级最高执行规则（项目契约 2.0）。
- `START_HERE.md`：协调者与并行 Agent 执行启动指南。
- `DECISIONS.md`：关键裁决记录。
- `contracts/README.md`：双轨 IR、三层版本状态、学生历史与资产包兼容契约。
- `docs/01_PRODUCT.md`：产品定位、核心功能需求、默认输出组合与产品终态。
- `docs/02_ARCHITECTURE.md`：逻辑架构、中间结构与版本语义、技术栈（路线 A 试行）与复核点。
- `docs/03_QUESTION_WORKFLOW.md`：提取配对、分级图文候选、三层科学选题、答案精简与题库设计。
- `docs/04_PRODUCTION.md`：Word/PDF/PPTX 排版交付（含双轨 DOCX 输出、A4/A3/8K 纸型与 `--only` 错题讲评）、手绘底图与回填、学生历史成绩分析。
- `docs/05_QUALITY_HUMAN.md`：轻量验收、异常人机协作与能力准入。
- `docs/06_EVOLUTION.md`：资产演进与零强制复盘原则。
- `docs/07_ECOSYSTEM.md`：外部开源生态与 V7.0 技术组件准入清单。
- `docs/08_SECURITY_DEPLOY.md`：数据域隔离、Office COM 护栏、打包分发与备份恢复。
- `docs/09_MIGRATION.md`：五个同级项目吸收矩阵（PhysicsVizLab 保持独立）与历史草案登记。
- `workflows/RECIPES.md`：5 个核心业务工作流配方。
- `plan/ROADMAP.md`、`plan/EXPERIMENTS.md`、`plan/PARALLEL.md`、`plan/tasks.json`（机器真源，38 项任务，含 `M1-14a` M1A 快轨验收、条件 PDF 接入与 M1 内部试用）与 `plan/TASKS.md`（由 `tools/render_tasks_md.py` 自动生成）。

## 自检命令（需 Python 3.9+ 与 Git）

计划检查须在 Git checkout 中运行，使用 Git 原生忽略规则解析（含嵌套与否定规则）；Git 缺失、超时或查询失败时拒绝放行。
```bash
python tools/check_plan.py
python tools/render_tasks_md.py --check
python -m unittest discover -s tests -v
```

> **当前状态**：本仓已完成 V7.0 规划基线与多轮审查纠偏（详见 `DECISIONS.md`），当前不实操；38 项产品任务模板仍全部 `pending`，模板状态不代表运行记录；已完成首轮 Wave 0 / Office 实验，但尚无业务生产代码。当前授权口径见 `START_HERE.md`（单一真源），裁决沿革见 `DECISIONS.md`，最新验证边界与证据见 `VALIDATION_REPORT.md`。现有 5 份活跃 Skill（暂缓占位已撤出并留存于 Git 历史 `02083c7`）为去冲突初稿，能力待实证后补深。

## 旧文档与当前阅读顺序
先读本文件与 `START_HERE.md`，再按任务读取当前 `docs/01`–`09`、`contracts/` 和 `plan/`；裁决冲突核对 `DECISIONS.md`。早期历史草案与已撤出占位 Skill 已从工作区移除并留存于 Git 历史 `02083c7`（登记见 [docs/09_MIGRATION.md](docs/09_MIGRATION.md)），不按历史草案执行。

> 当前工作模式：仅完善框架（D41）。此前 OLE 人工操作请求已撤回；设计可在候选与验证条件明确后完成，业务实操须待教师另行启动。
