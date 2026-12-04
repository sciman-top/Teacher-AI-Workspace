# 给 AI Agent 的执行启动指南（V7.0 基线）

## 维护者 / 新会话协调者开场指令（复制到新会话）
> 在 `D:\CODE\Teacher-AI-Workspace` 继续。先读 `AGENTS.md`、`START_HERE.md`、`README.md` 与 `VALIDATION_REPORT.md`，核对 `git status`、`git log` 及未提交差异（保留并行修改），再按需读 `DECISIONS.md`、`contracts/`、`plan/ROADMAP.md`、`plan/PARALLEL.md` 与 `plan/tasks.json`。先运行基线自检：`python -B tools/check_plan.py`、`python -B tools/render_tasks_md.py --check`、`python -B -m unittest discover -s tests -v`。D39 已落地产品/架构优化并完成首轮 M0 实证（`runs/research/M0-01`–`M0-05` 及 `M0-07` 预汇总），业务编码与自动 `git commit` 仍待教师在 `M0-07` 书面确认 Go/No-Go 后启动（获编码授权后由 `M1-00` 建 TS/Node 24 骨架并优先跑通 `M1A` 至 `M1-14a`）；不把文档或 M0 PASS 当产品完成。所有付费 API 默认关闭；`PhysicsVizLab` 独立，其他目录须按用户确认路径另行接手。

## 执行 Agent 指令（复制到各泳道并行 Agent）
> 读取 `AGENTS.md`、对应模块设计文档（按需查阅 `docs/01`–`09` 与 `contracts/README.md`）、自己的任务卡及前置证据。仅在独立 worktree 的经协调者核对的 `owned_paths` 内写入（包含独占报告目录与模块目录；`code_scope`仅为兼容摘要）；不得修改公共规范、其他泳道代码或 `package.json`（公共变更提补丁交整合者合并）。输出 `report.md`（参考 `templates/task-report.md`）与 `metrics.json`（参考 `examples/metrics.json`），不含敏感数据；测试未执行则明说。若缺样本、缺权限或路线不成立，立即停止并回报替代方案。

## 日常教学使用指令
> 在本项目上下文中处理我的任务。按需加载 `profiles/physics-personal.md`、对应 Skill（`.agents/skills/`，共 5 份活跃 Skill）与模板。优先使用已验证主路线及现有订阅。原件只读；正文公式必须为 Office 原生公式（含正文 OLE），无法可靠处理的局部集中列出并标草稿/缺项，人工修正后只重做受影响部分。交付完即结束，零强制复盘。

## 第一批候选任务（须符合当前授权，禁止自动启动实验）
- `M0-01`（Lane D / `windows`）：真实环境与宿主 `.agents/skills/` 发现盘点
- `M0-02`（Lane A / `none`）：`2026广州中考` 双版 DOCX 及多源代表卷只读结构解剖
- `M0-03`（Lane A / `office`，依赖 `M0-02` 与 `M0-04`）：正文 MathType OLE 转原生 OMML 路线实测
- `M0-04`（Lane C / `office`，须先于 `M0-03` 验证防误杀）：MS Office COM 防误杀与已开窗口并发护栏实测
- `M0-05`（Lane A / `office`，conditional，依赖 `M0-04`）：轻量公式链条件竞测（`KaTeX/temml` [MIT] + 本机 Office `MML2OMML.XSL` vs `Pandoc 3`，含 PPTX `a14:m`；已获 228/228 双端实证）
- `M0-06`（Lane A / `none`，conditional）：文字型 PDF 提取与坐标还原基线测试（`pdfjs-dist`）
- 全部必选 M0 完成后进入 `M0-07`（M0 实证汇总与技术路线冻结闸门），获教师编码授权后先执行 `M1-00`（TS/Node 24 工程脚手架），优先推进 `M1A` 已选解析卷直入快轨（至 `M1-14a`），再完成 `M1B` 完整阶段 1 闭环。

执行 `python tools/check_plan.py` 校验计划 DAG 与并行写集；执行 `python tools/render_tasks_md.py --check` 校验 `plan/TASKS.md` 与 `plan/tasks.json` 零漂移；执行 `python tools/check_plan.py --status <本地状态文件.json>` 查看当前依赖已满足的任务（仅作协调参考，不构成执行授权）。

## 当前授权与停止点（单一真源，2026-12-05，D39）
- **已完成与已授权范围**：规划文档、`plan/tasks.json`、根配置、活跃 Skill 边界、基线工具/测试审查优化，以及首轮 M0 实证批次（`M0-01`–`M0-05` 与 `M0-07` 预汇总报告已输出至本地忽略目录 `runs/research/`；沿革见 `DECISIONS.md` D39）。
- **待确认闸门与未授权项**：`M0-07` 最终路线冻结与 Wave 1+ 业务工程编码（`M1-00` 起）以及自动 `git commit` 均**待教师书面确认 Go/No-Go**；`plan/tasks.json` 模板内 `status` 维持 `pending`（运行状态以本地状态文件配合 `--status` 跟踪）。
- **使用前注意**：现有 5 份活跃 Skill 仍为初稿，`M1-13` 完成前不视为已可用产品入口（原占位 Skill `teacher-resource-workflow` 已撤出并留存于 Git 历史 `02083c7`）；旧 CLI 示例属于目标接口。派发前须核对任务卡的 `owned_paths`、`test_scope`、`integration_requests`、`launch_gate` 与 `stop_condition`。

## 历史资料读取与交接约定
旧讨论稿已从工作区移除并留存于 Git 历史 `02083c7`；需追溯特定依据时按 `docs/09_MIGRATION.md` 登记定向查看。`DECISIONS.md` 保留裁决沿革，不将已覆盖旧条目当成现行规格；当前任务数、依赖及状态以 `plan/tasks.json` 与获准运行状态为准。新会话交接建议一次只承接一个仓库与一个有界目标，附当前 HEAD 与精确未提交写集，不将旧会话讨论视为扩大授权。
