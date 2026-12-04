# 多 AI 并行执行与合并协议（V7.0 基线）

## 1. 并行编排原则
- **先立脚手架、再放开并行**：Wave 0 须经 `M0-07` 汇总裁决并获编码授权，先由 `M1-00` 建立统一 `package.json`、`tsconfig.json`、`src/shared/` 与 CLI 骨架，再展开 Wave 2+ 多泳道并行开发。
- **独立 worktree + 双写集互斥**：每个并行 Agent 在独立分支/worktree 工作（例如 `git worktree add ../taw-M1-01 -b feat/M1-01`），仅写入协调者核对后的 `owned_paths`（含报告目录和模块目录；`code_scope` 为单目录兼容摘要）；公共文件（`DECISIONS.md`、`docs/`、`plan/`、`package.json`、`tsconfig.json`、`src/shared/`）统一由整合者合并。`tools/check_plan.py` 已静态校验 `code_scope`/`owned_paths`/`test_scope` 的大小写不敏感并行互斥、禁止盘符/越界路径及路径段尾点/空格别名，并确认非 `runs/` 路径不命中 `.gitignore`；但实际运行时文件写入隔离与锁仍须由独立 worktree 与协调者把关。
- **按泳道派发**：
  - **Agent A（提取与公式）**：负责 `Lane A`（`M0-02/03/05/06` → `M1-03` → `M1-06a/06b` 及条件 `M1-06c`）。其中 `M1-06a`（纯逻辑）与 `M1-06b`（`office`）解耦，代码可用共享样例提前开发。
  - **Agent B（内核、选题与题库）**：负责 `Lane B`（`M1-00` → `M1-01/02` → `M1-07/11` → `M2-01..04` → `M4-03`）；跨泳道等待：`M1-07`/`M1-11` 正式完成须等待 Lane A 的 `M1-06b` 语义完整证据。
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

## 4. 任务卡字段、条件门控与逐波整合
- **任务卡核对**：派发前核对目标/排除项、输入 commit 与获准样例、`owned_paths`、`test_scope`、`integration_requests`、`resource_notes`、`launch_gate` 与 `stop_condition`。任务内 `status` 为 `pending` 模板，运行状态以 `--status` 外部文件为准。
- **共享样例与公共文件**：并行开发共用 `M1-00` 冻结样例，但提前使用样例的编码不得标 `done` 或宣称真实能力通过。公共配置、CLI、锁文件与共享类型仅由整合者合并（请求放本任务报告目录），模块测试优先放各自 `test_scope`。
- **条件任务与真机前置**：`M0-05` 真机阶段须先过 `M0-04`；`M1-06c` 须 `M0-06=done` 且路线采纳才启动；未采纳的条件任务（`M0-05`/`M0-06`/`M1-06c`）须显式标记 `skipped/deferred` 后才放行 `M0-07`/`M1-14`。
- **关键验收节点**：`M1-14a` 为 M1A 快轨纵向验收（仅等 `M1-08`/`M1-09`）；`M1-15` 仅早测 M1 轻量便携包；`M4-02` 在 `M1-14`/`M2-04`/`M4-01`/`M4-03` 完成后对最终合并版本重建，`M4-04` 核对同一发行物哈希。授权边界统一见 `START_HERE.md` 与 `DECISIONS.md`。
