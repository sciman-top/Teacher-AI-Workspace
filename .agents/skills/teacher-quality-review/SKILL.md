---
name: teacher-quality-review
description: "对教学文档、题图、公式、课件或动画做低成本验收及异常升级。"
---
# teacher-quality-review

读取 docs/05_QUALITY_HUMAN.md 与任务专项规范。优先客观检查+实际渲染。必要时调用已准入visual-qa、PPT Master专项或Playwright等，不全量多模型。不以置信度判通过；列PASS/FAIL/UNCERTAIN/NA与证据。原图保真检查不要求理解整个电路。高风险语义不确定转教师；可逆明确修复默认一次，再复查。保留正常结果，未验证明确标记。

项目根目录按 AGENTS.md 确认。若宿主无法读取项目文件，明确请求获准的最小资料；不假定已安装候选工具。
