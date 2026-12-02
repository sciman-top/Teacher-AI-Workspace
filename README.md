# Teacher AI Workspace V7.0 — 初中物理教师 AI 教学与办公效率套件

**2026-12-02 | 规划已按评审修订，待阶段 0 实证（尚无生产代码） | 代码许可：MIT**

## 项目定位
打造一套面向初中物理教师（Windows + MS Office 主力环境）的轻量化本地教学与办公效率套件：**以有限确定性内核、可替换三轨入口与开放资产包，打通“多源试题与答案 → 科学选题 / 已选卷直入 → 答案精简 → 学生卷 / 答案 / 自适应讲评课件 + 学生历史成绩分析”的可靠交付链**，并支持向校内同行分享、升级与个人资产长期沉淀。

## 七条核心前提（已确认）
1. **正文公式原生**：正式可编辑 DOCX/PPTX 的正文公式必须为 Office 原生公式（OMML，含正文 MathType OLE）；图片内部公式与标注暂缓。
2. **保存学生历史明细**：本地独立保存学生历史明细（绑定题目版本、考试版本、群体与时间），支持个体趋势与题目实测数据积累；默认不进分享包和联网 Agent 目录。
3. **可沉淀可分发**：积累、迁移、升级和便捷分发是正式产品目标（程序、资产包、个人数据分离）。
4. **学科网捷径与科学选题并存**：支持“学科网已选解析卷直接进入后半链”，同时支持多卷精选与长期题库科学选题。
5. **教师修改受保护**：`source / ai_draft / teacher_override` 三层分离，人工修改绑定内容版本，源内容变更时标“待复核”而不静默覆盖。
6. **实证驱动技术路线**：OLE 转原生公式、轻量公式链、Excel 原生图表均由限定实证决定，不预设自研重型解析器或提前替换 Pandoc。
7. **诚实交付状态**：正式成果必须达标，局部不满足则明确标为草稿/缺项，不静默标合格。

## 文档导航（单一真源）
- `AGENTS.md`：项目级最高执行规则（项目契约 2.0）。
- `START_HERE.md`：协调者与并行 Agent 执行启动指南。
- `DECISIONS.md`：关键裁决记录（D01–D27）与历史草案登记。
- `contracts/README.md`：双轨 IR、三层版本状态、学生历史与资产包兼容契约。
- `docs/01_PRODUCT.md`：产品定位、核心功能需求、默认输出组合与产品终态。
- `docs/02_ARCHITECTURE.md`：逻辑架构、中间结构与版本语义、技术栈（路线 A 试行）与复核点。
- `docs/03_QUESTION_WORKFLOW.md`：提取配对、分级图文候选、三层科学选题、答案精简与题库设计。
- `docs/04_PRODUCTION.md`：Word/PDF/PPTX 排版交付（含 A4/A3/8K 纸型与 `--only` 错题讲评）、手绘底图与回填、学生历史成绩分析。
- `docs/05_QUALITY_HUMAN.md`：轻量验收、异常人机协作与能力准入。
- `docs/06_EVOLUTION.md`：资产演进与零强制复盘原则。
- `docs/07_ECOSYSTEM.md`：外部开源生态与 V7.0 技术组件准入清单。
- `docs/08_SECURITY_DEPLOY.md`：数据域隔离、Office COM 护栏、打包分发与备份恢复。
- `docs/09_MIGRATION.md`：四个同级仓库吸收矩阵（PhysicsVizLab 独立）与历史草案登记。
- `workflows/RECIPES.md`：5 个核心业务工作流配方。
- `plan/ROADMAP.md`、`plan/EXPERIMENTS.md`、`plan/PARALLEL.md`、`plan/TASKS.md`、`plan/tasks.json`：分阶段路线图、实证协议与 37 项任务 DAG（含条件PDF接入与M1内部试用）。

## 自检命令（需 Python 3.9+）
```bash
python tools/check_plan.py
python -m unittest discover -s tests -v
```

> **当前状态**：本仓已完成 V7.0 规划基线与审查修复（含既有校验器与回归测试加固），37 项产品任务仍全部 `pending`，未进入 Wave 0 实证、Office 实验或业务编码。当前授权口径单一真源见 `START_HERE.md` 与 `DECISIONS.md`，最新验证边界与证据见 `VALIDATION_REPORT.md`。现有 6 份 Skill 为去冲突初稿，能力待实证后补深。

## 旧文档与当前阅读顺序
先读本文件与 `START_HERE.md`，再按任务读取当前 `docs/01`–`09`、`contracts/` 和 `plan/`；裁决冲突核对 `DECISIONS.md` 的后续修订。6 份历史草案保存在 `docs/archive/`，仅用于定向追溯，登记与维护边界见 [docs/09_MIGRATION.md](docs/09_MIGRATION.md)。不按历史草案执行，也不把索引排除当成数据隔离。
