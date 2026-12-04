# 基线验证报告（V7.0 规划期）

本报告记录当前最新基线的验证结果、证明边界与已核实的一手环境/文档事实；早期多轮规划修订的逐轮流水账保留在 Git 历史（`b0d7472` → `1f22388`），不在此重复堆叠。

## 1. 当前最新验证（2026-12-05，D33–D34）
- **授权与范围**：仅覆盖规划文档、`DECISIONS.md`、`START_HERE.md`、`README.md`、`contracts/`、`plan/`、`tools/`、`tests/` 与仓内冗余/行尾/指针治理；38 项产品任务仍全部 `pending`，未启动 M0/Office 实验、业务编码、新增依赖、付费 API 或自动 `git commit`。
- **关键变更（D33 + D34）**：
  - `tools/render_tasks_md.py`：修复 Python 3.9 不支持 `Path.write_text(newline=...)` 的兼容问题，改用 `Path.open(..., newline='\n')` 并补齐回归测试。
  - 契约与口径纠偏（D33）：禁止人工仅改 OMML 绕过 `latex` 批准（等价同步前 `semantic_ready=false`）；便携 ZIP/脚本不声称免 MOTW/SmartScreen 拦截；`AGENTS.md` 同步全局规则复核至 `9.95`。
  - 仓内清理与去漂移（D34）：移除本报告中误入的 `PhysicsVizLab` 跨仓记录并精简历史流水账；删除零引用空壳 `plan/status.example.json` 与 `quality/README.md`；`README.md`/`START_HERE.md`/`plan/ROADMAP.md`/`plan/PARALLEL.md` 取消硬编码 `D32` 指针并收口 `START_HERE.md` 重复交接段；`DECISIONS.md` 为已覆盖旧条目补充内联覆盖标注；全仓文本行尾统一为 LF（对齐 `.gitattributes`）。
- **基线命令证据**：
  - `python -B tools/check_plan.py`：退出码 0，38 项任务有效，初始就绪 4 项（`M0-01`/`M0-02`/`M0-04`/`M0-06`，仅作协调参考）。
  - `python -B tools/render_tasks_md.py --check`：退出码 0，`plan/TASKS.md` 与 `plan/tasks.json` 零漂移。
  - `python -B -m unittest discover -s tests -v`：退出码 0，45/45 通过。
  - `git diff --check`：退出码 0，全仓无 CRLF/尾空白告警。

## 2. 已核实的一手环境与上游事实（2026-12-03，D30 / D32）
- **公式与 OLE 候选核查**：PyPI 上 `mathtypejx` 不存在、`omml-converter` 0.1.0（MIT）实为 OMML→MathType OLE 反向工具，均已撤回；微软官方文档确认 Word 内置公式转换器支持将多数 MEE/MathType OLE 转为 OfficeMath（Office 2019 / M365 16.0.10730+），`riched20.dll` 导出转换函数；MathType 7.8 的 Convert Equations 目标仅含 OLE 与 translator 文本、不含 OMML；`mtef-go`（Apache-2.0，2020）与 `mathtype_to_mathml`（MIT，2022）长期未维护；LibreOffice bug 33590 仍为 NEW。
- **本机只读环境探查**：`node.exe` 具 OpenJS Foundation 有效签名；PATH 上 pandoc 3.13 位于 `~/.zcode/preinstalled-tools/`（非 jgm 官方发行）；本机已装 MathType 7.8.0.0（含 `LaTeX.tdl`、`MathML3 (m namespace).tdl`）及 Office16 `MML2OMML.XSL`；内存 dry-run 下 `XslCompiledTransform` 可正常输出 `m:oMath`。
- **复用源与上游文档核查**：`classroom-answer-toolkit`（`HEAD=04ea9f5`）中 `export-answer-docx.mjs:211` 与 `export-lesson-pptx.mjs:155` 使用 `spawnSync`，据此确立 HTTP 主循环隔离边界；Pandoc 官方安装页未声明代码签名/镜像，签名与校园网可达性留待 `M1-15` 实测。

## 3. 历史验证轮次索引（详见 Git 历史）
| 阶段 / 裁决 | 对应 Commit | 主要验证里程碑 |
|---|---|---|
| V6.0 基线 | `b0d7472` | 初始仓库与基础校验脚本 |
| D24–D26 | `c7a09f6` | `check_handoff.py` 严格整数类型校验与批准绑定契约（24/24） |
| D27 | `c279415` | `M4-01` 写集迁出忽略区、`check_plan.py` 写集与条件链加固、`.gitattributes`（33/33） |
| D28 | `3f113ef` | Python 3.9 `from __future__ import annotations`、补齐 4 处 DAG 边、安全护栏加固（36/36） |
| D29–D32 | `1f22388` | Git 原生 `check-ignore`、M1A/M1B 切分（38 项）、`render_tasks_md.py`、5 份活跃 Skill、D32 事实修正（44/44） |
| D33–D34 | 当前工作树 | Python 3.9 `Path.open` 兼容、公式人工修改边界、跨仓串味清理、空壳移除与全仓 LF 统一（45/45） |

## 4. 证明边界与回滚
- **当前仅达 `repo_verified`**：所有校验与单测均基于规划数据与合成字节，**不证明**真实试卷解析、Word/PowerPoint 真机 COM 与公式渲染、PDF 渲染、Excel 原生图表、云同步拦截、同行办公机安装或完整 Python 3.9 真机运行（本机仅 Python 3.11/3.13）。
- **无额外外部副作用**：无新增依赖、无外部写入、无付费 API 调用。回滚按 Git 历史与当前精确工作树差异执行。
