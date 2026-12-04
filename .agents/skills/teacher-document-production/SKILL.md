---
name: teacher-document-production
description: "仅在需要生成或局部重渲染初中物理学生卷、精简/原解析答案（DOCX+PDF）、四档自适应讲评 PPTX（含 --only 错题子集）或处理作图题空白底图与手绘答案回填时使用；不用于旧课件保真局改（归 physics-ppt-toolkit）或物理交互动画（归 PhysicsVizLab）（V7.0 初稿）。"
---
# teacher-document-production

读取 `profiles/physics-personal.md`、`docs/04_PRODUCTION.md` 与 `templates/layouts.md`。
- 默认输出：学生卷（DOCX+PDF）、精简版答案（DOCX+PDF）、讲评课件（PPTX），原解析版在多卷重组时派生、在单解析卷直入时默认保留原件/OLE 转换副本并按需导 PDF；可在外置配置槽按需开关。
- 双轨 Word 排版：R01 已选解析卷学生卷优先 OOXML 原位安全剥离解析（含 Run 级彩色/下划线/表格填答清零留空）以保留实验表格与原图；R02/R03 重组卷走预制母版 + OOXML 片段搬运（按外置 A4/A3/8K 纸型参数槽），`keepNext` 防撕裂，彩图黑白速印提示不静默转灰度。
- 正文公式（含正文 OLE）必须为 Office 原生公式（OMML），按 `contracts/README.md` 遵循单向分轨契约（源 OMML 透传、生成/手改公式由 `latex` 经 `KaTeX/temml + 本机 MML2OMML.XSL` 单向生成并绑定哈希，禁止人工仅改 OMML 绕过 `latex` 批准）；局部无法达标只交付明确标明缺项的草稿，不静默合格。
- PPTX 采用参数化主题槽 + 自生成 OOXML（S/M/L/D 四档自适应、盒模型保守权重估算公式高度、支持先题干+图再点击出精简答案的分步呈现与 `--only` 错题子集得分率角标），不承诺任意外部动画母版。
- 作图题导出空白底图包供手绘回填（WMF/EMF 经兼容 `powershell.exe 5.1` 的 GDI+ 按 `MetafileHeader` 重绘 300 DPI PNG），仅裁无关白边与等比缩放（不强制二值化漂白）；交付先入暂存区校验版本一致与成品外改冲突（外改默认温和保留手工版、新版落新版本目录）后再发布至 `output/01_交付物/`。

项目根目录按 `AGENTS.md` 确认；本文件为 V7.0 去冲突初稿，具体内核 CLI 绑定待 `M1-13` 实证后补深，不假定工具已安装。
