# V7.0 实证实验与验收协议

原则：**先用真实样本摸清技术边界，再写正式代码；不预设省时百分比或工期；合成数据仅用于结构与离线逻辑验证，不能替代真实试卷与 MS Office 真机验收。**

## E0 真实样本解剖与正文 OLE → 原生 OMML（对应 M0-02、M0-03）
- **样本**：`classroom-answer-toolkit/习题/` 下 `2026广州中考.docx` 与 `2026广州中考（解析版）.docx`（后续追加教师提供的多源代表解析卷，如教研/校本卷、市/区模拟卷或题库网站解析卷）。
- **观测指标**：`m:oMath`、MathType OLE（`Equation.DSMT4`）、`v:group`、`w:txbxContent`、`w:drawing`、实验表格、WMF/EMF/SVG 与多图题占比；按已核实候选比较：①首选 **Word 内置公式转换器**（`Convert Equation to Office Math`，可整卷 `Apply to all equations`；`riched20.dll` 另导出 `ConvertEquationFrom*`，须实测已装 MathType 本机的入口、整卷批量成功率、不可转清单与程序化触发方式）；②本机 MathType 7.8 经 Convert Equations 转出 translator 文本（MathML/LaTeX）后接本机 `MML2OMML.XSL`/Pandoc（官方转换目标不含 OMML，仅作人工前置加速备选）；③开源 MTEF 解码器 `mtef-go`（Apache-2.0）、`mathtype_to_mathml`（MIT），均长期未维护，仅作对照；④LibreOffice 受限转换（MathType 3.1 规范限制，官方 bug 33590 仍开放）仅作对照；⑤受控重建。Microsoft Word VBA 对象模型不存在 `OLEFormat.ConvertToOMML`，不走无效 VBA 路线。
- **验收**：`M0-03` 须待 `M0-04` 验证 COM 防误杀护栏后再启动 Office；除 OLE 转换外，负责默认公式生成链的 Word/PPT 双端实证，在 `M0-07` 之前完成，即使 `M0-05` 跳过也不豁免。调用 Pandoc 默认启用 `--sandbox` 与超时，并核验二进制以 `embed_data_files` 编译且所有模板/输入均经命令行显式传参（避免 `--sandbox` 拦截隐式用户数据目录查找）；逐式核对正文公式语义、Word OMML 与 PowerPoint `mc:AlternateContent`（`Requires="a14"`）+ `<a14:m><m:oMath>` 真机渲染和桌面版双击进入原生公式编辑态（无修复弹窗），明确主备路线与需降级为草稿的边界，不预设自研 MTEF 解码器；各路线须同时产出公式块 `latex` 规范线性形式并逐式核对与原式等价（上下标、分式、根号、单位正体、矢量箭头），不等价或无法线性化时标 `semantic_ready=false` 进异常区。

## E1 MS Office COM 防误杀与并发护栏（对应 M0-04、M1-04）
- **场景**：使用可丢弃文稿模拟已打开、未保存、多文稿、弹窗与超时状态，记录会话归属及恢复入口；不以教师真实未保存工作作首次探针，单机串行执行 `.doc → .docx`（仅受信任来源）、Word 导 PDF、PPT 导 PDF。
- **验收**：禁用宏，并在打开 `.docx` 前静态扫描与拦截/剥离全部 `TargetMode="External"` 关系（含远程 `w:attachedTemplate`）、外部域（`INCLUDEPICTURE`/`INCLUDETEXT`/`DDE`/`DDEAUTO`/`LINK`）、链接型 `oleObject`（`Type="Link"`）及伪装宏/ActiveX 部件（`word/vbaProject.bin`、`word/activeX/`）；注意 Word `Options.UpdateLinksAtOpen` 属用户级持久选项，并发存在教师 Word 或异常中断时不得污染全局设置；旧 `.doc` 无法走 DOCX ZIP 预检，验证未获显式信任确认时被拒绝。告警抑制仅限任务拥有会话；不关闭或修改他人文稿，仅清理任务拥有对象。结论限定已覆盖场景，异常保留证据并停止，可跳过 PDF 先交付达标 DOCX/PPTX。Word/PPT 分别实测，Excel 若选 COM 路线由 M3 单独验证。

## E2 轻量公式链条件竞测（对应 M0-05，conditional）
- **启动前置**：Word/PPT 真机阶段必须等待 `M0-04=done` 并获实验授权；纯结构研究不绕过 Office 安全实证与串行要求。
- **样本**：`classroom-answer-toolkit/正式交付/广州物理中考参考答案/` 下 12 个年份答案 Markdown。
- **对照**：`temml`（MIT）+ `mathml2omml`（LGPL-3.0-or-later）vs `Pandoc 3`（GPL-2.0-or-later）。
- **验收**：逐公式核对物理单位、分式、上下标、根号与希腊字母；同时验证 **Word OMML** 与 **PowerPoint `<a14:m><m:oMath>`** 封装及 `FormulaOfficeMathValidator` 结构校验；明确 LGPL/GPL 分发义务（若分发 `mathml2omml` 须保持独立未混淆外部模块满足 LGPL-3.0 §4(d) 重链接要求，禁打入单文件 bundle/SEA）与最终包体差异，不预先决定替换 Pandoc。

## E3 文字型 PDF 坐标还原与 Excel 原生图表独立实证（对应 M0-06、M3-02）
- **PDF（M0-06）**：用真实文字型物理 PDF（含双栏/跨页）同时验证两项：① `pdfjs-dist` 文本顺序与坐标提取精度；② 无原生 `.node` 编译依赖（因 `pdfjs-dist` Node `page.render()` 默认依赖原生 `canvas`/`@napi-rs/canvas`）下的页面光栅渲染裁图路线，决定是否采用浏览器渲染或保留独立窄工具补位。
- **Excel 原生图表（M3-02）**：禁用 `exceljs` 模板读写往返，独立对照“**`excelize-wasm`（BSD-3-Clause，零原生 `.node`）** / 独立薄工具（如 Python `XlsxWriter`） / 保留完整 XLSX 定向改数据区 / 本机 Excel COM”，优先零 COM 方案，核对图表保留、引用范围更新与 MS Excel 打开可编辑性。

## E4 阶段 1–4 纵向与同行试用验收（对应 M1-14a、M1-14、M2-04、M3-04、M4-04）
- **M1-14a（阶段 1A 已选解析卷直入快轨）**：2–3 份真实已选解析卷经 CLI 快速跑通学生卷（OOXML 原位安全剥离）、精简答案与讲评 PPTX（原解析按需导 PDF），验证实验表格保真、WMF/EMF 代理图、原生公式与真机打开/放映，沉淀首批黄金样本并提前暴露卡点。
- **M1-14（阶段 1B 完整首链与三路对照）**：在 M1-14a 基础上用 3–5 份真实试卷完成全量交付与多卷精选/预览工作台验收，在同样本、同产物范围与许可边界下，对照现有手工整理/下载工作流、最佳可用且已授权的直接 Agent 路线与本项目工具链，记录宿主/模型或工具版本、质量失败与教师净人工时间（操作+审查+返工+主动等待）、漏图/公式违规（应为 0）、局部改题重渲染与 MS Office 打印放映结果，按 docs/05 提交一次准入裁决。补充负例：Office 成品外改后重做不得静默遗漏手改；AI 旧版本、跨任务、重复及缺项结果不得错误回写。
- **M2-04（长期题库）**：核验 SQLite 在线备份恢复、单字（“力”）/两字词（“浮力”）/物理符号连续匹配检索零假阳性、三类权限过滤与无 AI 规则兜底初稿。
- **M3-04（学生历史与成绩）**：先用合成成绩核对统计真值与跨考口径；真实学生数据接入前独立核查私密目录云同步状态与联网隔离边界。
- **M4-04（同行独立试用）**：1–2 位非开发者校内同行在干净普通办公机独立完成安装、启动、跑通一次完整交付、升级不覆盖与导入冲突预览，方可达稳定版门禁。

## 记录与停止标准
每次实证在 `runs/research/<ID>/` 输出 `report.md`（参考 `templates/task-report.md`）与 `metrics.json`（参考 `examples/metrics.json`），未知项填 `null` 严禁估造。触发“路线不可行 / 投入超限 / 现成方案已足够 / 质量底线受阻”时立即停止并提交替代方案。

## E5 生产接口与发行补充验收
- 默认公式链的Word/PPT双端验证是必需证据，E2轻量竞测可不做；M0-03/M1-06b记录主链证据。任何Office启动均先做可丢弃场景与会话归属预检，严格串行。
- PDF的M0-06只证明候选路线，M1-06c才承接产品接入；conditional前置被跳过不授权实施适配，启动仍须M0-06=done且路线采纳。
- M3-04合成真值覆盖重复导入、失败事务、重名冲突、改分、原始/订正观测、备份恢复与迁移失败；汇总保留版本、考试、日期、满分及有效人数，出私密域需白名单授权。
- M1-15内部试用明确仅M1能力。M4最终验收使用最终合并commit重新构建的发行物，记录哈希，覆盖升级、数据保留与恢复；旧构建不替代新版本证据。
