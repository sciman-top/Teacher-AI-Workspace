# 多 AI 并行执行与合并协议（V7.0 基线）

## 1. 并行编排原则
- **先立脚手架、再放开并行**：Wave 0 须经 `M0-07` 汇总裁决并获编码授权，先由 `M1-00` 建立统一 `package.json`、`tsconfig.json`、`src/shared/` 与 CLI 骨架，再展开 Wave 2+ 多泳道并行开发。
- **独立 worktree + 双写集互斥**：每个并行 Agent 在独立分支/worktree 工作（例如 `git worktree add ../taw-M1-01 -b feat/M1-01`），仅写入协调者核对后的 `owned_paths`（含报告目录和模块目录；`code_scope` 为单目录兼容摘要）；公共文件（`DECISIONS.md`、`docs/`、`plan/`、`package.json`、`tsconfig.json`、`src/shared/`）统一由整合者合并。`tools/check_plan.py` 已静态校验 `code_scope`/`owned_paths`/`test_scope` 的大小写不敏感并行互斥、禁止盘符/越界路径及路径段尾点/空格别名，并确认非 `runs/` 路径不命中 `.gitignore`；但实际运行时文件写入隔离与锁仍须由独立 worktree 与协调者把关。
- **按泳道派发**：
  - **Agent A（提取与公式）**：负责 `Lane A`（`M0-02/03/05/06` → `M1-03` → `M1-06a/06b`）。其中 `M1-06a`（纯逻辑）与 `M1-06b`（`office`）解耦，代码可用共享样例提前开发；M1-07/11正式完成须等待M1-06b语义完整证据。
  - **Agent B（内核、选题与题库）**：负责 `Lane B`（`M1-00` → `M1-01/02` → `M1-07/11` → `M2-01..04` → `M4-03`）。
  - **Agent C（排版、预览与分发）**：负责 `Lane C`（`M0-04` → `M1-04/05` → `M1-10` → `M1-08/09` → `M1-12` → `M4-01/02`）。
  - **Agent D / 整合者（环境、成绩与验收）**：负责 `Lane D`（`M0-01/07` → `M1-13/14a/14/15` → `M3-01..04` → `M4-04`）及各波次合并、回归与资源排队。
- **跨阶段提前并行**：学生目录核查/模型草案可只读提前研究，M3-01的Schema实现依赖M1-00；M3-02待M0-04且获对应实证授权，Office操作排队。M3-03待其全部前置（含M1-12本地界面底座）完成后启动。wave仅作里程碑分组，不是额外时间锁。

## 2. 资源锁与串行队列
| 资源标识 | 并发策略 | 说明 |
|---|---|---|
| `none` | **完全并行** | 纯代码、纯脚本、纯 Node 单测，无外部资源争用 |
| `windows` | **按目录互斥并行** | 本地读写/打包/浏览器，只要输出目录不重叠即可并行 |
| `host` | **按订阅额度错峰** | 需调用宿主 AI 语义能力，避免同时触发限流 |
| `office` | **严格单机串行** | 同一时刻仅允许 **1 个任务**调用 MS Word / PowerPoint / Excel COM（代码编写与纯结构单测可先并行，仅真机 COM 阶段入队） |
| `teacher` | **集中批次确认** | 凑齐一个波次的异常与验收成果后一次提交，减少打扰 |

## 3. 波次交接与验收纪律
- **运行查就绪**：执行 `python tools/check_plan.py --status <本地状态文件.json>` 获取当前依赖已满足的任务；`required` 前置仅在 `done` 时放行，`blocked` 永远阻断下游；`conditional` 任务依赖的 `conditional` 前置（如 `M1-06c → M0-06`）也必须为 `done` 才放行（`required` 下游依赖 `conditional` 前置时仍允许 `done/skipped/deferred`）。就绪仅作协调参考，不构成自动授权。
- **任务交付包**：每个任务在 `runs/research/<ID>/` 输出 `report.md`（参考 `templates/task-report.md`）与 `metrics.json`（参考 `examples/metrics.json`），记录实际命令、真实证据、失败项、降级方案与未验证边界。
- **失败回滚**：整合者合并前跑通相关单测与 `check_plan.py`；合并失败或回归不通过立即回滚对应 commit，不影响其他泳道进度。

## 4. 可派发任务卡与逐波整合
- 每项核对目标/排除项、输入commit与获准样例、依赖接口、owned_paths、test_scope、integration_requests、最低证据及stop_condition。code_scope只是现有单目录兼容视图，不是完整写权限；任务内status为pending模板，运行状态以--status外部文件为准。
- 并行开发共用M1-00最小版本/来源/semantic_ready/失效样例。生产完成按depends_on等待完整模块；提前使用样例的编码不得标记任务done或真实能力通过。
- 公共配置、CLI、锁文件与共享类型只由整合者修改；请求放本任务报告目录，整合者逐波接入并记录合并后commit与最低调用证据。新增依赖必须核对许可/分发边界。模块测试优先放各自声明的__tests__/，公共集成测试归整合者。
- resource是摘要，resource_notes列逐操作约束。纯代码可并行，Office只在实际打开/转换/打印/放映时串行；教师与宿主资源另排队，不能以windows/teacher标签豁免Office锁。新资源需求先登记，不越界执行。
- 所有 `owned_paths` 与 `test_scope` 均由 `tools/check_plan.py` 静态拦截盘符/越界/通配符/大小写不敏感冲突与 Git 忽略规则冲突（Git 原生批量解析，含嵌套目录、文件规则与否定规则；`runs/` 报告目录保留例外，Git 不可用则失败）；但静态检查不替代实际 worktree 隔离或运行时写入权限控制。
- `M0-05` 的 Office 真机阶段须先完成 `M0-04` 安全实证；已纳入 DAG，纯结构研究不据此获得 Office 启动授权。
- `M1-06c` 必须 `M0-06=done` 且路线采纳才启动（`check_plan.py` 已在 `M0-06` 为 `skipped/deferred` 时阻断其就绪）；`M0-07` 与 `M1-14` 已接入对应条件前置（`M0-05`/`M0-06` 与 `M1-06c`），未采纳时须显式标记 `skipped/deferred` 后放行主线，防止运行中或阻塞的条件任务被绕过。任何支持 PDF 的正式发行都要关联其验收证据。
- `M1-14a` 为阶段 1A 快轨纵向验收（仅依赖 `M1-08`/`M1-09`，不等待 `M1-11`/`M1-12`/`M1-13`/`M1-06c`），先用真实已选解析卷跑通核心交付并沉淀首批黄金样本；`M1-14` 在此基础上完成阶段 1B 完整验收与三路对照。
- `M1-15` 用于早期内部试用（核心极简便携包 + 首次启动/SmartScreen 与外置工具签名/哈希核验引导早测）；核心教学套件完整发行由 `M4-02` 在 `M1-14/M2-04/M4-01/M4-03` 完成后对最终合并版本重建（不再被独立可选的 `M3-04` 阻塞），`M4-04` 验收同一发行物哈希。
- 当前授权边界与停止点统一见 `START_HERE.md` 与 `DECISIONS.md`（D20 及后续裁决），全部 38 项产品任务仍 `pending`，本文件不重复维护授权正文；`plan/TASKS.md` 由 `python tools/render_tasks_md.py` 从 `plan/tasks.json` 自动生成。
