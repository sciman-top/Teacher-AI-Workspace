# 多 AI 并行执行与合并协议（V7.0 基线）

## 1. 并行编排原则
- **先立脚手架、再放开并行**：Wave 0 须经 `M0-07` 汇总裁决并获编码授权，先由 `M1-00` 建立统一 `package.json`、`tsconfig.json`、`src/shared/` 与 CLI 骨架，再展开 Wave 2+ 多泳道并行开发。
- **独立 worktree + 双写集互斥**：每个并行 Agent 在独立分支/worktree 工作（例如 `git worktree add ../taw-M1-01 -b feat/M1-01`），仅写入自己的 `write_scope`（`runs/research/<ID>/`）与 `code_scope`（如 `src/ir/`）；公共文件（`DECISIONS.md`、`docs/`、`plan/`、`package.json`、`tsconfig.json`、`src/shared/`）统一由整合者合并。`tools/check_plan.py` 强制校验任意可并行任务之间不存在重叠的 `code_scope`。
- **按泳道派发**：
  - **Agent A（提取与公式）**：负责 `Lane A`（`M0-02/03/05/06` → `M1-03` → `M1-06a/06b`）。其中 `M1-06a`（纯逻辑）与 `M1-06b`（`office`）解耦，提前解锁 `M1-07` 与 `M1-11`。
  - **Agent B（内核、选题与题库）**：负责 `Lane B`（`M1-00` → `M1-01/02` → `M1-07/11` → `M2-01..04` → `M4-03`）。
  - **Agent C（排版、预览与分发）**：负责 `Lane C`（`M0-04` → `M1-04/05` → `M1-10` → `M1-08/09` → `M1-12` → `M4-01/02`）。
  - **Agent D / 整合者（环境、成绩与验收）**：负责 `Lane D`（`M0-01/07` → `M1-13/14` → `M3-01..04` → `M4-04`）及各波次合并、回归与资源排队。
- **跨阶段提前并行**：`M3-01`（学生历史隔离核查与 Schema）与 `M3-02`（Excel 原生图表实证）仅依赖 `M0-01` / `M0-04`，可在阶段 1 开发期间提前并行；`M3-03` 待 `M1-00`、`M3-01`、`M3-02` 完成后即可启动。

## 2. 资源锁与串行队列
| 资源标识 | 并发策略 | 说明 |
|---|---|---|
| `none` | **完全并行** | 纯代码、纯脚本、纯 Node 单测，无外部资源争用 |
| `windows` | **按目录互斥并行** | 本地读写/打包/浏览器，只要输出目录不重叠即可并行 |
| `host` | **按订阅额度错峰** | 需调用宿主 AI 语义能力，避免同时触发限流 |
| `office` | **严格单机串行** | 同一时刻仅允许 **1 个任务**调用 MS Word / PowerPoint / Excel COM（代码编写与纯结构单测可先并行，仅真机 COM 阶段入队） |
| `teacher` | **集中批次确认** | 凑齐一个波次的异常与验收成果后一次提交，减少打扰 |

## 3. 波次交接与验收纪律
- **运行查就绪**：执行 `python tools/check_plan.py --status <本地状态文件.json>` 获取当前依赖已满足的任务；`required` 前置仅在 `done` 时放行，`blocked` 永远阻断下游（`conditional` 前置允许 `done/skipped/deferred`）。就绪仅作协调参考，不构成自动授权。
- **任务交付包**：每个任务在 `runs/research/<ID>/` 输出 `report.md`（参考 `templates/task-report.md`）与 `metrics.json`（参考 `examples/metrics.json`），记录实际命令、真实证据、失败项、降级方案与未验证边界。
- **失败回滚**：整合者合并前跑通相关单测与 `check_plan.py`；合并失败或回归不通过立即回滚对应 commit，不影响其他泳道进度。
