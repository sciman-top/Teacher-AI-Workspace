# 并行任务清单

每项是独立实验/交付，不是必须开发的功能。conditional 仅在缺口、成本及权限裁决后激活。依赖研究任务的终态可为 done/blocked/deferred/skipped，整合者需审查证据及是否足够；程序就绪不等于授权。独立业务无需等待M1-18总复盘，可在本业务证据充分后启动。M2/M3不能因为上游blocked就自动获得准入。

| ID | 任务 | 前置 | 资源 | 激活 |
|---|---|---|---|---|
| M0-01 | 真实环境盘点 | — | windows | required |
| M0-02 | 样本与许可 | — | teacher | required |
| M0-03 | 个人规范及原生模板 | — | teacher | required |
| M0-04 | 项目级Skills宿主实测 | — | host | required |
| M0-05 | 独立离线安全验证 | — | windows | required |
| M0-06 | 对照实验准则 | — | none | required |
| M1-01 | WorkBuddy直接抽题 | M0-01, M0-02, M0-06 | office | required |
| M1-02 | Codex直接抽题 | M0-01, M0-02, M0-06 | office | required |
| M1-03 | Antigravity直接抽题 | M0-01, M0-02, M0-06 | office | required |
| M1-04 | 其他Agent抽题基线 | M0-02, M0-06 | host | required |
| M1-05 | TeacherDB试用 | M0-01, M0-02, M0-06 | windows | required |
| M1-06 | ZhiTi试用 | M0-01, M0-02, M0-06 | windows | required |
| M1-07 | ExamSplit试用 | M0-01, M0-02, M0-06 | windows | required |
| M1-08 | 文档清洗与原生提取 | M0-01, M0-02 | office | required |
| M1-09 | Word有限模板试验 | M0-01, M0-02, M0-03, M0-06 | office | required |
| M1-10 | PPT有限模板及PPT Master | M0-01, M0-02, M0-03, M0-06 | office | required |
| M1-11 | 旧PPT局改保真 | M0-01, M0-02, M0-06 | office | required |
| M1-12 | 视觉验收Skills横测 | M0-01, M0-02, M0-06 | office | required |
| M1-13 | 题库索引与开放导出 | M0-02, M1-05, M1-06 | none | required |
| M1-14 | AI组卷对照 | M0-02, M0-03, M0-06, M1-13 | teacher | required |
| M1-15 | 离线成绩名册基线 | M0-01, M0-05, M0-06 | windows | required |
| M1-16 | 动画与媒体复用试验 | M0-01, M0-02 | windows | required |
| M1-17 | 资源检索与教研试验 | M0-02, M0-06 | none | required |
| M1-18 | 第一轮技术裁决 | M1-01, M1-02, M1-03, M1-04, M1-05, M1-06, M1-07, M1-08, M1-09, M1-10, M1-11, M1-12, M1-13, M1-14, M1-15, M1-16, M1-17 | teacher | required |
| M2-01 | 抽题工作流固化 | M1-01, M1-02, M1-03, M1-04, M1-05, M1-06, M1-07, M1-08 | none | required |
| M2-02 | 外部裁切文件交接 | M2-01, M1-05, M1-06, M1-07 | none | required |
| M2-03 | 最小审校GUI原型 | M2-02 | windows | conditional |
| M2-04 | 有限自动切题规则 | M2-01 | none | conditional |
| M2-05 | Word原生模板沉淀 | M1-09 | office | required |
| M2-06 | PPT原生模板沉淀 | M1-10 | office | required |
| M2-07 | 最小保真及布局检查 | M1-12 | none | conditional |
| M2-08 | 标签规范与索引维护 | M1-13 | none | required |
| M2-09 | 智能组卷流程 | M2-08, M1-14, M2-05 | teacher | required |
| M2-10 | 离线高频教务工具 | M1-15 | windows | conditional |
| M2-11 | 项目级Skill与经验维护 | M0-04, M0-03 | none | required |
| M2-12 | 资源/教研/动画复用 | M1-16, M1-17 | none | conditional |
| M2-13 | 专用API小试 | M2-01 | host | conditional |
| M3-01 | 完整抽题到讲评纵向验证 | M2-01, M2-02, M2-05, M2-06, M2-11 | office | required |
| M3-02 | 智能组卷纵向验证 | M2-09, M2-11 | teacher | required |
| M3-03 | 轻量QA与演进验证 | M2-11, M3-01 | none | required |
| M3-04 | 普通教师小规模试用 | M3-01, M3-02 | teacher | required |
| M3-05 | 阶段复盘和新版基线 | M1-18, M3-03, M3-04 | teacher | required |

## M0-01 真实环境盘点
- 前置：无；资源：windows；激活：required。
- 执行：记录Windows、Office/WPS、权限、字体、屏幕、Agent版本与额度；用合成文档测试打开。
- 交付：环境表，以及 report.md、metrics.json，写入 `runs/research/M0-01/`。
- 验收：能列出可运行/未知/不可运行，附版本证据。
- 降级/停止：无环境则保留待验证，不假定成功。

## M0-02 样本与许可
- 前置：无；资源：teacher；激活：required。
- 执行：按DOCX普通/浮动/旧DOC公式/文字PDF/扫描/PPT动画分类；先挑获准真实样本；保存本地hash。
- 交付：样本清单，以及 report.md、metrics.json，写入 `runs/research/M0-02/`。
- 验收：至少每个高频类有代表样本或明确缺口；无敏感泄漏。
- 降级/停止：仅合成样本做环境测试；不能生产准入。

## M0-03 个人规范及原生模板
- 前置：无；资源：teacher；激活：required。
- 执行：从教师满意成果提取个人Word/PPT规则；确认课堂与打印区别。
- 交付：规范与模板候选，以及 report.md、metrics.json，写入 `runs/research/M0-03/`。
- 验收：教师确认少量有效模板或标待定。
- 降级/停止：使用本包规格草稿，不虚称确认。

## M0-04 项目级Skills宿主实测
- 前置：无；资源：host；激活：required。
- 执行：各宿主项目级发现、显式调用、脚本权限、非项目不生效；测手工交接。
- 交付：宿主矩阵，以及 report.md、metrics.json，写入 `runs/research/M0-04/`。
- 验收：至少一个主宿主可读统一Skill；记录各自限制。
- 降级/停止：普通文件手动引用，不建同步平台。

## M0-05 独立离线安全验证
- 前置：无；资源：windows；激活：required。
- 执行：使用合成数据检查独立目录/账号、外网阻断、缓存和越权；核对学校政策。
- 交付：隔离证据，以及 report.md、metrics.json，写入 `runs/research/M0-05/`。
- 验收：无授权联网Agent不可见原始学生域；证据真实。
- 降级/停止：不开展真实学生数据任务。

## M0-06 对照实验准则
- 前置：无；资源：none；激活：required。
- 执行：定义同样本A/B/C/D、计时、严重缺陷及停止规则；确定预算。
- 交付：冻结首轮评分口径，以及 report.md、metrics.json，写入 `runs/research/M0-06/`。
- 验收：口径在测试前确定，成本与未知值明确。
- 降级/停止：少量探索不作为准入。

## M1-01 WorkBuddy直接抽题
- 前置：M0-01, M0-02, M0-06；资源：office；激活：required。
- 执行：不加项目Skill，抽指定题、图、答案，生成Word/PPT；验证内容及实际渲染。
- 交付：同样本成果与指标，以及 report.md、metrics.json，写入 `runs/research/M1-01/`。
- 验收：有可比较真实成果、人工时间、失败记录。
- 降级/停止：额度或权限不足记blocked。

## M1-02 Codex直接抽题
- 前置：M0-01, M0-02, M0-06；资源：office；激活：required。
- 执行：同M1-01任务；记录原生对象/脚本能力。
- 交付：同样本成果与指标，以及 report.md、metrics.json，写入 `runs/research/M1-02/`。
- 验收：同一评价口径，不把模型品牌当胜负。
- 降级/停止：无宿主则blocked。

## M1-03 Antigravity直接抽题
- 前置：M0-01, M0-02, M0-06；资源：office；激活：required。
- 执行：同一材料及目标；记录视觉与工具表现。
- 交付：同样本成果与指标，以及 report.md、metrics.json，写入 `runs/research/M1-03/`。
- 验收：同样本评分，记录额度。
- 降级/停止：无宿主则blocked。

## M1-04 其他Agent抽题基线
- 前置：M0-02, M0-06；资源：host；激活：required。
- 执行：优先已可用1-2个；文件交接与执行能力区分。
- 交付：ChatGPT/ZCode/DSH等对照，以及 report.md、metrics.json，写入 `runs/research/M1-04/`。
- 验收：同样本、输出/时间/失败均记录。
- 降级/停止：不为比较另购订阅。

## M1-05 TeacherDB试用
- 前置：M0-01, M0-02, M0-06；资源：windows；激活：required。
- 执行：安装前核许可、联网；试识题、原卷对照、异常、人工框选、导出图/标签/答案。
- 交付：复用裁决建议，以及 report.md、metrics.json，写入 `runs/research/M1-05/`。
- 验收：真实完成至少一套抽题交接或记录缺口；区分在线/本地。
- 降级/停止：不全量整合，改用其他候选。

## M1-06 ZhiTi试用
- 前置：M0-01, M0-02, M0-06；资源：windows；激活：required。
- 执行：试精确框选/跨页、原图ZIP、Word/PPT、编号与接续；观察操作成本。
- 交付：复用裁决建议，以及 report.md、metrics.json，写入 `runs/research/M1-06/`。
- 验收：可比较人工修正及导出完整性。
- 降级/停止：仅吸收交互思想。

## M1-07 ExamSplit试用
- 前置：M0-01, M0-02, M0-06；资源：windows；激活：required。
- 执行：试文字PDF/扫描/跨栏、源坐标及高清裁切；检查依赖许可。
- 交付：复用裁决建议，以及 report.md、metrics.json，写入 `runs/research/M1-07/`。
- 验收：输出实际图与边界错误；比较净时间。
- 降级/停止：只参考算法，或原生PDF人工裁切。

## M1-08 文档清洗与原生提取
- 前置：M0-01, M0-02；资源：office；激活：required。
- 执行：测试普通/浮动DOCX、旧DOC公式；源hash/原渲染，对照工作副本。
- 交付：预处理证据，以及 report.md、metrics.json，写入 `runs/research/M1-08/`。
- 验收：无静默丢图/公式；不支持明确标注。
- 降级/停止：保留原貌/原应用。

## M1-09 Word有限模板试验
- 前置：M0-01, M0-02, M0-03, M0-06；资源：office；激活：required。
- 执行：用Agent直接与原生模板/docxtpl对比普通题、图文、实验题。
- 交付：模板实测报告，以及 report.md、metrics.json，写入 `runs/research/M1-09/`。
- 验收：真实Word/WPS渲染，图文保真、无占位符、净时间。
- 降级/停止：原生Office手工局调。

## M1-10 PPT有限模板及PPT Master
- 前置：M0-01, M0-02, M0-03, M0-06；资源：office；激活：required。
- 执行：对比直接Agent/模板/PPT Master，新建图文及一题一页；实际放映。
- 交付：PPT实测报告，以及 report.md、metrics.json，写入 `runs/research/M1-10/`。
- 验收：内容准确、可读、可编辑要求满足，时间可比较。
- 降级/停止：仅模板或直接Agent。

## M1-11 旧PPT局改保真
- 前置：M0-01, M0-02, M0-06；资源：office；激活：required。
- 执行：使用动画、媒体、备注样本，白名单改动与实际播放对照。
- 交付：局改可行边界，以及 report.md、metrics.json，写入 `runs/research/M1-11/`。
- 验收：未改部分无意外变化；播放测试证据。
- 降级/停止：手工Office局改；不重排。

## M1-12 视觉验收Skills横测
- 前置：M0-01, M0-02, M0-06；资源：office；激活：required。
- 执行：比较visual-qa/PPT Master/Office Skills，少量真实成功及失败图；测漏检误报。
- 交付：QA短名单，以及 report.md、metrics.json，写入 `runs/research/M1-12/`。
- 验收：说明每种适用范围、视觉证据、成本及盲区。
- 降级/停止：仅原生渲染+个人清单。

## M1-13 题库索引与开放导出
- 前置：M0-02, M1-05, M1-06；资源：none；激活：required。
- 执行：验证题干图答案/标签来源、导出恢复；测中文章节词和短词检索。
- 交付：数据可移植报告，以及 report.md、metrics.json，写入 `runs/research/M1-13/`。
- 验收：抽样还原题图答案与ID；不强绑数据库。
- 降级/停止：JSONL+素材文件。

## M1-14 AI组卷对照
- 前置：M0-02, M0-03, M0-06, M1-13；资源：teacher；激活：required。
- 执行：同一题库/目标，对比直接Agent与标签+Skill；AI选题排序、程序检查数量总分。
- 交付：组卷基线与检查清单，以及 report.md、metrics.json，写入 `runs/research/M1-14/`。
- 验收：教师判断教学价值；硬约束无错误，答案状态清楚。
- 降级/停止：手动选题+Agent排版。

## M1-15 离线成绩名册基线
- 前置：M0-01, M0-05, M0-06；资源：windows；激活：required。
- 执行：合成同名、缺考、重复、学号错误；比较现有Excel/脚本。
- 交付：离线对照，以及 report.md、metrics.json，写入 `runs/research/M1-15/`。
- 验收：结果对照人工真值，错误不写入；无外传。
- 降级/停止：保持现有Excel。

## M1-16 动画与媒体复用试验
- 前置：M0-01, M0-02；资源：windows；激活：required。
- 执行：获准既有HTML案例小改，Playwright状态测试；FFmpeg/现成剪辑一次。
- 交付：复用报告，以及 report.md、metrics.json，写入 `runs/research/M1-16/`。
- 验收：实际运行，方向/状态/交互明确；无自研引擎。
- 降级/停止：原浏览器/现有工具。

## M1-17 资源检索与教研试验
- 前置：M0-02, M0-06；资源：none；激活：required。
- 执行：用现有Agent检索真实获准小目录，比较索引需要，产引用可核实摘要。
- 交付：检索及教研样例，以及 report.md、metrics.json，写入 `runs/research/M1-17/`。
- 验收：来源可查、净耗时记录。
- 降级/停止：文件名和人工目录。

## M1-18 第一轮技术裁决
- 前置：M1-01, M1-02, M1-03, M1-04, M1-05, M1-06, M1-07, M1-08, M1-09, M1-10, M1-11, M1-12, M1-13, M1-14, M1-15, M1-16, M1-17；资源：teacher；激活：required。
- 执行：综合研究结果含blocked/deferred，经教师讨论；优先B/C、明确差距。
- 交付：主备路线、准入和更新路线图，以及 report.md、metrics.json，写入 `runs/research/M1-18/`。
- 验收：逐任务选择准入/简化/暂缓；无证据不标可用。
- 降级/停止：只交付最成熟纵向路线。

## M2-01 抽题工作流固化
- 前置：M1-01, M1-02, M1-03, M1-04, M1-05, M1-06, M1-07, M1-08；资源：none；激活：required。
- 执行：在胜出路线加入Profile/保真/主备；同样本与独立样本比较。
- 交付：已限定验证的Skill及成果，以及 report.md、metrics.json，写入 `runs/research/M2-01/`。
- 验收：完整指定题、题图、答案；源不改，缺项明确。
- 降级/停止：原貌抽取/人工补图。

## M2-02 外部裁切文件交接
- 前置：M2-01, M1-05, M1-06, M1-07；资源：none；激活：required。
- 执行：优先现有工具导入/导出；稳定ID、源hash、候选/确认、局部恢复。
- 交付：最小交接与恢复，以及 report.md、metrics.json，写入 `runs/research/M2-02/`。
- 验收：两种可用宿主或手动文件接续，人工修正不被覆盖。
- 降级/停止：截图+编号清单。

## M2-03 最小审校GUI原型
- 前置：M2-02；资源：windows；激活：conditional。
- 执行：仅确证现成工具交接不便后开发选框/缩放/预览/异常过滤/撤销/导出；PDF.js优先。
- 交付：条件性原型，以及 report.md、metrics.json，写入 `runs/research/M2-03/`。
- 验收：旋转/缩放坐标准确；真实教师净省时；无通用引擎。
- 降级/停止：保留现成工具与手工流程。

## M2-04 有限自动切题规则
- 前置：M2-01；资源：none；激活：conditional。
- 执行：只针对高频明确格式做题号/坐标规则；现成算法优先。
- 交付：条件性脚本，以及 report.md、metrics.json，写入 `runs/research/M2-04/`。
- 验收：独立样本胜过基线，异常可接管。
- 降级/停止：不开发全自动引擎。

## M2-05 Word原生模板沉淀
- 前置：M1-09；资源：office；激活：required。
- 执行：提炼已确认的3类或更少模板；填充、图片比例、溢出处理。
- 交付：真实原生模板+Skill，以及 report.md、metrics.json，写入 `runs/research/M2-05/`。
- 验收：真实打印/渲染，内容保真，教师认可。
- 降级/停止：原Word模板。

## M2-06 PPT原生模板沉淀
- 前置：M1-10；资源：office；激活：required。
- 执行：沉淀课堂图文、一题一页、答案样式；占位符替换。
- 交付：真实原生模板+Skill，以及 report.md、metrics.json，写入 `runs/research/M2-06/`。
- 验收：真实放映、字体、图文、编辑性；不无限缩字。
- 降级/停止：原PPT模板。

## M2-07 最小保真及布局检查
- 前置：M1-12；资源：none；激活：conditional。
- 执行：先用现成检查；仅补题号/占位符/图片比例/源hash等反复缺陷。
- 交付：按需脚本或复用Skill，以及 report.md、metrics.json，写入 `runs/research/M2-07/`。
- 验收：真实缺陷检出且误报可控，测试通过。
- 降级/停止：专项人工/AI。

## M2-08 标签规范与索引维护
- 前置：M1-13；资源：none；激活：required。
- 执行：选最小字段，AI标签、索引过滤、教师纠正，测试导出恢复。
- 交付：题库导出与标签Skill，以及 report.md、metrics.json，写入 `runs/research/M2-08/`。
- 验收：ID稳定、答案状态分离、短词检索及备份。
- 降级/停止：现成软件或JSONL。

## M2-09 智能组卷流程
- 前置：M2-08, M1-14, M2-05；资源：teacher；激活：required。
- 执行：AI按教学目标选择排序，硬约束检查，使用个人模板。
- 交付：实际学生卷/答案，以及 report.md、metrics.json，写入 `runs/research/M2-09/`。
- 验收：总分题量正确、来源答案完整、教师认定教学价值。
- 降级/停止：手工选题+自动排版。

## M2-10 离线高频教务工具
- 前置：M1-15；资源：windows；激活：conditional。
- 执行：仅开发确认重复的匹配/统计/填表；离线异常确认。
- 交付：独立工具/现有Excel流程，以及 report.md、metrics.json，写入 `runs/research/M2-10/`。
- 验收：合成真值、权限网络负例、原件不改；教师确认。
- 降级/停止：现有Excel，不进入Agent域。

## M2-11 项目级Skill与经验维护
- 前置：M0-04, M0-03；资源：none；激活：required。
- 执行：统一源版本、局部更新及合并；用真实纠正测试沉淀与回滚。
- 交付：有效Skill/候选记录，以及 report.md、metrics.json，写入 `runs/research/M2-11/`。
- 验收：跨宿主不污染全局；重复规则合并，重大变化待裁决。
- 降级/停止：手动引用与Git。

## M2-12 资源/教研/动画复用
- 前置：M1-16, M1-17；资源：none；激活：conditional。
- 执行：保存获准成功成果及案例；仅补重复失败的小工具。
- 交付：按需工作流与案例，以及 report.md、metrics.json，写入 `runs/research/M2-12/`。
- 验收：真实引用/运行/净省时；可独立交付。
- 降级/停止：直接使用Agent。

## M2-13 专用API小试
- 前置：M2-01；资源：host；激活：conditional。
- 执行：仅在现有路径不够且用户授权费用/数据后测试少量样本。
- 交付：可选成本对照，以及 report.md、metrics.json，写入 `runs/research/M2-13/`。
- 验收：质量/净收益超过现有方案，否则关闭。
- 降级/停止：人工补图/现有订阅。

## M3-01 完整抽题到讲评纵向验证
- 前置：M2-01, M2-02, M2-05, M2-06, M2-11；资源：office；激活：required。
- 执行：独立新真实样本，异常修正、恢复、真实渲染、经验沉淀。
- 交付：可用试卷与讲评PPT，以及 report.md、metrics.json，写入 `runs/research/M3-01/`。
- 验收：硬缺陷无未处理；相对最佳基线有净收益；限制明确。
- 降级/停止：原貌题图+模板。

## M3-02 智能组卷纵向验证
- 前置：M2-09, M2-11；资源：teacher；激活：required。
- 执行：独立样本、候选不足处理、替换单题、校验硬约束。
- 交付：实际组卷成果，以及 report.md、metrics.json，写入 `runs/research/M3-02/`。
- 验收：教师认可教学价值且无错误，明确答案核实。
- 降级/停止：手工选题。

## M3-03 轻量QA与演进验证
- 前置：M2-11, M3-01；资源：none；激活：required。
- 执行：从真实失败例挑少量，必要时AI定向注入；验证缺陷真值、旧规则淘汰及回滚。
- 交付：回归及资产变更记录，以及 report.md、metrics.json，写入 `runs/research/M3-03/`。
- 验收：漏检误报有记录，未降低门槛，不新增平台。
- 降级/停止：保留旧Skill，人工复核。

## M3-04 普通教师小规模试用
- 前置：M3-01, M3-02；资源：teacher；激活：required。
- 执行：提供预制指令、文件和最简指南；记录求助、操作、找成果、恢复。
- 交付：独立操作证据，以及 report.md、metrics.json，写入 `runs/research/M3-04/`。
- 验收：教师真实独立使用或记录不便；不以演示替代。
- 降级/停止：仅本人使用；必要小入口。

## M3-05 阶段复盘和新版基线
- 前置：M1-18, M3-03, M3-04；资源：teacher；激活：required。
- 执行：根据使用记录删减/固化资产；明确未获准功能。
- 交付：更新README/ROADMAP/DECISIONS，以及 report.md、metrics.json，写入 `runs/research/M3-05/`。
- 验收：版本、证据、回滚、下一轮需求清晰。
- 降级/停止：停止扩张，保留独立资产。
