# 实施任务清单（由 plan/tasks.json 自动生成，共 38 项）

> 本文件由 `python tools/render_tasks_md.py` 从唯一机器真源 `plan/tasks.json` 自动生成，请勿手工修改。校验漂移运行 `python tools/render_tasks_md.py --check`。

全部产品任务仍为 `pending`；当前授权边界与停止点见 `START_HERE.md` 与 `DECISIONS.md`（D20及后续裁决）。Wave 为里程碑分组，实际就绪以 `depends_on`、`python tools/check_plan.py --status <状态文件>` 及协调者人工核对 `launch_gate` 为准。

四泳道：A 提取与公式；B 内核/选题/题库；C 排版/预览/分发；D 成绩/Skill/验收。`code_scope` 仅作单目录兼容摘要，完整写集与接入要求见 `plan/tasks.json` 的 `owned_paths`/`test_scope`/`integration_requests`；资源摘要不替代逐操作排队。

## Wave 0

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M0-01 | D | 真实环境与宿主Skill发现盘点 | — | windows | required | — |
| M0-02 | A | 2026广州中考双版及多源代表卷DOCX只读结构解剖 | — | none | required | — |
| M0-03 | A | 正文MathType OLE转原生OMML路线实测 | M0-02, M0-04 | office | required | — |
| M0-04 | C | MS Office COM防误杀与已开窗口并发护栏实测 | — | office | required | — |
| M0-05 | A | 轻量公式链条件竞测(KaTeX/temml+Office MML2OMML.XSL vs Pandoc) | M0-04 | office | conditional | — |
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
| M1-03 | A | 修补classroom拆题器(ZIP XML前置预检、WMF保留与GDI+代理) | M1-00 | none | required | src/extract/preflight/ |
| M1-04 | C | 封装安全MS Office COM桥(替换无保护Quit) | M1-00 | office | required | src/com/ |
| M1-05 | C | 交付包暂存区校验与原子发布器 | M1-00 | none | required | src/publish/ |

## Wave 3

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M1-06a | A | 双版一致性配对、解析拆分与防泄露剥离(纯逻辑) | M1-01, M1-03 | none | required | src/extract/pairing/ |
| M1-06b | A | 正文MathType OLE转原生OMML接入与真机验证 | M1-01, M1-03, M1-04 | office | required | src/extract/ole/ |
| M1-07 | B | 已选解析卷直入后半链(不限合规来源)与答案精简四层校验 | M1-01, M1-02, M1-06a, M1-06b | host | required | src/answers/ |
| M1-10 | C | 作图题空白底图导出与手绘答案回填模块 | M1-01, M1-02 | none | required | src/drawings/ |
| M1-11 | B | 文件夹多卷精选、相似题聚类、分级图文候选与单题秒换 | M1-01, M1-02, M1-06a, M1-06b | host | required | src/select/ |
| M1-08 | C | Word双轨导出器(R01原位剥离+明确毫米纸型、栏数与手绘占位) | M1-01, M1-04, M1-05, M1-06a, M1-06b, M1-07, M1-10 | office | required | src/render/word/ |
| M1-09 | C | 修补PPTX多图截断、参数化四档分页与错题子集导出 | M1-01, M1-04, M1-05, M1-07, M1-10, M1-06b | office | required | src/render/pptx/ |
| M1-06c | A | 文字PDF条件生产接入与阅读顺序/图题完整性 | M1-01, M1-03, M0-06 | none | conditional | src/extract/pdf/ |

## Wave 4

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M1-12 | C | 单页最小本地预览界面(含剪贴板接力) | M1-08, M1-09, M1-10, M1-11 | windows | required | src/web/ |
| M1-13 | D | 5份活跃项目级Skill深度补齐(原占位已撤出并留存Git历史02083c7) | M1-07, M1-08, M1-09, M1-10, M1-11 | host | required | .agents/skills/ |
| M1-14a | D | 阶段1A已选解析卷直入快轨实战验收与首批黄金样本 | M1-08, M1-09 | teacher | required | — |
| M1-14 | D | 阶段1B完整端到端纵向验收与三路对照裁决 | M1-14a, M1-12, M1-13, M1-06c | teacher | required | — |
| M1-15 | D | 阶段1核心便携试用包与普通办公机首次使用验证 | M1-14 | windows | required | — |

## Wave 5

| ID | 泳道 | 任务 | 前置 | 资源摘要 | 激活 | code_scope |
|---|---|---|---|---|---|---|
| M2-01 | B | SQLite单文件题库Schema、哈希媒体库与在线备份恢复 | M1-14 | none | required | src/bank/storage/ |
| M2-02 | B | 闭合词表(绑定版本广州元数据)与中文短词/符号检索 | M1-14 | none | required | src/bank/search/ |
| M2-03 | B | 用中沉淀入库、单向Excel台账导出与三类权限过滤 | M2-01, M2-02 | windows | required | src/bank/sync/ |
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
| M4-02 | C | 核心教学套件分层分发包(校内轻量便携+对外签名安装器，含M1-M2) | M1-14, M2-04, M4-01, M4-03 | windows | required | installer/ |
| M4-03 | B | 升级不覆盖迁移、同事题库导入冲突预览与显式导出 | M2-03 | windows | required | src/bank/migration/ |
| M4-04 | D | 干净非开发者办公机与校内同行独立试用验收 | M4-01, M4-02, M4-03 | teacher | required | — |

## 派发与交付约定

- 每张任务卡须同时读取 `plan/tasks.json` 的 `steps`、`acceptance`、`fallback`、`launch_gate`、`stop_condition` 及完整写集，报告沿用 `templates/task-report.md`。
- `M1-14a` 为阶段 1A（已选解析卷直入快轨）先行实战验收门禁，不等待 `M1-11`/`M1-12`/`M1-13`/`M1-06c`；`M1-14` 承接阶段 1B 完整验收与三路对照。
- `M3`（学生历史与成绩分析）为独立可选私密模块，`M4-02` 核心教学套件分发包不再被 `M3-04` 阻塞。
- `M1-06c` 为条件接入，必须 `M0-06=done` 且路线采纳才启动；跳过或未验收前入口明确不支持 PDF。
- 校验器 `tools/check_plan.py` 静态校验 DAG、`owned_paths`/`test_scope` 互斥、路径安全与 Git 忽略冲突；实际 worktree 隔离、运行时资源锁与执行授权仍由协调者把关。
