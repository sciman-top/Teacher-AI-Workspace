# 规划修订验证报告（2026-12-02）

## 前轮规划修订范围与结果
- 基于0669703修订现有产品/架构/契约/计划与任务数据；用户授权修复规划，暂不编码。未修改业务代码、tools/、tests/或6份Skill，未执行M0、Office、外部模型或付费API。
- 计划37项，新增M1-06c条件PDF接入与M1-15内部试用。全部status仍pending；文档修订不能算任何产品任务完成。
- 已运行python -B tools/check_plan.py：37项通过既有DAG/枚举/单目录写集检查。已运行python -B -m unittest discover -s tests -v：21/21通过。
- 另用内存状态验证M0-01完成后M3-01不就绪；核对M0-05资源为office、M4-02依赖最终题库验收及迁移、所有任务卡具备拥有文件/测试/接入请求/停止条件。此为规划数据核查，不新增测试代码。

## 前轮证明边界
- owned_paths/test_scope/integration_requests/resource_notes等新增说明字段由协调者人工审阅；现有校验器不校验完整写集、Windows盘符路径、实际资源锁或授权。工具补强留待编码授权，本轮不修改校验器。
- conditional前置跳过后ready可能仍列下游；M1-06c仍须M0-06=done且路线采纳。就绪仅作协调参考。
- 现有21项测试包含合成字节，不能证明真实PDF/图片、公式语义、Office编辑渲染或隔离。正文OLE路线、默认公式双端验证、PDF、Excel原生图表、普通办公机安装与学生历史恢复均待后续实证。
- Git回滚依据实际历史；本轮规划改动单独提交。未公开历史草案不改写；当前裁决D20–D23覆盖旧计数和纸型口径。

## 本轮深度审查修复（2026-12-02）
- 授权范围：落实审查的4项契约修复与2项补强，包含既有校验器与回归测试；不启动产品任务、M0/Office实验或付费API。37项任务仍pending，6份Skill未改。
- 科学批准绑定生效题干/答案/关键图版本与哈希；改变生效答案或手绘图撤销相关批准和QA证据，未生效草稿与纯版式变化不误失效。M1-02验收承接。
- docs/08定义loopback/Host/Origin/会话令牌/目录实际路径边界，M1-12承接负向验收；M0-04/M1-04承接外部链接更新阻断与任务会话设置恢复。
- M2-03/M3-03/M4-03明确整合者最小界面接入，M3-03增加M1-12前置并同步任务表；M3-04/M4-04验收普通教师无需终端的常用路径。M0-03在M0-07前完成默认公式链Word/PPT证据。
- check_handoff.py仅接受指定整数version/rotation，拒绝bool和float。新增3项测试：类型拒绝与四种合法旋转兼容；修复前测试明确捕获5个误放行子用例（退出码1）。
- 修复后基线：python -B tools/check_plan.py通过37项；python -B -m unittest discover -s tests -v通过24/24；git diff --check通过。CLI临时合成样本：合法输入exit=0，version=True及rotation=False均exit=1；临时样本自动清理。
- 证明仅到repo_verified：HTTP/Office/状态引擎/UI目前是规范与验收归属修复，尚无对应生产实现；测试与CLI使用合成字节，不证明PDF/图像语义或真实Office行为。无新增依赖、无外部写入、无付费API费用。回滚用本轮独立提交git revert，不覆盖其他会话改动。

## 第二轮深度审查修复（2026-12-02，D27）
- 授权范围：用户授权按深度审查建议连续修复文档/任务卡、根忽略与行尾配置、既有校验器（`tools/`）与回归测试（`tests/`）；37 项产品任务仍全部 `pending`，6 份 Skill 正文未动，未启动 M0/Office 实验或业务编码，未执行 `git commit`。
- 关键修复：
  1. `M4-01` 源码写集由被 `.gitignore` 忽略的 `dist/asset-pack/` 迁至 `src/asset-pack/`（构建产物落 `dist/` 或 `runs/research/M4-01/`）。
  2. 修正 `docs/08` 及 `M0-03`/`M0-04`/`M1-03`/`M1-04`/`M1-08` 安全护栏：DOCX 打开前静态扫描并拦截/剥离 `TargetMode="External"` 与可疑外部域；注明 Word `Options.UpdateLinksAtOpen` 为用户级持久偏好须防并发/崩溃污染；旧 `.doc` 增加显式信任来源门禁；Pandoc 调用默认 `--sandbox` 与超时；`M0-03` 补充 PowerPoint `mc:AlternateContent` 桌面双击编辑态验收。
  3. 对齐 `docs/02`/`docs/03`/`docs/07` 与 `M0-06`/`M1-15`/`M2-01`/`M2-02`：拆分 `pdfjs-dist` 文本坐标提取与零原生 `.node` 页面渲染裁图实测；明确 `node:sqlite` RC/同步阻塞/`defensive` 与 FTS5 `trigram` `<3` 字符限制（优先结构化过滤 + `INSTR`/连续匹配）；`M1-15` 提前实测未签名 SmartScreen 与依赖包体。
  4. 清理 `M1-00`/`M4-02`/`M1-07`/`M1-08`/`M1-09`/`M1-11`/`M0-07`/`M1-06c` 任务卡矛盾与 `launch_gate` 漂移；授权口径收口至 `START_HERE.md` 与 `DECISIONS.md` 单一真源，移除 5 处重复粘贴段；更新 `examples/question.json` 补齐 `semantic_ready`/四层答案/科学批准绑定示例。
  5. 加固 `tools/check_plan.py`（`conditional` 链式前置 `M0-06=skipped` 不再误放行 `M1-06c`、`owned_paths`/`test_scope` 大小写不敏感互斥、盘符/通配符拦截、`.gitignore` 冲突校验、`utf-8-sig` 读取与非 UTF-8 控制台兼容）与 `tools/check_handoff.py`（标准分块哈希兼容 Python 3.9+、顶层与缺键统一 `ValueError`、非 `confirmed` 项非空 `file`/`sha256` 校验、精确 `rotation` 错误信息、`utf-8-sig` 读取）。
  6. 新增 `.gitattributes` 统一换行规范；双向对齐 `.gitignore`（补 `.worktrees/`、`.txn/` 等）与 `.antigravityignore`（`.env.local` 扩为 `.env.*`）；`tests/test_bootstrap.py` 扩展至 33 项测试（含 Skill 规范与总数 `== 6`、`TASKS.md` 与 `tasks.json` 同步性、BOM/cp1252 子进程验证）。
- 验证结果：
  - `python -B tools/check_plan.py`：37 项通过（退出码 0）。
  - `python -B -m unittest discover -s tests -v`：33/33 通过（退出码 0）。
  - 跨文档审计脚本：全部活跃 JSON 可解析、`launch_gate`/自相矛盾为 0、旧重复授权段仅保留 `DECISIONS.md` 历史记录。
  - `git diff --check`：通过（退出码 0）。
- 证明边界：仍仅达 `repo_verified`（规划/契约/工具/合成测试层），不替代 M0 真卷解剖、MS Office 真机 COM/公式渲染验收、PDF 渲染实测或同行办公机安装验证。无新增外部依赖、无外部写入、无付费 API 费用；待教师审阅差异后再决定是否提交。

## 第三轮深度审查修复（2026-12-03，D28）
- 授权范围：用户授权按推荐批（P0 + P1 + P2/P3 规则与忽略对齐）连续修复既有文档、任务卡、忽略配置、校验器（`tools/`）与回归测试（`tests/`）；37 项产品任务仍全部 `pending`，6 份 Skill 正文未动，未启动 M0/Office 实验或业务编码，未执行 `git commit`。
- 关键修复：
  1. `tools/check_plan.py` 与 `tools/check_handoff.py` 补 `from __future__ import annotations` 以兑现 `Python 3.9+` 声明；封堵 `check_plan.py` 无尾斜杠目录重叠、首尾空白/`. `/`//`/`[` `]` 与 `.gitignore` 通配目录（如 `.tmp*/`）绕过；封堵 `check_handoff.py` `"."`/尾斜杠/目录路径与非 `confirmed` 项“有哈希无文件”或“在盘文件与哈希不匹配”绕过。
  2. `plan/tasks.json` 与 `plan/TASKS.md`/`PARALLEL.md`/`ROADMAP.md`/`START_HERE.md` 同步补齐 4 处 DAG 依赖边：`M0-04 → M0-03`、`M0-05/M0-06 → M0-07`、`M1-06c → M1-14`、`M4-01 → M4-02`，使 `check_plan.py` 的 `CONDITIONAL_PASS` 门控在真实计划中生效。
  3. 安全护栏补强（`docs/08_SECURITY_DEPLOY.md`、`plan/EXPERIMENTS.md` 及对应任务卡）：DOCX 静态预检增补 `DDE`/`DDEAUTO`/`LINK`/`IMPORT`/`GLOSSARY` 域、链接型 `oleObject`（`Type="Link"`）及伪装 `word/vbaProject.bin`/`word/activeX/`；`M2-03`/`M3-03` 增补 OWASP 电子表格公式注入防线并读写对称保护物理负值；`M1-12` 增补 `127.0.0.1` 单栈+随机端口、`Sec-Fetch-Site` 校验及严格 CSP/XSS 防线；`M3-01` 增补 Windows 三层云同步检测（环境变量 + 注册表 + `CfGetSyncRootInfoByPath`）。
  4. 官方规范与许可边界对齐（`docs/02`、`docs/07`、`plan/EXPERIMENTS.md` 及任务卡）：明确 Pandoc `--sandbox` 处理 `docx` 需 `embed_data_files` 编译版及命令行显式传参（媒体提取走 `fflate` 直解 ZIP）；明确 Node 24 原生 TS 须启用 `erasableSyntaxOnly` 并保持 `tsc --noEmit` 门禁；明确 Word VBA 无原生 `OLEFormat.ConvertToOMML`；明确 `mathml2omml`（LGPL-3.0-or-later）若分发须保持独立未混淆外部模块（禁静态打入单文件 bundle/SEA）；`M1-13` 补齐 Agent Skills 触发边界与渐进披露要求。
  5. 双向补齐 `.gitignore`（增 `.snapshot-cache/`、`.playwright-mcp/`、`.dotnet-home/`、`_external/`）与 `.antigravityignore`（增 `*.sqlite*`、`*.db`、`plan/status.local.json`）；`tests/test_bootstrap.py` 扩展至 36 项测试（含 Python 3.9 `from __future__ import annotations` 校验、条件门控、无尾斜杠/空白/通配目录绕过、`TASKS.md` 波次标题同步与 `check_handoff.py` 边界测试）。
- 验证结果：
  - `python -B tools/check_plan.py`：37 项通过（退出码 0）。
  - `python -B -m unittest discover -s tests -v`：36/36 通过（退出码 0）。
  - `git diff --check`：通过（退出码 0）。
- 证明边界：仍仅达 `repo_verified`（规划/契约/工具/合成测试层），不替代 M0 真卷解剖、Pandoc `--sandbox` 本机二进制核验、MS Office 真机 COM/公式渲染验收、PDF 渲染实测或同行办公机安装验证。无新增外部依赖、无外部写入、无付费 API 费用；待教师审阅差异后再决定是否提交。

## 第四轮审查修复（2026-12-03，D29）
- 授权与写集：落实本轮3项P2、1项P3及云同步检测表述建议；修改既有tools/check_plan.py、tests/test_bootstrap.py、plan/tasks.json及相关现行计划/导航/安全/裁决/验证文档。未启动37项产品任务、M0/Office实验或业务编码；全部产品任务仍pending，无自动提交。
- 修复：M0-05增加M0-04前置；忽略检查删除手写匹配器，改为一次批量git check-ignore --no-index --stdin -z（兼容嵌套/文件/否定规则，保留runs/报告例外，Git缺失/超时/异常返回失败）；拒绝路径段尾点/空格与控制字符；状态仅None默认空字典，拒绝false/0/空字符串/列表。
- 云同步：docs/08与M3-01明确CfGetSyncRootInfoByPath只覆盖Cloud Files同步根，记录实测软件/模式/版本；结果分已发现风险/已覆盖范围内未发现/覆盖未知，API失败不得直接判安全，未知暂停真实数据接入并转人工核查。此为规范和未来验收要求，未声称实现或真机通过。
- 证据：python -B tools/check_plan.py退出码0，37项有效，初始就绪4项且不含M0-05；python -B -m unittest discover -s tests -v退出码0，41/41通过，覆盖真实临时Git仓库的嵌套/否定/根锚定规则、忽略目录无尾斜杠、Git不可用、Windows别名及状态/安全前置。
- CLI独立临时状态文件：false输入退出码1并报invalid status；M0-04=blocked时退出码0且不含M0-05；M0-04=done时退出码0且含M0-05。临时文件自动清理。
- 兼容与回滚：Python最低声明维持3.9+，新增运行条件为Git checkout和可用Git，已记README；无新增包依赖，无外部写入或付费API费用。本轮仅repo_verified，Office/学生数据/宿主加载及生产验收仍未验证；回滚按本轮精确diff，保留已有3个领先提交。

## 产品与终态评估补强（2026-12-03，D30）
- 结论：当前产品定位、本地确定性内核与窄组件复用路线合理，尚无真实对照与真机成果支撑“最优”。产品/架构两个只读子审查已完成，主代理核对相关文件与复用源；未委派写入。
- 本轮精确写集：DECISIONS.md、README.md、START_HERE.md、contracts/README.md、docs/01_PRODUCT.md、docs/02_ARCHITECTURE.md、docs/04_PRODUCTION.md、docs/05_QUALITY_HUMAN.md、docs/08_SECURITY_DEPLOY.md、plan/tasks.json、plan/TASKS.md、plan/ROADMAP.md、plan/EXPERIMENTS.md、VALIDATION_REPORT.md。保留进入本轮前的未提交修改；未改tools/tests、未自动提交。
- 修复规划缺口：Office成品外改哈希检测及保留/回填提示；AI请求/返回身份与版本绑定、幂等及冲突拒收；M1即运行时检查外部AI权限；同步导出器隔离HTTP主循环、状态与取消；M1-14三路成本对照及准入裁决。上述均是未来实现和验收要求，不声称已运行生效；任务仍37项、全部pending。
- 新鲜核查：复用源classroom-answer-toolkit HEAD=04ea9f5，export-answer-docx.mjs:211使用spawnSync、timeout=120_000；export-lesson-pptx.mjs:155也同步调用Pandoc，故需执行隔离边界。
- 官方/社区只读核查（本次成功读取）：[Node 24 SQLite](https://nodejs.org/docs/latest-v24.x/api/sqlite.html)、[Node TypeScript](https://nodejs.org/docs/latest-v24.x/api/typescript.html)、[Pandoc手册](https://pandoc.org/MANUAL.html)、[Microsoft Office自动化边界](https://support.microsoft.com/en-us/topic/considerations-for-server-side-automation-of-office-48bcfe93-8a89-47f1-0bce-017433ad79e2)、[Open XML SDK](https://github.com/dotnet/Open-XML-SDK)、[Docling](https://github.com/docling-project/docling)、[PptxGenJS](https://github.com/gitbrent/PptxGenJS)。文档支持当前边界设计，但不证明第三方组件已安装、可无损转换、满足本项目OMML要求或可直接替换；不新引入依赖。
- 最低证明：python -B tools/check_plan.py退出码0，37项有效；python -B -m unittest discover -s tests -v退出码0，41/41通过；git diff --check退出码0。仅repo_verified，不替代M0/Office/真实教师试用。未调用付费模型API、未安装依赖、未外部写入，无新增API费用。
- 回滚：仅撤回本轮上述段落与任务字段增量，保留此前未提交差异；不得对混合修改文件整文件git restore。重大分期或技术路线仍需实证裁决；本轮未启动实验或业务编码。

## 架构、范围与分发终态优化（2026-12-03，D31）
- 授权与边界：用户明确资料来源不限于学科网，并授权按评审建议将产品/架构/终态优化收口至规划基线、活跃 Skill、生成工具与回归测试；不启动 38 项产品任务、M0/Office 实验、业务编码或自动 `git commit`。
- 关键变更：
  1. **来源泛化**：将捷径入口统一更新为“已选解析卷直入后半链（不限合规来源：教研/校本卷、市/区模拟卷、个人整理卷或题库网站等）”，对照基线改为“现有手工整理/下载工作流”。
  2. **范围切分与发行解耦**：`plan/tasks.json` 新增 `M1-14a`（阶段 1A 快轨先行验收，仅依赖 `M1-08`/`M1-09`，总任务增至 38 项，全部 `pending`），`M1-14` 承接阶段 1B 完整验收与三路对照；`M3`（学生历史与成绩分析）解耦为独立可选私密模块，`M4-02` 核心教学套件分发包不再被 `M3-04` 阻塞。
  3. **架构与技术栈补全**：明确双轨 DOCX 输出（R01 学生卷 OOXML 原位安全剥离+单解析卷原解析按需导 PDF，R02/R03 片段搬运或评估 `docx` [MIT]）、WMF/EMF 保留原矢量+Windows 内置 .NET GDI+ 300 DPI PNG 代理图（同步作为 `M1-10` 白边裁切/缩放/彩图检测零第三方依赖优先候选，纯 JS 备选 `jimp`）、`M0-03` 补充 Python 开源 MTEF 解析器（如 `mathtypejx`/`omml-converter`）+`MML2OMML.XSL` 与 MathType Convert Equations 人工加速兜底、`M3-02` 补充 `excelize-wasm`（BSD-3-Clause）与 `XlsxWriter`、`M1-12` 集成离线单文件 Temml/KaTeX 公式实时渲染、Node 24 长任务以 `node:worker_threads` + 异步 `child_process.spawn` + `AbortController` 落地、PPTX 四档采用盒模型保守权重估算，以及 Phase 2+ 可选极薄 Local STDIO MCP Server 方向。
  4. **分发与治理减负**：校内首选极简核心便携目录（首次运行引导获取官方已签名 Node/Pandoc），对外正式安装器优先代码签名 MSIX/MSI 或签名 Inno Setup（评估 SignPath.io / Azure Artifact Signing）；归档暂缓占位 Skill `teacher-resource-workflow` 至 `docs/archive/skills/`（活跃 Skill 收口为 5 份并优化正负触发边界）；新增 `tools/render_tasks_md.py` 从 `plan/tasks.json` 自动生成并校验 `plan/TASKS.md`。
- 最低证明：
  - `python -B tools/check_plan.py`：退出码 0，38 项有效，初始就绪 4 项（`M0-01`/`M0-02`/`M0-04`/`M0-06`）。
  - `python -B tools/render_tasks_md.py --check`：退出码 0，`plan/TASKS.md` 与 `plan/tasks.json` 零漂移。
  - `python -B -m unittest discover -s tests -v`：退出码 0，43/43 通过（新增 `M1-14a` 快轨、`M4-02` 解耦 `M3-04`、`render_tasks_md.py` 漂移检测与 5 份活跃 Skill 校验）。
  - `rg` 跨活跃文档核查：无残留狭义“学科网已选解析卷”、`6 份 Skill` 或 `37 项` 漂移；`git diff --check` 通过。
- 证明边界：仍仅达 `repo_verified`（规划/契约/工具/合成测试层），不替代 `M0-01`/`M0-02` 真卷解剖、MS Office 真机 COM/公式渲染验收、第三方候选库实测或同行办公机安装验证；无外部写入、无付费 API 调用。回滚按本轮精确差异及新增文件（`tools/render_tasks_md.py`、`docs/archive/skills/teacher-resource-workflow/SKILL.md`）撤回，保留此前未提交差异。

## 评审事实性修正（2026-12-03，D32）
- 授权与边界：用户授权按评审建议修正文档（评审所列第 1–4 条），并含安装/更新开源免费工具的授权；本轮未安装或更新任何工具，未启动 38 项产品任务、M0/Office 实验或业务编码，未自动 `git commit`。
- 写集：`DECISIONS.md`、`README.md`、`START_HERE.md`、`VALIDATION_REPORT.md`、`contracts/README.md`、`docs/02_ARCHITECTURE.md`、`docs/05_QUALITY_HUMAN.md`、`docs/07_ECOSYSTEM.md`、`docs/08_SECURITY_DEPLOY.md`、`examples/question.json`、`plan/EXPERIMENTS.md`、`plan/PARALLEL.md`、`plan/ROADMAP.md`、`plan/TASKS.md`（重新生成）、`plan/tasks.json`、`tools/render_tasks_md.py`（仅 D 编号指针）、`tests/test_bootstrap.py`（新增 1 项回归）。保留此前未提交的 D29–D31 修改。
- 新鲜核查（2026-12-03，一手来源）：
  - PyPI JSON 接口：`mathtypejx` 返回 404；`omml-converter` 0.1.0（MIT，2026-06-01）自述为 “Convert OMML equations in .docx files to MathType OLE objects”，方向与解码相反。
  - [Microsoft 支持文档](https://support.microsoft.com/en-us/office/editing-equations-created-using-the-microsoft-equation-editor-08a44b8c-ae15-41a7-bc15-7239890c0cec)：双击公式或选中后回车可触发转换，可连同文件内其余公式一并转换；转换器 “only available for Office 2019 and Microsoft 365 build 16.0.10730 or later”；该页未提及 MathType 对象。[2018 年官方博文（已归档）](https://learn.microsoft.com/en-us/archive/blogs/murrays/converting-microsoft-equation-editor-objects-to-officemath)： “The converter can convert most MEE and MathType OLE objects to OfficeMath”，并列出 `riched20.dll` 的三个转换导出函数。
  - [MathType 官方文档](https://docs.wiris.com/en_US/using-mathtype-other-applications-and-websites/mathtype-7-with-microsoft-office-2016-or-later)：Convert Equations 的转换目标仅 “MathType 7 equations (OLE objects)” 与 “Text using MathType 7 translator”，OMML 仅作来源类型。
  - [LibreOffice bug 33590](https://bugs.documentfoundation.org/show_bug.cgi?id=33590)：状态 NEW，最后更新 2024-03-08。
  - GitHub 仓库元数据：`zhexiao/mtef-go` 为 Apache-2.0、最后推送 2020-02-23；`jure/mathtype_to_mathml` 为 MIT、最后推送 2022-07-08。
  - [Pandoc 安装页](https://pandoc.org/installing.html)：未提及代码签名、SmartScreen、校验和或镜像，下载入口为 GitHub Releases（另列 winget、choco 等）。
  - 本机只读探查：`node.exe` 签名有效（OpenJS Foundation）；PATH 上的 pandoc 3.13 位于 `~/.zcode/preinstalled-tools/`，签名者为北京智谱华章，非 jgm 官方发行；MathType 7.8.0.0 已装，其 `Translators/` 含 `LaTeX.tdl`、`MathML3 (m namespace).tdl` 等；`MML2OMML.XSL` 位于 Office16 目录。
  - 内存 dry-run（未写入任何文件）：Office 自带 `MML2OMML.XSL` 在 pwsh 7.6.10 与 Windows PowerShell 5.1 的 `XslCompiledTransform` 下均输出 `m:oMath`。
- 最低证明：
  - `python -B tools/check_plan.py`：退出码 0，38 项有效，初始就绪 4 项（`M0-01`/`M0-02`/`M0-04`/`M0-06`）。
  - `python -B tools/render_tasks_md.py --check`：退出码 0（`plan/TASKS.md` 已按 D32 指针重新生成）。
  - `python -B -m unittest discover -s tests`：退出码 0，44/44 通过（新增 1 项 D32 事实回归）。
  - `git diff --check`：退出码 0（3 个文件的 CRLF 警告为此前会话引入，非本轮新增）。
  - 残留扫描：`mathtypejx`、`omml-converter` 与 “官方已签名” 在活跃文档与任务卡中仅剩 `DECISIONS.md`/本报告的历史与纠错记录以及测试断言。
- 证明边界：仅达 `repo_verified` 与文档/环境事实层。未启动 Word，Word 内置转换入口在本机的实际表现、MathType 对话框的实际目标、Pandoc 官方签名状态与校园网可达性均未实测；WebSearch 配额在本轮耗尽，`mathtypejx` 是否存在于其他代码托管平台未核实。未调用付费 API。
- 回滚：按本节写集中的 D32 增量撤回，保留此前未提交差异；不得对混合修改文件整文件 `git restore`。
