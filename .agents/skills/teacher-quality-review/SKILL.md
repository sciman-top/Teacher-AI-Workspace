---
name: teacher-quality-review
description: "对试卷、答案精简、原生公式与讲评课件做低成本确定性校验、真机渲染验收及异常升级（V7.0 初稿）。"
---
# teacher-quality-review

读取 `docs/05_QUALITY_HUMAN.md` 与任务专项契约。
- 优先低成本确定性检查（源哈希、OOXML 结构、正文 `m:oMath` 与多图归属一一核对、`physics-symbols.json` 正斜体规则、PPTX 防重叠与底板留白、可选 `FormulaOfficeMathValidator`）+ Windows MS Office 真机打开/打印/放映验证。
- 模型置信度、合成单测或自报 PASS 均不是生产通过证据；输出统一记为 `PASS / FAIL / UNCERTAIN / NA` 并附证据。
- 正文缺公式、漏图、错配答案或读图类科学不确定项不得自动放行；可逆明确修复默认最多自动修 1 次并复查，否则集中交教师裁决，保留正常部分不变。

项目根目录按 `AGENTS.md` 确认；本文件为 V7.0 去冲突初稿，具体检查脚本与回归集待实证后补深，不假定工具已安装。
