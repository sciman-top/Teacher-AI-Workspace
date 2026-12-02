# V7.0 基线自检报告（2026-12-02）

## 已实际完成（仅限文档、契约、计划 DAG 与校验脚本，未进入业务编码）
- 完成 V7.0 设计基线全仓收口（`DECISIONS.md` D01–D19、`AGENTS.md`、`START_HERE.md`、`README.md`、`docs/01`–`09`、`contracts/README.md`、`workflows/RECIPES.md`、`templates/layouts.md`、`plan/`），并将 6 份历史讨论与评审草案登记为只读档案。
- `python tools/check_plan.py` 通过：**35 项任务（Wave 0–7）**，依赖 DAG 无环、无 Wave 逆序、无并行 `code_scope` 重叠，`required` 前置被 `blocked` 时自动阻断下游；初始就绪为 Wave 0 项（`M0-01/02/04/05/06`，仅作协调参考，不构成授权）。
- `python -m unittest discover -s tests -v` 通过：**21/21 OK**（本机 Windows，Python 3.11.9），覆盖依赖循环、重复 ID、未知依赖、写集、`lane/resource` 枚举、Wave 顺序、并行 `code_scope` 冲突、`blocked` 阻断、Skill 元数据与交接格式校验。
- 已完成本地 Git 初始化与三次清晰快照提交（V6.0 原始基线 `b0d7472` → V7.0 初版收口 `82bc33d` → 本次全仓对齐与并行加固提交），可随时回滚。

## 明确未完成与准入边界（请勿误读为已生产可用）
- **0 行业务代码**：尚未启动 `M1-00` 工程脚手架与任何 M1–M4 业务模块编码。
- **0 项 M0 实证已验收**：尚未获准正式执行 `M0-01`–`M0-07`（正文 MathType OLE 转原生 OMML 路线、Office COM 已开窗口防误杀、轻量公式链 `temml`+`mathml2omml` 竞测、文字 PDF `pdfjs-dist` 精度均待实测）。
- **合成字节测试边界**：`tests/test_bootstrap.py` 中的 `HandoffTest` 仍使用合成字节，不验证真实 PDF/PNG、公式语义、MS Office 渲染或安全隔离。
- **未执行外发与实机验收**：尚未在干净非开发者办公机验证安装器、升级迁移、学生历史私密目录云同步核查及同行独立试用。
