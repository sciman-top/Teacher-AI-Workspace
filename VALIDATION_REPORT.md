# 基线验证报告（V7.0 规划期）

本报告记录当前最新基线的验证结果、证明边界与已核实的一手环境/文档事实；早期多轮规划修订的逐轮流水账保留在 Git 历史（见 §3 索引），不在此重复堆叠。

## 1. 框架设计收口（2026-12-08，D41）
- **当前模式**：教师要求暂不实操，只完善框架；已撤回 OLE 人工操作请求，OLE 待验证不阻塞设计。未启动 Office、业务编码、依赖安装或部署。
- **本批设计**：产品优先级与最小交互闭环；模块依赖与有限适配边界；运行状态、单写者、过期提交、检查点恢复、所选产物发布、迁移回退；选型状态与未来验证归属；未来任务卡同步。保持原主栈与38项任务，不新增治理系统。
- **D41 基线验证**：`python -B tools/check_plan.py` 38 项有效；`python -B tools/render_tasks_md.py --check` 一致；`python -B -m unittest discover -s tests -v` 49/49 通过；`python -I tools/check_handoff.py examples/handoff.json` 元数据/文件检查通过、图像语义仍待确认；`git diff --check` 通过。
- **证明边界**：下列基线结果证明仓库规划/交接工具，不证明设计全局最优、业务已实现、真实提效或同行可用。未验证能力保持候选，未来实操另行启动。

### 上批规格修复（D40，记录沿革；实操请求由D41撤回）
- **已做**：修正 M1-01/M1-02 公式分轨验收与组卷 Skill 人工覆盖失效；补齐学生卷包内可恢复答案处置和负例规格；M1A 前移一份代表卷成本对照；限定输入结构支持；冻结发行编译 JS 方向与 Node 小版本能力核对；COM 超时改可配置；纠正 README 实验状态。
- **证据纠偏**：KaTeX 228/228 转换、Word 20 条识别、PPT 封装导 PDF 探针分别表述；temml 未测，OLE 原卷整链未完成。原 M0 报告仅补注历史结论边界，本轮未重跑 Office。
- **本轮验证**：`python -B tools/check_plan.py` 38 项有效；`python -B tools/render_tasks_md.py --check` 一致；`python -B -m unittest discover -s tests -v` 49/49 通过。测试证明规划工具与交接校验器，不证明产品防泄露已实现或课堂可用。
- **剩余**：OLE 交互转换、对象映射、回填与真机结果缺失，原请求已撤回并留待未来实操；业务闭环与成本对照尚未执行，不影响当前框架设计完成。无新增依赖、无付费 API、无改原件、无提交。
- **回滚**：按当前精确 Git 差异逐文件回滚；忽略目录 `runs/research/M0-03,M0-05,M0-07/report.md` 只追加证据限定，保留历史观测。

### 上一轮实验验证（2026-12-05，D39，历史观测）
- **本轮范围**：基于产品/架构/技术栈全面评估与首轮 M0 真机实证（`M0-01`–`M0-05` + `M0-07` 预汇总，报告落本地 `runs/research/M0-*/`），落地 D39 架构收敛与减法优化：晋升 `KaTeX/temml (MIT) + 本机 Office16 MML2OMML.XSL` 为默认轻量公式主链（零 220 MB 未签名 Pandoc、零 GPL/LGPL）、公式块收敛为单向分轨契约、R01 增补 Run 级彩色/下划线/表格填答剥离、PPTX 增补分步出答案与得分率角标、剪贴板改分批定界标记、取消高坑 Excel 双向回写、`powershell.exe 5.1` 统一兼容消除 PS7 断层、放弃 `docx` npm 摇摆、极薄 STDIO MCP 前移至阶段 1 后期评估，并重生成 `plan/TASKS.md` 与新增 D39 回归断言。业务编码仍停在 `M0-07` 教师 Go/No-Go 闸门前，未自动 `git commit`。
- **首轮 M0 真机实证摘要（`runs/research/M0-01..05, M0-07`）**：
  - `M0-01`（`PASS`）：Windows 11、`Office 16.0.20625.20142` 自带 `MML2OMML.XSL`/`OMML2MML.XSL`、`powershell.exe 5.1` 原生支持 `System.Drawing` 与 `XslCompiledTransform`、`node.exe v24.12.0` 签名 `Valid (OpenJS Foundation)`、官方 `pandoc.exe 3.8.3` 签名 **`NotSigned`**（`--sandbox -t docx` 退出码 0）。
  - `M0-02`（`PASS`）：`2026广州中考` 双版正文公式 100% 为 `Equation.DSMT4` MathType OLE（学生版 20、解析版 97，`m:oMath=0`，117/117 含 `Equation Native` 流）。
  - `M0-03`（`ADMIT_LIMITED`）：实证 LibreOffice 对照转换 0/20 与 0/97（0%，淘汰）；Word 16.0 确认 `InlineShapes=41 / OLE=20 / OMaths=0`；已装 MathType 本机交互入口待教师桌面 1 分钟点选确认。
  - `M0-04`（`ADMIT_LIMITED`）：PS 5.1 保护教师脏文稿（`intact=True, unsaved=True`）、`UpdateLinksAtOpen` 不污染与 PowerPoint 24 页导 PDF（781 KB、`preserved=True`、残留 0）均通过；实证本机已装 `MathType Commands 2016.dotm` 时 Word 隐藏态 `Documents.Add()`/`ExportAsFixedFormat` 挂起，须 `[ref]0` + 硬超时 + LibreOffice/降级兜底。
  - `M0-05`（`PASS`）：12 年广州中考答案 **228/228（100%）** 经 `KaTeX (MIT) + 本机 MML2OMML.XSL` 通过（单位正体与中文下标准确、反向 `OMML2MML.XSL` 228/228），真实 Word 16.0 识别 **`20/20 OMaths`**、真实 PowerPoint 16.0 `<a14:m><m:oMath>` 导出 782,907 B PDF 零弹窗。
- **基线命令证据**：
  - `python -B tools/check_plan.py`：退出码 0，38 项任务有效，初始就绪 4 项（仅作协调参考）。
  - `python -B tools/render_tasks_md.py --check`：退出码 0，`plan/TASKS.md` 与 `plan/tasks.json` 零漂移。
  - `python -B -m unittest discover -s tests -v`：退出码 0，49/49 通过（含 D39 新增回归断言）。
  - `python -I tools/check_handoff.py examples/handoff.json`：退出码 0。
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
| D33–D34 | `02083c7` | Python 3.9 `Path.open` 兼容、公式人工修改边界、跨仓串味清理、空壳移除与全仓 LF 统一（45/45） |
| D35–D36 | `1620253` | 全仓矛盾纠偏、SSOT 瘦身、5 份 Skill/模板/示例对齐、`check_handoff.py` 加固、打 tag `archive-docs-2026-12` 并移除工作区 `docs/archive/`（47/47） |
| D37 | `f8a458a` | 全仓审计收口：示例自洽化、双写去重、EXPERIMENTS 协议瘦身与旧措辞随迁（48/48） |
| D38 | `e299190` | D37 后独立复核收尾：M1-13 任务卡措辞随迁与 docs/02 mermaid 节点 ID 去冲突（48/48） |
| D39 | 当前工作树 | 全面产品/架构/技术栈优化与首轮 M0-01..M0-05 真机实证落地，晋升 `KaTeX/temml + Office MML2OMML.XSL` 主链与单向分轨公式契约（49/49） |

## 4. 证明边界与回滚
- **当前已获 M0 实证边界**：`M0-01`/`M0-02`/`M0-05` 已在本机完成实测，`M0-03`/`M0-04` 已实证关键对象占比、LibreOffice 淘汰、PowerPoint COM 护栏与 Word MathType 隐藏态阻塞边界；**尚未证明**业务代码实现、已装 MathType 本机交互桌面一次点选转换成功率、PDF 渲染、Excel 原生图表、云同步拦截、非开发者同行办公机安装或完整 Python 3.9 真机运行（本机仅 Python 3.11）。
- **无额外外部副作用**：零新增 npm/pip 依赖、零修改原件、零付费 API 调用；临时 COM 进程均已校验清零。回滚按 Git 历史与当前精确工作树差异执行。
