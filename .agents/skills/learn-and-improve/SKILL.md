---
name: learn-and-improve
description: "仅在教师给出明确长期偏好纠正、出现可复用重复失败模式或研发技术路线受阻需调整计划时使用；日常正常交付结束后严禁自动触发（零强制复盘，V7.0 初稿）。"
---
# learn-and-improve

读取 `docs/06_EVOLUTION.md`。
- 先交付当前成果；日常任务正常完成直接结束，**零强制复盘**，无明确长期价值不记录。
- 明确长期偏好更新 `profiles/`，单次推断记入 `learning/candidates.md`（E1），绝不把单题 `teacher_override` 自动泛化为全局规则；优先更新/合并/淘汰旧规则而非持续叠加。
- 原件、第三方未授权题目、**学生历史私密明细**与凭证一律禁止进入经验库、公开黄金样本或 Git 仓库。
- 重要资产改动须过最小相关回归（`python tools/check_plan.py`、`python tools/render_tasks_md.py --check`、`python -m unittest discover -s tests -v` 及黄金样本，黄金样本待 M1A 沉淀）并由整合者合并、Git 可回滚；禁止修改全局 Skill 或自建常驻进化平台。

项目根目录按 `AGENTS.md` 确认；本文件为 V7.0 去冲突初稿，待 `M1-13` 实证后补深，不假定工具已安装。
