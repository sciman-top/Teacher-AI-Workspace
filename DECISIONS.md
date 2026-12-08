# 关键产品与技术裁决记录

本文件只记录“为何如此选择”的裁决、生效边界与回滚入口；详细需求、架构、数据模型与验收规则分别落在 `docs/01`–`09` 与 `plan/`。

## 2026-11-29 初始基线（V6.0）
- **D01**：Agent-first，项目级 Skills 单一源（`.agents/skills/`），现有订阅优先；不建统一付费模型网关。
- **D02**：人机协作净效率优先；异常驱动、零强制复盘，高风险（正式考试/重要成绩）保留教师审核。
- **D03**：个人规范与原生有限模板优先；不自建通用排版、物理绘图、智能切题、视觉 QA 或工作流引擎。
- **D04**：外部工具与 Agent 直接能力先竞测，只有明确缺口才做薄适配或有限自研。
- **D05**：Evolution Core 是资产演进流程而非独立软件，依赖 Git 可回滚。
- **D06**：学生原始数据离线独立，不声称物理气隙。
- **D07**：付费 API 默认关闭；不逆向订阅凭证。

## 2026-12-02 综合讨论与多轮评审裁决（V7.0 基线）
- **D08（聚焦范围与代码许可）**：聚焦初中物理教学核心闭环（组卷、答案精简、双介质交付、成绩与学生历史分析），不含其他学段/学科/班主任/德育。本项目自有代码采用 **MIT** 许可；第三方依赖与题目传播权限分别核对。
- **D09（正文公式红线）**：正式可编辑 Office 成果（DOCX/PPTX）中的**正文公式必须为 Office 原生公式（OMML）**，包含正文中的 MathType OLE 对象，不得借“图片内公式暂缓”绕过；原题图与手绘图内部标注暂不拆改。无法可靠转换的局部只允许作为**标明缺项的草稿/原貌图**交付，不静默标合格。
- **D10（核心入口与答案三形态）**[部分已由 D31 覆盖：来源已泛化为任意合规解析卷，不限学科网；R01 单解析卷原解析版默认保留原件/OLE 副本并按需导 PDF]：保留三种组卷/生产入口——长期题库组卷、指定文件夹组卷、以及**学科网已选解析卷直接进入后半链**。答案保留三形态：**原解析版**（原样留存）、**精简版**（AI 基于原解析按 `classroom-answer-toolkit` 风格压缩，为教师打印答案与课件默认来源）、**新写版**（按需且必须核实）。一次组卷默认输出：学生卷（DOCX+PDF）、精简版答案（DOCX+PDF）、原解析版答案（DOCX+PDF）、讲评课件（PPTX）。
- **D11（三轨入口与 Skill 数量）**[部分已由 D31 覆盖：活跃 Skill 已收口为 5 份，原第 6 份占位 Skill 已归档]：本地 Agent 直连、剪贴板接力（配单页最小预览）做成同内核一等公民，另加无 AI 规则兜底。不新增 Skill，维持现有 6 个（`.agents/skills/`），答案精简作为 `teacher-exam-assembly` 内部环节。
- **D12（主技术栈试行与实证复核）**：暂以 **TypeScript / Node.js 24 ESM 统一内核 + SQLite（题库阶段）+ 现有 Pandoc 链 + 薄 Office COM 桥** 试行，但不强求所有 Office/PDF/Excel 图表处理都用 JS。以下三项由阶段 0/1 限定实证裁决，不预先定死：① 正文 MathType OLE 转原生 OMML 路线（不预设自研 MTEF）；② 轻量公式链（如 `temml` [MIT] + `mathml2omml` [LGPL-3.0-or-later]）是否替代 Pandoc；③ Excel 原生图表实现方式（不采用 `exceljs` 模板读写往返）。
- **D13（中间结构与内容版本语义）**：采用“语义内容块 + 源包/源区域引用”混合中间结构；每题区分 `source / ai_draft / teacher_override` 三层，`teacher_override` 绑定来源版本，源内容变更时保留但标为“待复核”并使旧批准失效。共享材料题组作为原子单位；交付包先暂存校验再整体发布。
- **D14（学生历史数据与安全边界）**：**保存学生历史明细**（关联学生稳定标识、考试版本、满分、小题分、缺考与订正），支持个体趋势、跨考比较与题目实测难度积累。学生历史数据与教学资产彻底分目录，默认避开云盘同步目录（如 OneDrive 同步的 `文档\`），不进分享包和联网 Agent 工作目录。企业级 OS/网络隔离验证工程推迟至真实学生数据接入前执行，不阻塞主线。
- **D15（分发与长期资产）**[分发主形态已由 D31.5/D33 覆盖：校内首选极简核心便携目录，对外优先 MSIX/MSI 或代码签名安装器]：面向其他教师的积累、迁移、升级与便捷分发是正式产品目标。采用“**一个程序 + 独立资产包 + 独立用户数据目录**”架构（升级不覆盖个人积累，支持导出筛选、导入冲突预览与备份恢复验证）；分发以资产包先行、用户态安装器为主、便携包为辅。
- **D16（四个同级项目吸收边界与 PhysicsVizLab 独立）**：四个同级仓均**不整仓合并**——`classroom-answer-toolkit` 窄组件修补后复用（须先修 WMF/EMF 静默丢图、多图 `figures[0]` 截断、COM `Quit()`）；`physics-ppt-toolkit` 保持独立负责旧课件局改，仅抽符号表/COM 防误杀范式/可选校验器；`k12-question-graph` 仅吸领域模型、Schema 与核对后的研究元数据（排除 `c003` 脏题干，吸收绑定文件版本）；`ai-content-delivery-studio` 仅借鉴批准失效与暂存发布机制。**`PhysicsVizLab` 保持完全独立，不吸收、不挂接。**
- **D17（讲评 PPT 首期策略）**：摒弃固定“一题一页”，采用 S/M/L/D 四档自适应策略作为首测原型；首期走**参数化主题槽 + 自生成 OOXML**（已核实 `export-lesson-pptx.mjs` 不支持外部母版），不承诺任意外部动画母版。
- **D18（历史草案登记与基线回滚）**[工作区归档目录已由 D36 移除，原文永久留存于 Git tag `archive-docs-2026-12` / commit `02083c7`]：2026-12-02 已执行 `git init` 并提交 V6.0 原始基线（回滚点见首个 commit `b0d7472`）。6 份历史讨论与评审草案已统一归档至 `docs/archive/`（保留原件不删，避免并行 AI 误读污染上下文，详见 `docs/09_MIGRATION.md`），现行真源统一为 `docs/01`–`09`、`contracts/README.md`、`DECISIONS.md` 与 `plan/`。
- **D19（全仓基线对齐与多 AI 并行硬约束加固）**[历史计数与纸型口径已由 D20–D21/D31 覆盖：现为 38 项，A3 与 8 开分别按实际尺寸定义]：2026-12-02 同步收口遗留旧 V6.0 活跃文档（`AGENTS.md`、`START_HERE.md`、`docs/05`、`docs/07`、`workflows/RECIPES.md`、`plan/EXPERIMENTS.md`、`contracts/README.md`），消除跨文档口径冲突；并行 DAG 扩充为 **35 项（Wave 0–7）**：新增 `M0-07`（M0 实证汇总裁决闸门）与 `M1-00`（TS/Node 24 工程脚手架），拆分 `M1-06a`（纯逻辑配对拆题）/`M1-06b`（`office` OLE 接入）以解除并行瓶颈，补齐漏依赖与互斥 `code_scope`，升级 `tools/check_plan.py` 校验 `wave` 单调性、`code_scope` 并行互斥性与 `blocked` 阻断规则（`required` 前置仅 `done` 放行）。同步纳入 3 项一线教学刚需：`A4_single | A3_double` 8K 纸型槽、`work/drawing-templates/` 空白底图包、`--only` 错题子集讲评 PPT。

## 2026-12-02 评审修订（规划授权，不启动编码）
- **D20（授权与可派发边界）**：用户授权修复优化规划，仍禁止进入执行编码；本轮写集限现有文档与plan/tasks.json，复用已有检查，不改tools/tests/业务代码，不启动M0/Office实验。编码任务均经M0-07与M1-00；M3 Schema不再提前绕过底座。任务共37项，新增PDF条件接入M1-06c与M1内部试用M1-15。
- **D21（科学完整性）**：疑似重复仅分组，不以去标点文本自动合并；题组依赖完整性不限制物理分页；A3与8开分别按实际尺寸定义。正文缺公式/关键图的题不自动科学确认；原件只读，派生原解析允许等价公式转换。
- **D22（历史与分发完整性）**：实测数据存为绑定题目版本、考试、日期、群体、满分与口径的观测；历史导入幂等、审计、私密备份恢复及失败迁移有实现与验收归属。聚合出口需运行时白名单与用途授权，不因无姓名就声明匿名。最终发行绑定最终合并commit重建及包哈希。
- **D23（并行与实验安全）**[校验器能力已由 D27–D29 覆盖：`tools/check_plan.py` 现已静态校验 `owned_paths`/`test_scope` 全路径互斥与 Git 忽略规则]：任务卡补齐拥有文件、测试范围、公共接入请求、资源阶段和停止点；旧校验器仅检查既有字段，不执行新字段、不保证实际写集或锁。COM先用可丢弃文稿，不以真实未保存工作首测；默认公式链双端验收必需，轻量竞测可选。PDF实验与生产接入分开，未验收前明确不支持。后续以当前裁决为准，D19的35项计数及“A3即8开”表述仅属修订前历史。

## 2026-12-02 深度审查修复
- **D24（本轮授权）**：本轮审查修复授权补充（2026-12-02）：用户已授权落实本次审查的4项契约修复和2项补强，包含check_handoff.py精确整数类型修复及回归测试；旧“仅文档、不改tools/tests”的限制对这批修复不再适用。此授权不自动启动37项产品任务、M0/Office实验或产品工程实现，既定实证与编码闸门保留。
- **D25（批准与安全边界）**：批准及QA证据绑定当前生效题干/答案/关键图内容版本与哈希；科学内容变化失效，未生效草稿及纯版式变化不误失效。本地HTTP请求/目录边界与Office外部链接阻断的规范真源见docs/08，任务卡承接负向验收。
- **D26（证据与界面归属）**：默认公式链双端证据由M0-03在M0-07前提交；M2/M3/迁移模块通过integration_requests交整合者接入最小界面，验收含无需终端的常用路径。交接version与rotation只接受指定整数，拒绝布尔与浮点值。
- **D27（第二轮深度审查修复与工具/护栏加固，2026-12-02）**：用户授权按审查建议一次性落实现有文档、任务卡、根忽略/行尾配置与 `tools/`/`tests/` 校验器加固（不启动 37 项产品任务、M0/Office 实验或业务编码，提交仍待教师确认）：① `M4-01` 源码写集由被 `.gitignore` 忽略的 `dist/asset-pack/` 迁至 `src/asset-pack/`；② 修正 Office 外部链接护栏——DOCX 打开前静态剥离/拒收 `TargetMode="External"` 关系与可疑外部域，明确 `Options.UpdateLinksAtOpen` 为用户级持久选项须防并发/崩溃外溢，旧 `.doc` 须经显式信任来源门禁，Pandoc 调用默认 `--sandbox`；③ `check_plan.py` 修正 `conditional` 链式前置（`M0-06=skipped` 不再误放行 `M1-06c`），并纳入 `owned_paths`/`test_scope` 大小写不敏感互斥、盘符拦截与 `.gitignore` 冲突检查；④ `check_handoff.py` 兼容 Python 3.9+ 与 UTF-8 BOM/非 UTF-8 控制台并补齐输入守卫；⑤ 清理 5 张任务卡矛盾与重复授权段，补充 `pdfjs-dist` Node 渲染依赖与 FTS5 `trigram` 短词简化口径，新增 `.gitattributes` 与双向对齐忽略规则。
- **D28（第三轮深度审查修复与官方规范对齐，2026-12-03）**：用户授权按推荐批一次性落地规划、安全护栏、忽略规则与基线工具/测试修复（仍不启动 37 项产品任务、M0/Office 实验或业务编码，提交待教师确认）：① 修复 `tools/check_plan.py` PEP 604 语法违背 Python 3.9+ 声明的隐患（`check_plan.py`/`check_handoff.py` 补 `from __future__ import annotations`），封堵无尾斜杠目录重叠、首尾空白/通配目录（`.tmp*/`）及 `check_handoff.py` `"."`/目录路径/悬空或错配哈希绕过；② 补齐 DAG 4 处漏边（`M0-04→M0-03`、`M0-05/M0-06→M0-07`、`M1-06c→M1-14`、`M4-01→M4-02`），使 `check_plan.py` 的 `CONDITIONAL_PASS` 门控真实生效；③ 补强安全护栏：DOCX 静态预检增补 `DDE`/`DDEAUTO`/`LINK` 域、链接型 `oleObject` 与伪装 `vbaProject.bin`/`activeX/`，Excel 导入导出补 OWASP 公式注入防线（读写对称保护物理负值），本地 HTTP 增补 `127.0.0.1` 单栈+随机端口、`Sec-Fetch-Site` 与严格 CSP/XSS 防线，学生私密目录补 Windows 三层云同步检测（含 `CfGetSyncRootInfoByPath`）；④ 对齐官方与许可约束：明确 Pandoc `--sandbox` 对 `docx` 须 `embed_data_files` 与显式传参、Node 24 原生 TS `erasableSyntaxOnly` + `tsc --noEmit`、Word VBA 无 `OLEFormat.ConvertToOMML`、`mathml2omml` LGPL-3.0 禁止单文件静态打包及 `M1-13` Agent Skills 触发与渐进披露规范；⑤ 补齐 `.gitignore` 与 `.antigravityignore` 剩余双向差异并扩展 `tests/test_bootstrap.py` 回归覆盖。

## 2026-12-03 第四轮审查修复
- **D29（本轮授权与修复边界）**：用户授权连续完成本轮审查建议：补齐 `M0-04→M0-05` 安全实证前置；计划校验改用 Git 原生批量解析忽略规则（保留 `runs/` 报告例外，Git 缺失/失败不放行）；拒绝 Windows 路径段尾点/空格与控制字符，阻止别名绕过写集互斥；状态输入仅 `None` 视为空对象，错误类型拒绝；云同步检测收紧为 Cloud Files 覆盖边界与三态结果，未知不得自动准入真实数据。改动限现有工具、测试、计划与文档，不启动 37 项产品任务、M0/Office 实验或业务编码，不自动提交；回滚按本轮精确差异，不覆盖既有提交。

## 2026-12-03 产品与终态评估补强
- **D30（设计评估与最小补强）**：本轮产品/需求/架构评估保留 D08–D17 主线与质量底线。补齐首期契约：Office 成品外改先检测保留并提示回填/另存，不承诺通用反向合并；直连与剪贴板共用版本化 AI 请求/返回、幂等及冲突拒收；M1 即检查外部 AI 权限，不等题库阶段；长转换隔离 HTTP 主循环并提供状态/取消；M1-14 承接手工/最佳可用已授权直接 Agent/本项目三路对照与准入裁决。变更仅限现有规范、任务卡与证据记录，不新增任务/依赖，不启动 M0、Office 或业务编码，不自动提交。保留此前未提交修改；回滚仅本轮精确差异。文档及社区资料核查不代表安装、运行、质量或生产验收，当前不能宣称最优。

## 2026-12-03 架构、范围与分发终态优化（D31）
- **D31（来源泛化、M1A/M1B 切分、技术补全与治理减负）**[第 4 点 OLE 错包名与第 5 点“官方已签名 Pandoc”/免拦截表述已由 D32–D33 纠偏；第 5 点归档路径 `docs/archive/` 已随 D36 移除]：用户确认资料来源不限于学科网，并授权落实本轮产品/架构/终态优化收口至规划基线（仍不启动产品任务、M0/Office 实验、业务编码或自动 `git commit`）：
  1. **资料来源泛化（覆盖 D10 狭义表述）**：捷径入口统一定位为“**已选解析卷直入后半链**”，适用于任意合规来源（教研/校本卷、市/区模拟卷、个人整理卷及题库网站下载卷等，学科网仅作常见第三方示例），对照基线改为“现有手工整理/下载工作流”。
  2. **阶段 1 切分为 M1A/M1B 与 M3 解耦发行门禁**：新增 `M1-14a`（阶段 1A 快轨纵向验收，总任务 38 项），仅依赖 `M1-08`/`M1-09`（含 `M1-07`/`M1-10`），先用真实已选解析卷经 CLI 实战产出并沉淀首批黄金样本，不被多卷精选（`M1-11`）、Web 工作台（`M1-12`）或 PDF 接入（`M1-06c`）阻塞；`M1-14` 承接阶段 1B 完整验收与三路对照。将 M3（学生历史与成绩分析）解耦为独立可选私密模块，`M4-02` 首个教学核心发行版不再硬等 `M3-04`。
  3. **双轨 DOCX 保真输出与四件套减负**：R01 已选解析卷学生卷优先走 **OOXML 原位安全剥离解析**（保留复杂物理实验表格、原生公式与原图），单解析卷输入时原解析版默认归档原件/OLE 转换后副本按需导 PDF，不强行全量重建；R02/R03 重组学生卷优先 **OOXML 片段搬运**或评估成熟库 `docx`（MIT），避免将简单答案 `fflate` 拼装器硬扩成复杂试卷排版引擎；PPTX 四档分页采用盒模型保守权重估算（分式/根号行加权+15–20%余量）与至多 1 次异常降档拆页。
  4. **补齐跨端图像、OLE、图表与运行时候选**：① 解决 WMF/EMF 在浏览器、多模态 AI 与纯 JS 库无法渲染的断层——保留原始 WMF/EMF 供 Word/PPT 嵌入，同时在 Windows 端通过内置 PowerShell/.NET `System.Drawing`（GDI+，零第三方依赖）生成 300 DPI PNG 代理图供 Web 预览、AI 分级图文候选与作图空白底图，并优先以同一内置方案评估 `M1-10` 白边裁切/缩放/彩图检测（纯 JS 备选 `jimp` [MIT]）；② `M0-03` 补充 Python 开源 MTEF 解析器（如 `mathtypejx`/`omml-converter`，先核许可）+ 本机 `MML2OMML.XSL` 与 MathType 插件自带 Convert Equations 人工加速兜底；③ `M3-02` 补充 `excelize-wasm`（BSD-3-Clause，零原生 `.node`）与 Python `XlsxWriter` 候选；④ `M1-12` 内置离线单文件 Temml/KaTeX（MIT）实时公式渲染；⑤ Node 24 长任务明确以 `node:worker_threads` + 异步 `child_process.spawn` + `AbortController` 落地；⑥ Phase 2+ 登记极薄 Local STDIO MCP Server 作为多模态看图可选演进方向。
  5. **分发策略务实升级与治理减负**：校内同行首选**极简核心便携目录 + 首次运行引导获取官方已签名 Node/Pandoc**（规避未签名 `.exe` SmartScreen 拦截、缩小包体并免除重分发 GPL 二进制源码托管义务）；对外正式安装器优先 **MSIX/MSI 或代码签名安装器**（MIT 开源可评估 SignPath.io 免费签名或 Microsoft Azure Artifact Signing）。归档暂缓空占位 Skill `teacher-resource-workflow` 至 `docs/archive/skills/`（覆盖 D11 的 6 份计数，活跃 Skill 收口为 5 份并优化正负触发边界）；新增 `tools/render_tasks_md.py` 由 `plan/tasks.json` 自动生成 `plan/TASKS.md`，消除双份手写同步税。

## 2026-12-03 评审事实性修正（D32）
- **D32（M0-03 候选纠错、公式块契约与外置工具签名口径）**：用户授权按评审建议修正文档（限评审所列第 1–4 条，含为核实而安装/更新开源免费工具的授权，本轮未使用）；仍不启动 38 项产品任务、M0/Office 实验或业务编码，不自动 `git commit`。
  1. **M0-03 候选纠错**：撤回 D31 写入的 `mathtypejx`（PyPI 查无）与 `omml-converter`（PyPI 0.1.0 实为 OMML→MathType OLE 的反向编码器）。改为已核实候选：首选 **Word 内置公式转换器**（`Convert Equation to Office Math`，可整卷应用；微软官方支持文档与 2018 年官方博文称可转换 most MathType/MEE OLE，现行 Word 在已装 MathType 本机的表现待 `M0-03` 实测）；本机 MathType 7.8 的 Convert Equations 官方目标不含 OMML（OMML 仅作来源），仅可经 translator 文本接 `MML2OMML.XSL`/Pandoc 作人工加速备选；开源解码器仅保留 `mtef-go`（Apache-2.0）与 `mathtype_to_mathml`（MIT）作对照；LibreOffice（官方 bug 33590 仍开放）仅作对照。
  2. **公式块三件套契约**：IR 公式以 `latex`（规范线性形式，AI 与预览的唯一输入）/ `omml`（Office 输出）/ `source_ref`（原始依据）保存；源公式须逐式得到等价 `latex`，否则 `semantic_ready=false`；仅重生成 `omml` 视同纯版式变化。M1-00 冻结样例，M1-01/M1-02 读写与失效，M0-03/M1-06b 产出并核对，M1-12 以 `latex` 渲染。
  3. **外置工具签名口径**：`node.exe` 官方签名属实（本机核验为 OpenJS Foundation）；Pandoc 官方安装页未说明是否代码签名且仅经 GitHub Releases 等分发，本机 PATH 上的 pandoc 为宿主预置版而非 jgm 官方发行。D31 的“官方已签名 Node/Pandoc”改为“下载后校验 SHA-256 与 Authenticode 签名，不符即拒用并保留离线复用”，Pandoc 签名状态与校园网可达性由 `M1-15` 实测登记；顺带删去 `docs/08` 中未经测量的“缩小包体约 95%”。
  - 以上为文档与环境事实核查，不等于 M0 实证通过；回滚按本条精确差异撤回，保留此前未提交修改。

## 2026-12-04 综合更新后的审查修复
- **D33（交接与现行契约纠偏）**：本轮按用户审查修复请求，修复任务表生成器在Python3.9下不支持Path.write_text(newline=)的运行分支；改用Path.open写入并补生成路径兼容回归。收紧公式人工OMML改写与latex等价/批准边界，转换链改变需重验转换与渲染证据；修正便携包免SmartScreen拦截的过度表述。AGENTS全局复核同步9.95；START_HERE增加有界新会话交接入口。仍不启动产品任务、Office或自动提交。

## 2026-12-05 仓内冗余清理与口径收口
- **D34（冗余清理、跨仓串味移除与行尾统一）**：用户授权按推荐方案连续清理与修复仓内冗余与矛盾（仍不启动 38 项产品任务、M0/Office 实验、业务编码或自动 `git commit`）：① 移除 `VALIDATION_REPORT.md` 中误入的 `PhysicsVizLab` 跨仓记录，并将多轮规划期流水账精简为现行基线验证报告（历史轮次归 Git 历史索引）；② 删除零引用空壳文件 `plan/status.example.json` 与 `quality/README.md`（同步更新 `docs/09_MIGRATION.md`）；③ 修复 `README.md`/`START_HERE.md`/`plan/ROADMAP.md`/`plan/PARALLEL.md` 停留在 `D32` 的硬编码指针，统一改为指向 `DECISIONS.md` 现行裁决并合并 `START_HERE.md` 顶部与底部重复的交接模板；④ 为本文件已由后续修订覆盖的旧条款（D10/D11/D19/D31）补充内联覆盖标记；⑤ 全仓文本行尾统一为 LF 以对齐 `.gitattributes`。`docs/archive/` 按 D18 保留只读历史归档不删。[已由 D36 覆盖：工作区归档目录已移除，原文留存于 Git 历史 `02083c7`]
- **D35（全仓口径纠偏、SSOT 瘦身与基线校验补强）**：用户授权按推荐方案连续自动修复与优化（仍不启动 38 项产品任务、M0/Office 实验、业务编码或自动 `git commit`）：① 补齐本文件 D10/D15/D23 内联覆盖标注，统一 SmartScreen 实测验收口径（`plan/ROADMAP.md`、`plan/tasks.json` `M4-02`）、R01 默认三件套+原解析按需派生口径（`docs/01`、`workflows/RECIPES.md`）、`output/01_交付物/` 路径、`templates/task-report.md` 裁决枚举（`ADMIT_LIMITED`）、`plan/PARALLEL.md` 漏列 `M1-06c` 与 `docs/09_MIGRATION.md` 归档登记表（补录已归档 Skill）；② 将 `docs/02_ARCHITECTURE.md` 组件巨表收口为精简索引（详细许可与边界归 `docs/07_ECOSYSTEM.md`），合并 `docs/01`–`05`/`08` 与 `plan/ROADMAP`/`PARALLEL`/`EXPERIMENTS` 文末重复补丁节，精简 `templates/layouts.md`；③ 同步 5 份活跃 `SKILL.md` 的 PDF 未支持门禁、D25 批准失效与 D32/D33 公式块三件套红线，标明 `workflows/RECIPES.md` CLI 目标态及外部同级仓待吸收资产；④ 对齐 `examples/question.json`（`groupId` 与公式块三件套示例），加固 `tools/check_handoff.py` 拦截 Windows 路径段尾点/空格与控制字符，扩展 `tests/test_bootstrap.py` 至 47 项回归（含 `START_HERE.md`/`plan/TASKS.md`、`examples/` 与忽略文件对称性）。
- **D36（移除工作区 `docs/archive/` 深度瘦身，覆盖 D18 工作区留存约定）**：用户确认进一步执行方案 C 深度瘦身，先打本地快照标签 `archive-docs-2026-12`（指向 `02083c7`），再将工作区中约 282.3 KB 的 `docs/archive/`（6 份早期讨论/评审稿及 1 份暂缓占位 Skill）移除以消除冗余体积与上下文干扰；全部历史原文永久保留在 Git 历史中（`git show archive-docs-2026-12:<路径>` 或 `02083c7` 可随时追溯）。同步移除 `.antigravityignore` 中的 `docs/archive/` 使之与 `.gitignore` 完全对称，并更新 `docs/09_MIGRATION.md`、`README.md`、`START_HERE.md`、`docs/02_ARCHITECTURE.md` 及 `tests/test_bootstrap.py` 对应断言。

## 2026-12-05 全仓冗余审计收口（D37）
- **D37（全仓审计、双写去重与示例自洽化）**：用户授权按全仓只读审计（三路并行分片 + P0/P1 逐条人工复核）的推荐方案落地 27 项处置，并授权分两笔提交（D35–D36 现状一笔、本批一笔；仍不启动 38 项产品任务、M0/Office 实验或业务编码）：
  1. **覆盖标注随迁**：D34 尾句“归档不删”补内联覆盖标注（指向 D36/`02083c7`），D31 头部标注补记第 5 点归档路径已随 D36 移除。
  2. **示例自洽（P0）**：新增 `examples/source.pdf` 最小占位 PDF（377 字节），`examples/handoff.json` 回填真实 SHA-256 并补 `example_only`/`schema_note`，使契约示例可原样通过自家 `tools/check_handoff.py`（此前实测 `file missing: source.pdf` 退出码 1）；新增回归测试锁定。
  3. **双写去重与指针化**：`docs/02` 对 `contracts/README.md` 的批准失效段逐字复述与 `teacher_override` 绑定粒度漂移收口为概述 + 指针（契约文档为唯一细则源）；`docs/07` 对 `docs/08` 的 Pandoc 沙箱条件、签名实测与 SignPath/Azure 签名方案收口为指针；`docs/01`↔`docs/03` PDF 门禁措辞统一（01 保留产品级一句、细则归 03）；`VALIDATION_REPORT.md` §1 压缩为命令证据，轮次叙述归 `DECISIONS.md` 与 §3 索引（不再手写历史区间终点）。
  4. **协议瘦身**：`plan/EXPERIMENTS.md` 收敛为“样本 / 观测口径 / 停止标准”级协议，候选与护栏细节以任务 ID 指回 `plan/tasks.json` 唯一细节源（保留 EXPERIMENTS 独有的 `v:group`/`w:txbxContent` 观测指标与样本路径）。
  5. **旧措辞随迁与边角项**：`README.md`/`AGENTS.md` “暂缓占位已归档”改为“已撤出并留存于 Git 历史 `02083c7`”；`README.md` 归档登记归属、“单一真源”并称与“四个/五个”计数对齐；`docs/09` “四个有代码仓库”歧义补括注；`plan/PARALLEL.md` `M1-07`/`M1-11` 跨泳道等待句归位 Agent B 条目；`workflows/RECIPES.md` R02/R04 补细则指针；`examples/question.json` `omml_generator` 补版本分量（`@v0`）；`docs/07` 补 LibreOffice 对照行，`docs/01`/`docs/03` 补交付目录、权限字段、FTS5 证据与 WMF 双存契约指针。
  - 其余审计点（M3 独立模块四写、第三方外发四写、`templates/layouts.md` 摘要级重复、三个校验器 `_configure_utf8_stdout` 重复）经核实当前一致或有明确兜底，按防过度设计原则不改；回滚按本批精确差异执行。

## 2026-12-05 D37 后残留修正（D38）
- **D38（独立复核收尾：任务卡措辞随迁与架构图编号去冲突）**：用户授权按 D37 后新一轮全仓只读复核（42 文件通读＋交叉验证）的推荐方案连续自动修复（仍不启动 38 项产品任务、M0/Office 实验、业务编码或自动 `git commit`，提交待教师确认）：
  1. **M1-13 任务卡旧措辞随迁**：`plan/tasks.json` 标题“(暂缓占位已归档)”改为“(原占位已撤出并留存Git历史02083c7)”（D37 已随迁 README/AGENTS，漏此任务卡；“已归档”指向已被 D36 移除的工作区 `docs/archive/`），并重新生成 `plan/TASKS.md`；
  2. **`docs/02` mermaid 节点 ID 去冲突**：架构图节点 `M1`–`M5` 改为 `MOD_EXTRACT`/`MOD_SELECT`/`MOD_ANSWER`/`MOD_DELIVER`/`MOD_SCORES`，标签与语义零变化，消除与阶段/任务编号 M1–M4（M2=题库、M3=学生历史成绩）同前缀双义（本仓 Agent-first，AI 原始读取 markdown 时受影响；渲染图不受影响）。
  - 其余候选（校验器函数三重复、模板速查表、M3 独立模块与第三方外发多写、真源地图三写）经独立复核确认属有意设计或成本大于收益，维持 D37 不改判断；回滚按本批精确差异执行。

## 2026-12-05 全面产品/架构/技术栈评审与首轮 M0 实证收口（D39）
- **D39（M0 实证落地、天选公式链晋升、契约减法与运行时去税）**：用户授权按全维度评审推荐方案连续自动修复优化并执行 M0 实证批次（`runs/research/M0-01`–`M0-05` 与 `M0-07` 预汇总已产出，业务编码仍保留在 `M0-07` 教师书面 Go/No-Go 闸门之后，不自动 `git commit`）：
  1. **M0 实证一手事实（2026-12-05）**：① `M0-01`：本机 Windows 11、Office 16（`16.0.20625.20142`）自带 `MML2OMML.XSL` 与 `OMML2MML.XSL`、`powershell.exe 5.1` 原生可用 `System.Drawing` 与 `XslCompiledTransform`、`node.exe v24.12.0` 具 `OpenJS Foundation` 有效签名、官方 `pandoc.exe 3.8.3` **未代码签名（`NotSigned`）**；② `M0-02`：`2026广州中考` 双版正文公式 **100% 为 `Equation.DSMT4` MathType OLE（学生版 20 处、解析版 97 处，`m:oMath=0`）**，117/117 含 `Equation Native` 流；③ `M0-03`：实证 LibreOffice 对照转换为 **0/20 与 0/97（0%，淘汰）**；④ `M0-04`：PS 5.1 保护教师未保存文稿与 PowerPoint 24 页导 PDF 均通过，同时暴露本机已装 `MathType Commands 2016.dotm` 时 Word 隐藏态 `Documents.Add()`/`ExportAsFixedFormat` 易挂起，须硬超时、传 `[ref]0` 并支持 LibreOffice/降级兜底；⑤ `M0-05`：**`KaTeX (MIT) + 本机 Office16 MML2OMML.XSL` 在 12 年广州中考答案 228/228（100%）覆盖、单位正体与中文下标准确、反向 `OMML2MML.XSL` 228/228、真实 Word 16.0 识别 `20/20 OMaths`、真实 PowerPoint 16.0 `<a14:m><m:oMath>` 导出 782 KB PDF 零弹窗**。
  2. **公式链与分发升级**：正式将 **`KaTeX`/`temml`（MIT）+ 本机 Office16 `MML2OMML.XSL`** 升格为默认轻量主链（与 `M1-12` 共用引擎、零 220 MB 未签名 Pandoc、零 GPL/LGPL 分发义务、不启 Word COM），`Pandoc 3` 退为对照/无 Office 兜底；校内便携包随之升级为内置具 `OpenJS Foundation` 有效签名 `node.exe` 的离线绿色目录（零首次联网下载、零 PS7/Pandoc 依赖）；对外 MSIX 明注文件系统虚拟化须写 `%LOCALAPPDATA%` 或自选目录。
  3. **单向分轨公式契约与产品/交互优化**：公式三件套收敛为**透传轨道**（源原生 OMML 直接透传，`latex` 仅作只读语义投影不反向阻断交付）+ **生成轨道**（AI 答案/手改公式由 `latex` 单向派生 `omml` 并绑定哈希）；R01 增补 Run 级彩色/下划线/表格内联填答清零留空与残留红字扫描；PPTX 增补课堂分步出答案（双状态页或单 Shape 固定 `Appear` 点击动画）与 `--only` 得分率角标；剪贴板接力采用人类可读极简定界标记 + 5–8 题分批 + 宽容解析器；Office 外改冲突默认温和保留手工版、新版落新版本目录；`M2-03` 取消高坑 Excel 双向回写合并，收敛为单向 Excel 导出 + 本地 Web 批量改标签。
  4. **消除隐形多运行时税与技术栈收敛**：COM 桥、WMF/EMF 300 DPI GDI+ 代理图（按 `MetafileHeader` 重绘）与 XSLT 脚本统一锁定兼容 Windows 内置 `powershell.exe 5.1`；R02/R03 多卷重组明确走预制母版 + OOXML 节点搬运（复杂跨卷合并按需评估 `.NET DocumentFormat.OpenXml` 薄 CLI，正式移除 `docx` npm 摇摆候选）；极薄 Local STDIO MCP Server 评估前移至阶段 1 后期（紧随 `M1-12` 可选增量）。回滚按本批精确差异执行。

## 2026-12-08 深度审查后的证据与契约收敛（D40）
- **授权与范围**：教师授权按本轮审查建议连续自动修复优化；本批修改现有规格、任务卡、Skill 与交接状态，未将授权解释为无条件实施全部路线图。
- **公式与人工覆盖**：M1-01/M1-02 验收限定生成轨绑定 LaTeX 哈希，透传轨绑定来源 OMML；未生效草稿刷新不撤销人工确认。保持现有内核与版本模型。
- **学生卷防泄露**：将修订历史、批注、隐藏文本和未引用答案部件纳入既有剥离与负例验收；打印不可见不能证明零泄露。不新增清洗平台，也不宣称业务防线已实现。
- **实验证据**：KaTeX 228/228 转换、Word 20 条识别、PPT 封装导出分别表述，temml 未测；OLE 交互转换及整卷回填未证明，候选路线不称最稳，未据此冻结 M0-07。历史 D39 留存但以上述限定为准。
- **投入顺序**：M1-14a 提前一份代表卷简版成本对照；结构支持范围由预检和黄金样本决定，来源开放不代表结构普适。发布采用编译 JS 与固定 Node 小版本，SQLite 默认行为按实选版本核对；COM 超时可配置，25–30 秒不是普适值。
- **停止与回滚**：本机 OLE 整链缺实际交互证据，已提出人工转换请求；不重复已知隐藏态挂起路径、不引入未验证解码器。回滚以本批精确 Git 差异为准；实验限定补注保留原报告。

## 2026-12-08 框架优先与设计收口（D41，覆盖 D40 当前执行范围）
- **用户校正**：教师明确“还不打算进入实操，先打好整个框架”，并再次授权连续修复优化。当前仅设计与规划自检；撤回 OLE 人工操作请求，不实验、不编码、不安装部署、不自动提交。D40 的有效规格修复保留，实操推进授权解释由本条覆盖。
- **框架完成**：产品优先级/交互闭环、工程终态/依赖、版本/恢复/发布契约、选型状态和未来任务映射自洽即可收口；未实测路线以候选和有限替换边界表达，不等待验证才能完成设计。
- **终态减法**：有限本地内核共用入口，不新增治理平台或运行时 schema；补清单写者与过期提交、检查点恢复、按所选产物发布、迁移兼容与局部重做粒度。既有 M0–M4 计划保留为未来路线，不默认全部实施。
- **技术取舍**：保持现有主栈，分清设计确定/主线试行/有限证据/候选/条件延后；实操时按有界问题验证、失败时限制输入或暂缓，不降低质量底线。产品可用性、提效与发行仍未证明。
- **回滚**：本轮只改现有设计/计划/交接文档，按精确差异回退；无运行时、真实材料或外部状态变更。
