# 给 AI Agent 的执行启动指南（V7.0 基线）

## 维护者开场指令（复制到协调者 Agent）
> 你是本项目协调者。读取 `AGENTS.md`、`README.md`、`DECISIONS.md`、`plan/ROADMAP.md`、`plan/PARALLEL.md`、`plan/tasks.json`，运行基线自检（`python tools/check_plan.py`、`python tools/render_tasks_md.py --check` 与 `python -m unittest discover -s tests -v`）。不要按已归档的旧 V6.0 草案大规模编码。先按资源锁与波次派发获授权的 M0 实证任务，经 `M0-07` 汇总裁决且获教师明确编码授权后，再由 `M1-00` 建立统一 TS/Node 24 工程骨架并按互斥 `code_scope` 展开并行开发（优先跑通 `M1A` 已选解析卷直入快轨并通过 `M1-14a` 验收）。每个任务只读所需文档，输出真实证据、失败项、降级与未验证边界；所有付费 API 默认关闭。

## 执行 Agent 指令（复制到各泳道并行 Agent）
> 读取 `AGENTS.md`、对应模块设计文档（按需查阅 `docs/01`–`09` 与 `contracts/README.md`）、自己的任务卡及前置证据。仅在独立 worktree 的经协调者核对的 `owned_paths` 内写入（包含独占报告目录与模块目录；`code_scope`仅为兼容摘要）；不得修改公共规范、其他泳道代码或 `package.json`（公共变更提补丁交整合者合并）。输出 `report.md`（参考 `templates/task-report.md`）与 `metrics.json`（参考 `examples/metrics.json`），不含敏感数据；测试未执行则明说。若缺样本、缺权限或路线不成立，立即停止并回报替代方案。

## 日常教学使用指令
> 在本项目上下文中处理我的任务。按需加载 `profiles/physics-personal.md`、对应 Skill（`.agents/skills/`，共 5 份活跃 Skill）与模板。优先使用已验证主路线及现有订阅。原件只读；正文公式必须为 Office 原生公式（含正文 OLE），无法可靠处理的局部集中列出并标草稿/缺项，人工修正后只重做受影响部分。交付完即结束，零强制复盘。

## 第一批候选任务（须符合当前授权，禁止自动启动实验）
- `M0-01`（Lane D / `windows`）：真实环境与宿主 `.agents/skills/` 发现盘点
- `M0-02`（Lane A / `none`）：`2026广州中考` 双版 DOCX 及多源代表卷只读结构解剖
- `M0-03`（Lane A / `office`，依赖 `M0-02` 与 `M0-04`）：正文 MathType OLE 转原生 OMML 路线实测
- `M0-04`（Lane C / `office`，须先于 `M0-03` 验证防误杀）：MS Office COM 防误杀与已开窗口并发护栏实测
- `M0-05`（Lane A / `office`，conditional，依赖 `M0-04`）：轻量公式链条件竞测（`temml` [MIT] + `mathml2omml` [LGPL-3.0-or-later] vs Pandoc 3，含 PPTX `a14:m`）
- `M0-06`（Lane A / `none`，conditional）：文字型 PDF 提取与坐标还原基线测试（`pdfjs-dist`）
- 全部必选 M0 完成后进入 `M0-07`（M0 实证汇总与技术路线冻结闸门），获教师编码授权后先执行 `M1-00`（TS/Node 24 工程脚手架），优先推进 `M1A` 已选解析卷直入快轨（至 `M1-14a`），再完成 `M1B` 完整阶段 1 闭环。

执行 `python tools/check_plan.py` 校验计划 DAG 与并行写集；执行 `python tools/render_tasks_md.py --check` 校验 `plan/TASKS.md` 与 `plan/tasks.json` 零漂移；执行 `python tools/check_plan.py --status <本地状态文件.json>` 查看当前依赖已满足的任务（仅作协调参考，不构成执行授权）。

## 当前授权与停止点（单一真源，2026-12-03）
- **已授权范围**：规划文档、`plan/tasks.json`、根配置、活跃 Skill 正负触发边界优化与既有基线工具/测试（`tools/`、`tests/`）的审查修复优化与基线自检，含为核实事实而安装/更新开源免费工具（D32，截至 D32 未使用）；沿革见 `DECISIONS.md` D20–D32。
- **明确未授权**：38 项产品任务（全部保持 `pending`）、Wave 0 实证、Office COM 真机实验、业务工程编码及自动 `git commit` 均**尚未授权**；任务就绪仅作协调参考，不构成执行授权。后续实验可按明确输入、输出、允许的 Office 操作和恢复边界成组授权，无需机械逐项重复询问。
- **使用前注意**：现有 5 份活跃 Skill 仍为初稿，`M1-13` 完成前不视为已可用产品入口（暂缓占位 Skill `teacher-resource-workflow` 已归档至 `docs/archive/skills/`）；旧 CLI 示例属于目标接口。派发前须核对任务卡的 `owned_paths`、`test_scope`、`integration_requests`、`launch_gate` 与 `stop_condition`。

## 历史资料读取
旧讨论稿已归档至 `docs/archive`，默认不加载；需追溯特定依据时按 `docs/09_MIGRATION.md` 登记定向读取。`DECISIONS.md` 保留裁决沿革，不将 D19 旧计数与纸型当成现行规格；当前任务数、依赖及状态以 `plan/tasks.json` 与获准运行状态为准。索引忽略规则仅按宿主能力生效，不保证任何 Agent 无法读取文件。
