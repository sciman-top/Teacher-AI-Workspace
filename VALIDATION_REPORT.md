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
