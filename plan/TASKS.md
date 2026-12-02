# 实施任务清单（评审修订，共37项）

机器真源为plan/tasks.json；本文件由该任务数据整理。全部任务仍pending；当前只获规划修订授权，不启动编码或实验。Wave是里程碑分组，实际就绪依赖depends_on与人工核对launch_gate，不能仅据Wave编号派发。

四泳道：A提取与公式；B内核/选题/题库；C排版/预览/分发；D成绩/Skill/验收。code_scope为现有检查兼容视图；完整文件拥有权、测试和公共接入请求须读取owned_paths/test_scope/integration_requests。资源摘要不能替代逐操作排队。

## Wave 0

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M0-01 | D | 真实环境与宿主Skill发现盘点 | — | windows | required | — |
| M0-02 | A | 2026广州中考双版DOCX只读结构解剖 | — | none | required | — |
| M0-03 | A | 正文MathType OLE转原生OMML路线实测 | M0-02, M0-04 | office | required | — |
| M0-04 | C | MS Office COM防误杀与已开窗口并发护栏实测 | — | office | required | — |
| M0-05 | A | 轻量公式链条件竞测(temml+mathml2omml vs Pandoc) | — | office | conditional | — |
| M0-06 | A | 文字型PDF提取与坐标还原基线测试 | — | none | conditional | — |
| M0-07 | D | M0实证汇总与技术路线冻结裁决闸门 | M0-01, M0-02, M0-03, M0-04, M0-05, M0-06 | teacher | required | — |

## Wave 1

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M1-00 | B | TS/Node 24工程脚手架、共享类型与统一测试/CLI入口 | M0-07 | none | required | src/shared/ |

## Wave 2

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M1-01 | B | 任务快照与双轨IR Schema及读写模块 | M1-00 | none | required | src/ir/ |
| M1-02 | B | 三层内容状态与版本失效引擎 | M1-00 | none | required | src/state/ |
| M1-03 | A | 修补classroom拆题器(ZIP XML前置黄灯预检与WMF保留) | M1-00 | none | required | src/extract/preflight/ |
| M1-04 | C | 封装安全MS Office COM桥(替换无保护Quit) | M1-00 | office | required | src/com/ |
| M1-05 | C | 交付包暂存区校验与原子发布器 | M1-00 | none | required | src/publish/ |

## Wave 3

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M1-06a | A | 双版一致性配对、解析拆分与防泄露剥离(纯逻辑) | M1-01, M1-03 | none | required | src/extract/pairing/ |
| M1-06b | A | 正文MathType OLE转原生OMML接入与真机验证 | M1-01, M1-03, M1-04 | office | required | src/extract/ole/ |
| M1-07 | B | 学科网已选解析卷直入后半链与答案精简四层校验 | M1-01, M1-02, M1-06a, M1-06b | host | required | src/answers/ |
| M1-10 | C | 作图题空白底图导出与手绘答案回填模块 | M1-01, M1-02 | none | required | src/drawings/ |
| M1-11 | B | 文件夹多卷精选、相似题聚类、分级图文候选与单题秒换 | M1-01, M1-02, M1-06a, M1-06b | host | required | src/select/ |
| M1-08 | C | Word三件套导出器（明确毫米纸型、栏数与手绘占位） | M1-01, M1-04, M1-05, M1-06a, M1-06b, M1-07, M1-10 | office | required | src/render/word/ |
| M1-09 | C | 修补PPTX多图截断、参数化四档分页与错题子集导出 | M1-01, M1-04, M1-05, M1-07, M1-10, M1-06b | office | required | src/render/pptx/ |
| M1-06c | A | 文字PDF条件生产接入与阅读顺序/图题完整性 | M1-01, M1-03, M0-06 | none | conditional | src/extract/pdf/ |

## Wave 4

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M1-12 | C | 单页最小本地预览界面(含剪贴板接力) | M1-08, M1-09, M1-10, M1-11 | windows | required | src/web/ |
| M1-13 | D | 6份项目级Skill深度补齐(不增数量) | M1-07, M1-08, M1-09, M1-10, M1-11 | host | required | .agents/skills/ |
| M1-14 | D | 阶段1真实试卷端到端纵向验收与首批黄金样本 | M1-12, M1-13, M1-06c | teacher | required | — |
| M1-15 | D | 阶段1内部试用包与普通办公机首次使用验证 | M1-14 | windows | required | — |

## Wave 5

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M2-01 | B | SQLite单文件题库Schema、哈希媒体库与在线备份恢复 | M1-14 | none | required | src/bank/storage/ |
| M2-02 | B | 闭合词表(绑定版本广州元数据)与中文短词/符号检索 | M1-14 | none | required | src/bank/search/ |
| M2-03 | B | 用中沉淀入库、Excel台账双向同步与三类权限过滤 | M2-01, M2-02 | windows | required | src/bank/sync/ |
| M2-04 | B | 长期题库三层科学选题与无AI规则兜底验收 | M2-03 | teacher | required | — |

## Wave 6

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M3-01 | D | 学生历史私密目录隔离核查与数据模型落地 | M1-00 | windows | required | src/scores/schema/ |
| M3-02 | D | Excel原生图表生成路线独立实证 | M0-04 | office | required | — |
| M3-03 | D | 学校成绩表导入、标准化历史趋势与小题得分率报表 | M1-00, M3-01, M3-02, M1-12 | office | required | src/scores/engine/ |
| M3-04 | D | 学生历史、恢复与版本化聚合出口真值验收 | M3-03, M1-14 | teacher | required | — |

## Wave 7

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M4-01 | C | 轻量资产包构建与版本兼容清单 | M1-14 | none | required | src/asset-pack/ |
| M4-02 | C | Inno Setup用户态安装器与便携ZIP打包(含M1-M3完整套件) | M1-14, M2-04, M3-04, M4-01, M4-03 | windows | required | installer/ |
| M4-03 | B | 升级不覆盖迁移、同事题库导入冲突预览与显式导出 | M2-03 | windows | required | src/bank/migration/ |
| M4-04 | D | 干净非开发者办公机与校内同行独立试用验收 | M4-01, M4-02, M4-03 | teacher | required | — |

## 派发与交付约定

- 每张卡同时读取steps/acceptance/fallback/launch_gate/stop_condition及完整写集，报告沿用templates/task-report.md。
- M1-00额外拥有根配置和CLI；公共文件后续均由整合者接入。M0-07更新裁决由整合者负责。
- M1-07/11以公式语义完整为生产完成前置；固定样例允许并行开发，不豁免正式完成依赖。
- M1-06c为条件接入，实验必须done且路线采纳；跳过则PDF尚不支持。M1-15仅为M1内部试用，不宣称稳定完整版。
- M1-11/M2-03明确承担无AI规则实现和题库接入；M3-03承担聚合导出与历史恢复，M3-04不夹带实现。
- 完整发行在最终合并版本重新构建；M4-04核对实际发行物哈希与数据恢复。
- 校验器 `tools/check_plan.py` 现已校验 DAG、`owned_paths`/`test_scope`（大小写不敏感互斥、盘符拦截与 `.gitignore` 冲突）及条件链规则（`conditional` 下游须 `conditional` 前置为 `done`）；但实际写入隔离、运行时资源锁与执行授权仍由协调者人工把关。

## 授权与审查修复承接
- 当前授权边界与停止点统一见 `START_HERE.md` 与 `DECISIONS.md`（D20–D28），本文件不重复维护授权全文。
- 全部 37 项产品任务仍 `pending`；审查修复均通过既有任务卡承接（不新增任务编号）：`M0-03` 依赖 `M0-04` 先行验证 COM 防误杀，并承接默认公式链 Word/PPT 双端证据（含 PowerPoint `mc:AlternateContent` 编辑态、Pandoc `embed_data_files`/`--sandbox` 与非 VBA 的 OLE 路线对照）；`M0-07` 接入条件前置 `M0-05`/`M0-06`、`M1-14` 接入条件前置 `M1-06c`、`M4-02` 补齐 `M4-01` 资产包前置；`M0-04`/`M1-04`/`M1-03` 承接 DOCX 静态外链、`DDE/DDEAUTO/LINK`、链接型 OLE、伪装宏/ActiveX 拦截与旧 `.doc` 信任门禁；`M1-00` 明确 Node 24 原生 TS `erasableSyntaxOnly` 与 `tsc --noEmit`；`M1-12` 补强 `127.0.0.1` 单栈、`Sec-Fetch-Site` 与严格 CSP/XSS 防线；`M2-03`/`M3-03` 补齐 OWASP Excel 公式注入防护；`M3-01` 补齐 Windows 三层云同步检测（含 `CfGetSyncRootInfoByPath`）。
