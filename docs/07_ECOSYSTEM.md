# 07 生态复核与候选短名单

核查日期 2026-11-29。公开文档核实 ≠ 安装实测 ≠ 生产准入。以下只选择关键候选，不搬运第三方代码，不自动安装。实际任务记录具体commit/release、许可证及子目录/依赖许可、工具调用权限、联网/遥测行为、更新风险、真实输入输出。任何候选不合格可直接淘汰。

| 候选及来源 | 复用方向 | 边界/首测 |
|---|---|---|
| [TeacherDB](https://github.com/robbinpanda/TeacherDB) | 题库、识题、原卷审核、组卷 | 在线新功能不等同本地版；外部Agent导入、素材导出、授权及费用实测 |
| [ZhiTi](https://github.com/oostart/ZhiTi) | 框选、跨页、Word/PPT/原图ZIP | 人工修正与外部候选框交接；API依赖实测 |
| [ExamSplit AI](https://github.com/yizhaofeng1/pdf_processor) | PDF切题、跨页、几何裁剪 | PyMuPDF等依赖许可；扫描物理题效果未知 |
| [AI Math Question Bank](https://github.com/zyh364267040/ai-math-question-bank) | 异常审核、保守降级参考 | 前轮调查候选；复查当前版本，勿照搬治理架构 |
| [PPT Master](https://github.com/hugohe3/ppt-master) / [Visual Review](https://github.com/hugohe3/ppt-master/blob/main/skills/ppt-master/workflows/stages/visual-review.md) | 新PPT、模板、有限视觉审核 | 视觉流程针对生成SVG；原生PPTX保真另测，提示词预算非强制门禁 |
| [archibate visual-qa](https://github.com/archibate/agent-skills/tree/master/skills/visual-qa) | 实际渲染、局部证据、视觉审查 | 不替代功能/协议/性能测试 |
| [Anthropic Skills](https://github.com/anthropics/skills) | docx/pptx/pdf/xlsx；Skill Creator | 核对具体子目录及许可；Office预览渲染器差异；不全量装 |
| [Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | 有针对性地改进Skill | 按需小回归，非日常必经流程 |
| [OpenAI Skill evals](https://developers.openai.com/blog/eval-skills) | 对比有/无Skill及真实成果 | 仅方法参考，不建评测平台 |
| [Codex 项目Skill](https://developers.openai.com/api/reference/cli) / [Antigravity Skills](https://antigravity.google/docs/skills) | 项目级技能源 | 实测宿主版本及项目隔离；不默认全局安装 |
| [PDF.js](https://github.com/mozilla/pdf.js) | PDF渲染、坐标基础 | 必须实测旋转/CropBox/缩放和高清导出 |
| [Open XML SDK](https://learn.microsoft.com/en-us/office/open-xml/word/how-to-validate-a-word-processing-document) | Office结构验证 | 不证明布局、科学性、实际放映 |
| [python-pptx](https://python-pptx.readthedocs.io/en/latest/) / [python-docx](https://github.com/python-openxml/python-docx) / [docxtpl](https://docxtpl.readthedocs.io/) | 限域原生编辑、模板填充 | 不保证任意动画、浮动图/OLE保真 |
| [SQLite FTS5](https://www.sqlite.org/fts5.html) | 小型全文索引 | 中文两字词、分词及trigram需实测；无必要不建索引 |
| [Playwright](https://playwright.dev/python/docs/screenshots) | HTML实际运行、交互截图 | 功能断言与视觉检查分离；真实触屏另测 |
| [ShareX](https://github.com/ShareX/ShareX) / [PDF Arranger](https://github.com/pdfarranger/pdfarranger) | 零星补图、裁切 | 禁用自动上传；非完整审校流程 |
| [Label Studio](https://github.com/HumanSignal/label-studio) / [CVAT](https://github.com/cvat-ai/cvat) | 预标注人工修正设计参考 | 部署可能过重；不引入完整标注系统 |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) / [MinerU](https://github.com/opendatalab/MinerU) / [Docling](https://github.com/docling-project/docling) | 扫描及文档解析 | 以前轮候选为主；只在性能/许可/保真验证后采用 |
| [腾讯切题](https://cloud.tencent.com/document/product/866/115930) / [阿里教育切题](https://help.aliyun.com/zh/model-studio/api-edututor-2025-07-07-cutquestions) | 专用API对照 | 默认关闭；价格、地区、数据授权、额度另核实 |
| [OR-Tools](https://developers.google.com/optimization) | 极复杂硬约束可行组合 | AI仍决定教学价值；不提前集成 |
| [RapidFuzz](https://github.com/rapidfuzz/RapidFuzz) / [OpenRefine](https://github.com/OpenRefine/OpenRefine) | 本地匹配及清洗 | 模糊姓名仅候选，不自动写成绩 |
| [LosslessCut](https://github.com/mifi/lossless-cut) / [FFmpeg](https://ffmpeg.org/) | 媒体 | 授权素材、避免重复造轮子 |
| [Agent Skills spec](https://agentskills.io/specification) | SKILL.md开放格式 | 宿主能力差异仍需实测 |

**本轮重新核查重点**：TeacherDB、ZhiTi、ExamSplit、PPT Master Visual Review、archibate visual-qa、Anthropic Skills/Skill Creator、Codex/Antigravity项目级、PDF.js、Open XML SDK、python-pptx、SQLite FTS5、Playwright。其余为前轮候选或官方入口，未逐个重新安装/许可审计；证据需在任务中补齐。WorkBuddy专项报告提供公开能力证据，但未证明内置精确切题引擎或调用腾讯专用API。只走公开受支持路径。
