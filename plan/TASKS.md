# 细化实施计划与 AI 并行任务清单（V7.0 基线，共 32 项）

本清单与 `plan/tasks.json` 严格同步（`plan/tasks.json` 为唯一机器可读 DAG 源）。任务按 **4 条并行泳道（Lane A/B/C/D）× 7 个波次（Wave 0–6）** 划分，每项具备独立写集 `runs/research/<ID>/`、明确输入/输出/验收与降级，可直接派发给多个 AI 在独立 worktree 并行执行。

- **Lane A（提取与公式）**：DOCX/PDF 解剖、正文 OLE 转原生 OMML、拆题器修补、双版配对
- **Lane B（内核、选题与题库）**：双轨 IR、三层状态与批准失效、答案精简、多卷精选、SQLite 题库与升级迁移
- **Lane C（排版、预览与分发）**：安全 Office COM 桥、Word/PPTX 导出、手绘回填、单页预览、资产包与安装器
- **Lane D（成绩、Skill 与验收）**：环境盘点、6 份 Skill 补深、学生历史与成绩分析、纵向与同行验收

> **资源锁规则**：`none` / `windows` 可多路并行；`host` 按订阅额度排队；`office`（真实 MS Office COM）**严格单机串行**；`teacher` 集中批次确认。

## Wave 0（阶段 0：真实样本与边界实证 — 可 5 路并行，其中 Office 串行）
| ID | 泳道 | 任务 | 前置 | 资源 | 激活 |
|---|---|---|---|---|---|
| M0-01 | D | 真实环境与宿主 Skill 发现盘点 | — | windows | required |
| M0-02 | A | 2026 广州中考双版 DOCX 只读结构解剖 | — | none | required |
| M0-03 | A | 正文 MathType OLE 转原生 OMML 路线实测 | — | office | required |
| M0-04 | C | MS Office COM 防误杀与已开窗口并发护栏实测 | — | office | required |
| M0-05 | A | 轻量公式链条件竞测（`temml`+`mathml2omml` vs Pandoc） | — | windows | conditional |
| M0-06 | A | 文字型 PDF 提取与坐标还原基线测试（`pdfjs-dist`） | — | none | conditional |

## Wave 1（阶段 1 底座 — 5 项全互斥，可 5 路并行）
| ID | 泳道 | 任务 | 前置 | 资源 | 激活 |
|---|---|---|---|---|---|
| M1-01 | B | 任务快照与双轨 IR Schema 及读写模块 | M0-01, M0-02 | none | required |
| M1-02 | B | 三层内容状态（`source/ai_draft/teacher_override`）与版本失效引擎 | M0-02 | none | required |
| M1-03 | A | 修补 `classroom` 拆题器（WMF/EMF 保留与黄灯预检） | M0-02 | none | required |
| M1-04 | C | 封装安全 MS Office COM 桥（替换无保护 `Quit()`） | M0-04 | office | required |
| M1-05 | C | 交付包暂存区校验与原子发布器 | M0-01 | none | required |

## Wave 2（阶段 1 核心功能 — 按 A/B/C 泳道 3–4 路并行，Office 串行）
| ID | 泳道 | 任务 | 前置 | 资源 | 激活 |
|---|---|---|---|---|---|
| M1-06 | A | 正文 OLE 转换接入与学生版/解析版配对引擎 | M0-03, M1-01, M1-03, M1-04 | office | required |
| M1-07 | B | 学科网已选解析卷直入后半链与答案精简四层校验 | M1-01, M1-02, M1-06 | host | required |
| M1-08 | C | Word 三件套导出器（学生卷/精简答案/原解析 DOCX+PDF） | M1-01, M1-04, M1-05, M1-06 | office | required |
| M1-09 | C | 修补 PPTX 多图截断（`figures[0..n]`）与参数化主题槽四档分页 | M1-01, M1-05, M1-07 | office | required |
| M1-10 | C | 作图题占位与手绘答案回填模块（仅裁白边缩放） | M1-01, M1-02 | none | required |
| M1-11 | B | 文件夹多卷精选、分级图文候选与单题秒换 | M1-01, M1-02, M1-06 | host | required |

## Wave 3（阶段 1 入口整合与纵向验收 — M1-12 与 M1-13 并行后汇入 M1-14）
| ID | 泳道 | 任务 | 前置 | 资源 | 激活 |
|---|---|---|---|---|---|
| M1-12 | C | 单页最小本地预览界面（含剪贴板接力） | M1-08, M1-09, M1-10, M1-11 | windows | required |
| M1-13 | D | 6 份项目级 Skill 深度补齐（不增数量） | M1-07, M1-11 | none | required |
| M1-14 | D | 阶段 1 真实试卷端到端纵向验收与首批黄金样本 | M1-12, M1-13 | teacher | required |

## Wave 4（阶段 2：长期题库与科学选题 — M2-01 与 M2-02 并行）
| ID | 泳道 | 任务 | 前置 | 资源 | 激活 |
|---|---|---|---|---|---|
| M2-01 | B | SQLite 单文件题库 Schema、哈希媒体库与在线备份恢复 | M1-14 | none | required |
| M2-02 | B | 闭合词表（清洗后广州元数据）与中文短词/符号检索 | M1-14 | none | required |
| M2-03 | B | 用中沉淀入库、Excel 台账双向同步与三类权限过滤 | M2-01, M2-02 | windows | required |
| M2-04 | B | 长期题库三层科学选题与无 AI 规则兜底验收 | M2-03 | teacher | required |

## Wave 5（阶段 3：学生历史与成绩分析 — M3-01/M3-02 可提前与阶段 1/2 并行）
| ID | 泳道 | 任务 | 前置 | 资源 | 激活 |
|---|---|---|---|---|---|
| M3-01 | D | 学生历史私密目录隔离核查与数据模型落地 | M0-01 | windows | required |
| M3-02 | D | Excel 原生图表生成路线独立实证（禁用 `exceljs` 模板往返） | M0-04 | office | required |
| M3-03 | D | 学校成绩表导入、历史趋势与小题得分率报表 | M3-01, M3-02 | windows | required |
| M3-04 | D | 成绩模块真值验收与可选选题汇总联动 | M3-03, M1-14 | teacher | required |

## Wave 6（阶段 4：打包分发与同行试用 — M4-01/M4-02/M4-03 三路并行后汇入 M4-04）
| ID | 泳道 | 任务 | 前置 | 资源 | 激活 |
|---|---|---|---|---|---|
| M4-01 | C | KB 级资产包构建与版本兼容清单 | M1-14 | none | required |
| M4-02 | C | Inno Setup 用户态安装器与便携 ZIP 打包 | M1-14, M2-03 | windows | required |
| M4-03 | B | 升级不覆盖迁移、同事题库导入冲突预览与显式导出 | M2-03 | windows | required |
| M4-04 | D | 干净非开发者办公机与校内同行独立试用验收 | M4-01, M4-02, M4-03 | teacher | required |
