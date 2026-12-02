# Teacher AI Workspace V6.0 — Agent-first / Evolution-first

**2026-11-29 | 可执行研发引导包，不是已完成的软件**

目标：用现有 Agent 的订阅和能力完成教学工作，持续积累教师个人专业资产；只补充高频、影响严重且低成本可解决的缺陷。优先本人（初中物理、Windows、Office/WPS），后续才以真实试用扩展至其他教师。与 ClassroomTools / ClassroomToolkit 通过 PPTX、HTML、媒体等成果交接，不重复开发课堂控制。

## 从这里开始
1. 阅读 `AGENTS.md` 和 `START_HERE.md`；按需查阅 `docs/`，不把整个仓库塞入模型上下文。
2. 阅读 `plan/ROADMAP.md` 和 `plan/TASKS.md`；`plan/tasks.json` 是任务依赖的唯一机器可读源。执行 `python tools/check_plan.py` 与 `python -m unittest discover -s tests -v`（Python 3.11+，标准库）。
3. 首轮只启动 M0/M1 的准备与实测；不提前开发全部候选功能。每个任务有独立交付目录 `runs/research/<ID>/`（本地忽略，不提交真实材料）。仅提交脱敏证据摘要。
4. 使用 `.agents/skills/` 的项目级原创 Skill 初稿；第三方工具仅记录候选，不自动安装、不含密钥；先验证许可证、版本、联网行为及宿主支持。
5. 实战使用时，将待处理公开或获准非敏感文件放在单独工作目录。原始学生数据、未公开试卷、账号密钥不可进入联网 Agent 工作区。

## 文档导航
- `docs/01_PRODUCT.md`：产品、需求、业务矩阵、边界。
- `docs/02_ARCHITECTURE.md`：终态、技术栈、宿主、集成与成本。
- `docs/03_QUESTION_WORKFLOW.md`：文档清洗、切题、审校、题库、AI 组卷。
- `docs/04_PRODUCTION.md`：Word/PPT、教研、动画、资源及媒体等。
- `docs/05_QUALITY_HUMAN.md`：轻量验收、异常协作、试用与安全门禁。
- `docs/06_EVOLUTION.md`：持续演进核心、变更权限、经验去重与淘汰。
- `docs/07_ECOSYSTEM.md`：证据及工具准入矩阵。
- `docs/08_SECURITY_DEPLOY.md`：离线学生数据、Windows/Office、部署。
- `docs/09_MIGRATION.md`：旧版审计与迁移，保留/取消/暂缓。
- `plan/`：路线图、独立任务卡、实验协议、并行交接和验收。
- `workflows/RECIPES.md`：8个可直接交给Agent的业务配方。
- `contracts/` 与 `examples/`：最小文件交接约定与合成样例（不是通用 IR）。
- `profiles/`、`templates/`、`.agents/skills/`：可直接开始使用的规范及工作流初稿。
- `tools/`、`tests/`：可运行的资料包检查及最小交接验证，不是生产引擎。
- `VALIDATION_REPORT.md`：本次真实执行范围。

状态：所有生产路线尚未获准；真实 Windows、Office/WPS、第三方 Agent、真实试卷实测为后续任务。初始模板是版式规格而非已验收的原生 Office 模板；原生模板优先从本人满意的成果提炼。
