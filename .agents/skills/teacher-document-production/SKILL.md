---
name: teacher-document-production
description: "按初中物理规范生成学生卷、精简/原解析答案（DOCX+PDF）与四档自适应讲评 PPTX，支持手绘回填（V7.0 初稿）。"
---
# teacher-document-production

读取 `profiles/physics-personal.md`、`docs/04_PRODUCTION.md` 与 `templates/layouts.md`。
- 默认输出四件套：学生卷（DOCX+PDF）、精简版答案（DOCX+PDF）、原解析版答案（DOCX+PDF）、讲评课件（PPTX）；可在外置配置槽按需开关。
- 正文公式（含正文 OLE）必须为 Office 原生公式（OMML）；局部无法达标只交付明确标明缺项的草稿，不静默合格。
- Word 按外置纸型参数槽（A4/A3/8K 分别按实际尺寸定义）排版，`keepNext` 防撕裂，彩图黑白速印提示不静默转灰度；PPTX 采用参数化主题槽 + 自生成 OOXML（S/M/L/D 四档自适应，支持 `--only` 错题子集），不承诺任意外部动画母版。
- 作图题导出空白底图包供手绘回填，仅裁无关白边与等比缩放（不强制二值化漂白）；交付先入暂存区校验版本一致后再原子发布至 `01_交付物/`。旧课件保真局改由 `physics-ppt-toolkit` 独立承担，不在此处理。

项目根目录按 `AGENTS.md` 确认；本文件为 V7.0 去冲突初稿，具体内核 CLI 绑定待 `M1-13` 实证后补深，不假定工具已安装。
