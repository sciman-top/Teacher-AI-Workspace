# Teacher AI Workspace V6.0 独立深度工程评审与修订建议

## 审计范围、实际执行与总裁决

本轮审计对象是用户本轮实际上传的 `/mnt/data/Teacher-AI-Workspace-V6.0-Bootstrap(1).zip`，而不是此前会话中的设计摘要。我已实际解包工程包并逐文件检查。当前包共有 **40 个文件**，其中包括 6 个项目级 Skills、9 份主设计文档、42 项机器可读研发任务、8 个组合工作流配方、3 份示例数据、2 个 Python 校验工具和 17 项单元测试。包内没有生产业务代码、原生 DOCX/PPTX 模板、真实黄金样本、Windows/Office/WPS 实测证据或已经跑通的教师业务成果；这一点与 `README.md` 和 `VALIDATION_REPORT.md` 的自我披露一致。

我实际执行了：

```text
python -m unittest discover -s tests -v
```

结果为 **17/17 通过**。

实际执行：

```text
python tools/check_plan.py
```

结果为任务 DAG 基本结构通过，42 项任务可解析，初始显示 M0-01～M0-06 为待协调启动任务。

但是，实际直接执行：

```text
python tools/check_handoff.py examples/handoff.json
```

**失败**，因为示例引用 `source.pdf`，包内没有该文件。因此当前“交接示例”并不是一个可直接运行的端到端示例，只能作为格式示意。

随后我进行了针对性的负面测试。发现：

| 负面测试 | 当前结果 |
|---|---|
| 将任务 `resource` 修改为完全无效字符串 | **仍通过** |
| 将任务内 `status` 修改为无效值 | **仍通过** |
| 删除任务 `launch_gate` | **仍通过** |
| 制造跨里程碑但仍无环的反向依赖 | **仍通过** |
| 所有前置研究任务均为 `blocked` 后检查后继任务 | 被视为依赖已“终态”，可进入协调审查 |
| 用非 PDF 字节伪装 `source.pdf` | handoff 校验通过 |
| 用任意非图片字节伪装 `figure.png` 并标为 `confirmed` | **handoff 校验通过** |

这些并不说明整个设计错误；`check_handoff.py` 自己已经注明“不验证图像语义或访问控制”。但它说明当前 17/17 通过的含义非常有限：**它证明的是资料包结构性自洽，而不是工程契约已经足以支持生产执行。**

总体裁决如下：

| 维度 | 结论 |
|---|---|
| 产品战略 | **明显优于 V4/V5，建议保留** |
| Agent-first | **正确，应该继续强化** |
| Subscription-first | **正确，但需增加额度机会成本模型** |
| 项目级 Skills | **正确，且 Codex/Antigravity 已有官方项目级路径支持** citeturn853813search0turn853813search3 |
| 复用优先 | **正确，是降低烂尾风险的关键** |
| 异常驱动人工介入 | **正确，但当前异常检测仍只是原则，不是已验证能力** |
| Evolution Core | **值得保留为核心方法，但必须防止经验污染和规则膨胀** |
| 当前任务计划 | **仍偏重，首轮研究面过宽** |
| 当前 Skills | **方向正确，但过薄，尚不足以称为可靠生产 Skill** |
| 当前测试 | **明显不足，存在契约漏检** |
| 当前交接协议 | **适合作为最小草案，但不能作为可信生产边界** |
| 产品可用性 | **尚未证明** |
| 项目总体可行性 | **高，但前提是继续坚持“少开发、先实测、能降级、能放弃”** |

V6.0 最大的进步，是已经主动放弃 V5.0 中仍然相对重的工作台、静态 Linter、切题引擎、参数化物理图库等预设建设目标。此前 V5.0 仍计划以 41 项研发任务生产化切题、Word/PPT、视觉 QA 和前端框选等能力。fileciteturn1file0 当前 V6.0 已经改成“先证明现有 Agent/工具不足，再有限补齐”，这次战略转向是正确的。

但下一步不能再继续主要优化文档和计划。**现在最缺的已经不是架构思想，而是真实教师工作流的实证数据。**

## 当前工程包发现的主要问题

### 任务规划仍存在“研究治理税”

V6.0 已经比 V4 的 72 项、V5 的 41 项合理很多，但 42 项任务对于一个尚未跑通第一条生产纵向的工程，依然偏多。

尤其是 `plan/tasks.json` 中的 M1 阶段：

- M1-01 WorkBuddy
- M1-02 Codex
- M1-03 Antigravity
- M1-04 其他 Agent
- M1-05 TeacherDB
- M1-06 ZhiTi
- M1-07 ExamSplit
- M1-08 原生提取
- M1-09 Word
- M1-10 PPT
- M1-11 旧 PPT
- M1-12 Visual QA
- M1-13 题库
- M1-14 组卷
- M1-15 成绩
- M1-16 动画媒体
- M1-17 资源教研
- M1-18 总裁决

其中大部分被标记为 `required`。

这与工程包自己的最高原则存在轻度冲突：一方面强调“不要为了比较安装所有工具”，另一方面任务 DAG 又将大范围候选研究制度化为必经阶段。

`M1-18` 依赖全部 M1 研究项；`M2-01` 抽题工作流又依赖 8 条抽题/工具路线研究结束。虽然 `check_plan.py` 将 `blocked/deferred/skipped` 视为“研究终态”，因此并不要求这些路线全部成功，但实际执行中仍很容易诱导 Agent 把“把所有候选都研究一遍”误解为完成 M1 的必要工作。

**建议将首轮研究从“全矩阵”改成漏斗制。**

第一轮只保留：

| 首轮必测 | 目的 |
|---|---|
| 最佳直接 Agent 候选 2 个 | 建立现实基线 |
| TeacherDB | 当前最接近完整题库/审校/组卷产品 |
| ZhiTi 或 ExamSplit 二选一 | 切题与人工框选对照 |
| 原生 DOCX/PDF 确定性路线 | 判断 AI 是否其实没必要 |
| Word/PPT 模板路线 | 判断个人模板是否已经足够 |
| 一个视觉 QA Skill | 判断辅助验收是否值得 |

其余候选应改为 `conditional`。

这尤其重要，因为 TeacherDB 到 2026 年末已经具备 PDF/Word/图片试卷导入、对照原卷审校、手工框选题图、知识点与题型筛选、智能组卷、Word/PDF 导出等一整条流程；其本地版甚至已支持 OMML/MathType 相关处理和开放导出。citeturn853813search6turn697142search2 如果真实试用证明它已经完成 70%～90% 的本项目题库需求，再分别研发题库、切题、审校、组卷基础设施就是明显的重复建设。

### `check_plan.py` 的契约校验过弱

这是当前包中最具体的代码问题之一。

`tools/check_plan.py` 目前验证：

- ID 唯一；
- 依赖存在；
- DAG 无环；
- write_scope 唯一；
- activation 只有 required/conditional；
- 若干字符串字段非空。

但它没有验证：

- `resource` 的合法枚举；
- 任务自身 `status` 的合法值；
- `launch_gate` 是否存在；
- 里程碑顺序是否合法；
- `resource` 是否与并发策略一致；
- 条件任务是否有实际激活证据；
- `required` 和 `conditional` 的含义是否被执行器尊重；
- 后继任务是否真的获得“正向证据”，而不是仅仅前置任务结束。

我实际注入无效 `resource`、无效任务状态、删除 `launch_gate`，均能通过 `validate()`。

问题严重度：**高**。

影响不是代码崩溃，而是未来多个 Agent 自动派发任务时可能出现“计划结构合法，但语义完全错误”的情况。

建议不要重新引入 V4/V5 那套复杂 Schema，而只补一个极小的 `Task.schema.json` 或 Python 严格字段表：

```text
id
milestone
title
depends_on
activation
resource
deliverable
acceptance
fallback
write_scope
launch_gate
status
```

其中：

```text
resource ∈ {none, host, teacher, windows, office}
status ∈ {pending, running, done, blocked, deferred, skipped}
```

并增加：

```text
conditional task -> 必须有 activation_reason 才能进入 running
M<n> 不允许依赖 M>n，除非显式标记 cross_milestone_exception
```

最重要的调整是把：

> 前置任务 terminal

和：

> 前置证据支持后继任务

分成两件事。

例如 M1-05 被 `blocked`，只说明 TeacherDB 没有完成研究；它不应该自动被解释为“TeacherDB 研究满足了 M2 的证据需求”。

当前代码注释其实已经提醒“coordinator must review evidence”，说明设计者意识到了问题。但**机器可读计划本身没有表达这种区别**。

### handoff 契约适合草案，不足以成为生产交接边界

`tools/check_handoff.py` 有几个做得好的地方：

- 防 `../` 路径逃逸；
- 拒绝绝对路径；
- SHA-256；
- 坐标范围；
- source hash；
- confirmed 文件 hash；
- 不允许重复 ID；
- 支持 `candidate / confirmed / needs_human`。

这是合适的“小而明确”设计。

但是负面测试证明：

```text
source.pdf = 任意字节
figure.png = 任意字节
```

仍然可以被标记为 confirmed 并通过。

因此 `confirmed` 目前实际含义只是：

> 某个文件存在，hash 匹配。

而不是：

> 已确认的题图资产合法、来自对应源页面、尺寸和坐标一致。

问题严重度：**高，但容易修复**。

建议只增加廉价、确定性的检查，不做视觉语义识别：

| 建议增加 | 是否复杂 |
|---|---|
| PDF 文件 magic / 实际可打开 | 低 |
| 图片格式可解码 | 低 |
| 页码不超过 PDF 页数 | 低 |
| page_size 与实际页面匹配 | 低 |
| 图片宽高与 rect 比例基本一致 | 低 |
| 源文件 size/hash | 低 |
| confirmed 文件不能为空 | 低 |
| version/schema 严格校验 | 低 |
| 未知字段策略 | 低 |
| 图形语义正确 | **不做** |

这可以用 `pypdf`/`pypdfium2`/Pillow 完成。

另外，应提供一套真正可运行的 `examples/fixture/`，否则 README 中的“可执行研发引导包”容易让执行 Agent 误以为 handoff 示例可直接执行。

### Skills 方向正确，但目前“过薄”

6 个 Skills 的设计哲学是合理的：短、按需加载、不复制大量通用知识。

Codex 官方当前确实支持仓库级 `.agents/skills/`，而且 OpenAI 自己明确建议把项目知识放在 repo-local Skills 中，利用渐进加载避免上下文膨胀。citeturn853813search0turn853813search2 Antigravity 现在同样把 `<workspace>/.agents/skills/` 作为默认 workspace Skill 路径。citeturn853813search3turn853813search4

因此“项目级单一 Skills 源”不是问题。

问题在于当前每个 `SKILL.md` 基本只有一小段执行原则。例如 `teacher-question-processing` 没有明确声明：

- 何时触发；
- 何时不应触发；
- 必需输入；
- 可选输入；
- 输出资产；
- 哪类情况必须退出；
- 允许调用哪些工具；
- 哪类文件不能上传；
- 验收证据是什么；
- 哪些步骤必须由人处理。

这会导致不同 Agent 仍然大量自行脑补。

建议每个 Skill 使用同一个极简框架：

```text
When to use
Do not use when
Inputs
Preferred path
Fallbacks
Human escalation
Outputs
Evidence
Stop conditions
References
```

不需要长篇扩展正文。大量专业细节继续放到 `docs/` 或 references 中。

这样可以同时避免“Skill 过薄”和“Skill 过度膨胀”。

### “单一 Skills 源跨所有 Agent”目前只在部分宿主有证据

Codex 和 Antigravity 对 `.agents/skills/` 的项目级支持已有官方文档。citeturn853813search0turn853813search3

WorkBuddy 官方也明确支持“只服务当前项目的 Skill 放在项目目录、只在该项目可见”，并支持 MCP+Skill 或 CLI+Skill 的工具集成。citeturn913018search9turn913018search8 但其具体文件布局、发现机制、脚本执行权限仍可能与 Codex/Antigravity 不完全相同。

因此 `docs/02_ARCHITECTURE.md` 中列出的：

```text
.zcode/skills/
.dsh/skills/
.workbuddy/skills/
```

应继续标为“候选适配路径”，而不应成为设计事实。

这里不需要建设同步平台。

建议建立一张小型宿主矩阵：

| Host | 自动发现 `.agents/skills` | 项目隔离 | 脚本 | 文件权限 | 已实测版本 |
|---|---:|---:|---:|---:|---|
| Codex | yes | yes | 待实测 | 待实测 | ... |
| Antigravity | yes | yes | 待实测 | 待实测 | ... |
| WorkBuddy | project skill yes | 待实测 | 待实测 | 待实测 | ... |
| ZCode | unknown | unknown | unknown | unknown | ... |
| DSH | unknown | unknown | unknown | unknown | ... |

**未知就保持 unknown。**

这比为每个 Agent 复制 Skill 更可靠。

### `Anthropic Office Skills` 的许可必须明确标红

这是生态部分一个值得纠正的地方。

Anthropic Skills 仓库的 README 会说“仓库中许多 Skills 是 Apache 2.0”，但其 **docx / pdf / pptx / xlsx 文档 Skills 是 Proprietary**，各自 `LICENSE.txt` 明确限制复制、保留、衍生和再分发。citeturn247778search2turn247778search3turn247778search9turn247778search12

因此 V6 的：

> “核对具体子目录及许可；不全量装”

方向正确，但还不够醒目。

建议正式改成：

```text
Anthropic docx/pptx/pdf/xlsx:
REFERENCE_ONLY unless license/host terms explicitly permit use.
Never copy their prompts/scripts/assets into this repository.
```

相反，PPT Master 本体是 MIT。citeturn697142search3

这类许可差异应该在生态表里直接有一列：

```text
COPY_ALLOWED
REFERENCE_ONLY
DEPENDENCY_REVIEW
```

### Visual QA 的工程方向正确，但默认成本仍需再收紧

当前 V6 已经取消了 V4/V5 那种全量多 Crop、多模型反复视觉修复，这个修订是正确的。

archibate `visual-qa` 本身也明确说明：Visual QA 只负责实际视觉效果，并不能替代功能、协议或性能测试。citeturn247778search0

PPT Master 的 Visual Review 也不是一个低成本万能验收器。它明确是 opt-in；当前文档甚至估计 20 页 PPT 在某些 batch 设置下可能额外消耗约 **100k–150k 输入 tokens**，而且只负责碰撞、节奏、对齐等特定问题，并明确承认无法修复根本不合理的版式。citeturn697142search5

因此 V6 的 Q0/Q1/Q2/Q3 分层应该进一步固化为：

```text
默认：
文件检查 + 原生渲染 + 极少规则

只有出现：
复杂视觉页面 / 用户要求 / 新路线 / 高风险
才调用视觉 Skill
```

而不是让 Agent 觉得“teacher-quality-review”就应该默认调用视觉模型。

当前 `teacher-quality-review` 已经写了“必要时调用”，方向正确；建议增加一个明确的成本门：

```text
Visual AI review is opt-in by risk or explicit request.
Do not review every page if deterministic checks and sampling are sufficient.
```

### Office/WPS 保真仍然是最大的技术不确定性之一

V6 对这一点处理比 V5 更现实：不承诺万能保真，不做通用排版引擎，COM 只在交互桌面串行。

这是必要的。微软官方目前仍明确不支持无人值守、非交互的 Office Automation，因为 Office 假定存在交互用户桌面，可能挂死或死锁。citeturn913018search0turn913018search1

Open XML SDK 同样明确不提供 Word 布局、分页等应用行为。citeturn913018search2

所以当前正确的技术边界应继续是：

```text
结构编辑 → OOXML / docx libraries
真实排版和最终显示 → Word/PowerPoint/WPS
复杂对象无法保真 → 保留 / 人工原生应用处理
```

不要再研究“一个库解决所有 Word/PPT 保真”的路线。

M1-09、M1-10、M1-11 必须使用真实 PowerPoint/Word/WPS 打开和播放，不得用 LibreOffice 截图代替生产验收。

### Student Offline 方向正确，但“文件夹隔离”本身不是安全边界

`docs/08_SECURITY_DEPLOY.md` 已经很谨慎，明确说“不宣称物理 air gap”，这是一个重要进步。

法律上，不满十四周岁的未成年人个人信息本身属于敏感个人信息；《个人信息保护法》第 28～31 条对敏感个人信息以及不满十四周岁未成年人信息有专门要求。citeturn903140search0 教育部 2025 年发布的《智慧教育平台 个人信息保护通用要求》也要求对未成年人信息、第三方共享、存储等进行专门保护。citeturn903140search1turn903140search5

因此 M0-05 的实际验收不能只做：

```text
文件不在 Agent 工作目录
```

如果联网 Agent 和离线程序运行在同一个 Windows 用户身份下，而 Agent 有读取任意本地文件的能力，目录分开并不等于隔离。

至少应该测试两种真实方案：

| 方案 | 推荐度 |
|---|---|
| 单独 Windows 用户 + ACL + 不登录云盘 + 出站阻断 | 高 |
| 单独离线电脑 | 最高但操作成本大 |
| 同一用户不同文件夹 | 不足 |
| 单靠 Skill 指令禁止访问 | 不足 |
| 单靠程序 `data_classification` | 不足 |

如果只由本人处理本地成绩而不需要 AI，最简单的 Excel/Python 离线工具反而可能是最佳方案。

### Subscription-first 正确，但“已有订阅 = 免费”不能成立

OpenAI 官方当前仍明确区分 ChatGPT 与 API 的计费；使用 API key 是独立 API 计费，而以 ChatGPT 登录 Codex 时才使用 ChatGPT 计划的相应额度。citeturn913018search3turn913018search5

WorkBuddy 的企业文档也说明，调用 Skill 执行任务会消耗平台 credits。citeturn913018search10

因此 `extra_api_rmb` 一项不够。

建议指标拆成：

```text
incremental_cash_cost
subscription_quota_used
quota_opportunity_cost
teacher_active_minutes
teacher_wait_minutes
wall_minutes
```

否则出现这种情况时会误判：

> 方案 A 不花额外现金，但消耗大量订阅额度，导致当日其他重要任务无法完成。

最终优化目标应该是：

\[
\text{合格成果综合成本}
=
\text{人工时间}
+
\text{额外现金}
+
\text{订阅额度机会成本}
+
\text{返工风险}
\]

不需要把额度换算成精确人民币，只需要记录“低/中/高”或实际平台 usage。

## 现有生态复核与“复用 / 自研 / 暂缓”裁决

本轮最新生态核查进一步支持 V6 的复用优先战略。

TeacherDB 是目前最值得首先实测的项目。其当前开源版本已经公开支持本地优先题库、Word/PDF/图片导入、MathType/OMML 处理、原卷审校、人工框选题图、题型和知识点筛选、智能组卷、Word/PDF 导出和开放数据迁移。需要特别注意的是，它所谓“本地优先”并不意味着 AI 识别默认完全离线；README 明确要求配置支持视觉输入的模型 API。citeturn853813search6

因此对 TeacherDB 最重要的不是研究其代码，而是回答：

> 如果用 TeacherDB + 现有 Agent + 本项目 Profile/Skill，是否已经足够完成教师高频题库和组卷工作？

如果答案是 yes，V6 应直接删除大量自研题库任务。

ZhiTi 当前为 MIT 许可，并公开提供 Windows 构建、精确框选、试题相关工作流。citeturn697142search0

ExamSplit AI 同样采用 MIT 许可证，并公开强调 PDF 原生裁剪、跨页题合并、离线版面分析以及可选视觉模型。citeturn697142search1 但它使用 PyMuPDF 等依赖；第三方依赖必须单独审查，不能因为上层项目 MIT 就推断整个分发组合无许可证问题。PPT Master 自己也明确提醒其可选 PDF 转换功能涉及 AGPL PyMuPDF 依赖。citeturn697142search4

因此，切题路线建议：

| 实测结果 | 裁决 |
|---|---|
| TeacherDB 已满足 | **REUSE** |
| ZhiTi 更快更准确 | **REUSE** |
| ExamSplit 几何裁切最佳 | **ADAPT** |
| 三者都只是交接体验差 | **BUILD_LIMITED：只做审校/交接 GUI** |
| 三者自动切题都不稳定，但人工框选快 | **SIMPLIFY：人工框选 + AI 后续** |
| 自研智能切题没有明显优势 | **DROP** |

**不建议因为三者都不能达到 100% 自动切题，就立即开发第四个智能切题引擎。**

对 Word/PPT 也采用同样方法。

Word：

```text
Agent + 教师原生模板
→ docxtpl / python-docx
→ 必要 OOXML
→ Word 原生微调
→ 到此停止
```

不要进入通用排版引擎。

PPT：

```text
Agent + 原生模板
→ PPT Master 新建路线
→ 原生 PowerPoint 局改
→ 复杂动画不动
```

PPT Master 当前已经能够生成真正的原生 PPTX、模板和 native objects，而且本体 MIT。citeturn853813search7turn697142search3 但其 Visual Review 是为自己的生成流水线设计的，不能被当作任意旧 PPT 的万能 QA。citeturn697142search5

智能组卷尤其应该避免自研复杂算法。V6 的 “AI 决策 + 标签索引 + 程序硬约束” 是目前最合理方案。

推荐最小标签：

```text
id
subject
grade
curriculum
chapter
knowledge_points
question_type
difficulty_estimate
difficulty_origin
answer_status
answer_verification
has_figures
source
last_used
```

`examples/question.json` 当前已有大部分字段，设计方向正确。

建议增加：

```text
content_hash
revision
label_origin
label_confidence
teacher_verified_fields
answer_origin
```

但不要继续扩成几十个字段。

对动画、多媒体、物理图形：

```text
现成 Agent 生成
+ HTML/SVG
+ Playwright 测试
+ 成功案例沉淀
```

Playwright 现在已有专门面向 Coding Agent 的 CLI Skill，可直接安装到 `.agents/skills` 并支持截图、状态、trace、视频和测试生成。citeturn247778search1turn247778search4

因此当前“暂缓物理参数化绘图库”仍然是正确裁决。

## 修订后的产品、架构与 Evolution Core

V6 不需要再改回传统应用架构。我建议继续保持以下终态：

```text
教师
  ↓
现有 Agent
  ↓
项目级 Skills / Workflows
  ↓
个人 Profile / 模板 / 题库 / 成功案例
  ↓
成熟现有工具 + 极少确定性脚本
  ↓
轻量客观检查
  ├─ 正常 → 交付
  └─ 异常 → 人工局部处理 → 继续
  ↓
Evolution Core
```

但 Evolution Core 应再增加一个约束：

> **不把“学习更多经验”作为目标，把“当前有效规则集合最小而充分”作为目标。**

当前 `learning/candidates.md` 很容易随着使用逐渐变成一个大杂烩。

建议候选经验采用非常轻的记录形式：

```yaml
id:
date:
source_task:
observation:
scope:
evidence:
candidate_change:
affected_asset:
status: candidate|adopted|rejected|superseded
supersedes:
expires_after_version:
```

每次任务不必新增。

只有以下情况才进入：

```text
重复失败
教师明确长期偏好
明显高质量成功模式
工具能力变化
路线发生重大变化
```

并且每次形成正式规则时必须问：

```text
是否已经有同类规则？
能否修改旧规则而不是新增？
旧规则是否需要删除？
这是特定工具版本技巧还是长期业务规则？
```

这可以有效防止“越用越乱”。

当前 Evolution Core 的设计已有 `ADD / UPDATE / MERGE / NARROW / REPLACE / DEPRECATE / DISCARD` 思路，我认为应保留，而且这是 V6 最有长期生命力的部分之一。

但不建议建设：

```text
memory database
self-improving daemon
automatic prompt optimizer
continuous multi-agent critic
knowledge graph
```

也不建议让 Agent 每次任务结束都启动一个“反思阶段”。

**只有实际发生值得沉淀的事情时才更新。**

从产品价值角度，V6 真正应该长期维护的资产大致只有六类：

| 长期资产 | 价值 |
|---|---|
| 教师 Profile | 极高 |
| 原生 Word/PPT 模板 | 极高 |
| 项目级 Skills | 极高 |
| 题库及稳定标签 | 极高 |
| 成功工作流 | 高 |
| 少量真实失败案例 | 高 |

其他代码都应该是可替换的。

这使项目天然能够从 GPT/Gemini/WorkBuddy 等模型升级中获益，而不是与模型竞争。

## 修订后的路线图、任务 DAG 与并行计划

我建议把当前 42 项任务压缩成 **“核心 18 项 + 条件任务池”**。

第一轮不是完成所有功能，而是证明三条最重要的业务纵向。

### 核心准备

| ID | 任务 | 并行 |
|---|---|---|
| P00 | Windows / Office / WPS / Agent 环境盘点 | A |
| P01 | 真实非敏感样本与授权清单 | B |
| P02 | 教师个人模板/Profile | B |
| P03 | 项目级 Skills 宿主兼容性 | C |
| P04 | 实验指标/严重缺陷/停止条件 | C |
| P05 | 学生数据隔离小试 | A |

P00～P05 可以几乎并行。

### 纵向一：试卷 → 讲评

| ID | 任务 |
|---|---|
| Q01 | 两个最强直接 Agent 同样本基线 |
| Q02 | TeacherDB 实战 |
| Q03 | ZhiTi/ExamSplit 二选一首测 |
| Q04 | DOCX/PDF 原生提取基线 |
| Q05 | 人工框选备用工作流 |
| Q06 | Word/PPT 有限模板输出 |
| Q07 | 真实渲染 + 轻量 QA |
| Q08 | 新样本完整纵向 |

Q01～Q04 可并行；Q05、Q06 可以与前面部分并行开发/试验；Q08 是第一条真正产品门槛。

如果 Q08 成功，项目已经产生实际价值。

### 纵向二：题库 → 智能组卷

| ID | 任务 |
|---|---|
| E01 | 胜出题库方案开放导出 |
| E02 | 最小标签体系 |
| E03 | 直接 Agent vs 标签+Skill 智能组卷 |
| E04 | 程序硬约束验证 |
| E05 | 原生模板生成学生卷/答案 |
| E06 | 独立新题库组卷 |

E03 中 AI 负责教学判断，程序只检查：

```text
题量
总分
重复
ID
素材缺失
答案状态
```

不要把程序发展成智能组选题器。

### 条件任务池

以下任务不再作为必经：

```text
自研审校 GUI
有限自动切题脚本
专业切题 API
额外 Visual QA
SQLite FTS
复杂索引
旧 PPT 自动保真修改
本地成绩工具
动画工具沉淀
其他 Agent 对照
```

只有出现明确的高频缺口才激活。

这比当前 42 项 DAG 更符合 V6 自己的设计哲学。

并行开发方面，建议最多保持三条主动工作线：

```text
Agent A：试卷/切题/现成工具
Agent B：Office 模板/真实渲染/QA
Agent C：题库/组卷/Skills/Evolution
```

协调 Agent 只负责：

```text
检查证据
合并公共 Skills
防止重复工作
更新 Decisions/Roadmap
```

不要建设调度器。

另外，当前 `M3-04 普通教师小规模试用` 同时依赖抽题纵向和智能组卷纵向，这会造成不必要的耦合。建议拆成：

```text
U01 抽题/课件教师试用
U02 组卷教师试用
```

成熟哪个先试哪个。

### 计划工具应改成“证据门”而不是“状态门”

目前 `ready()` 只看前置状态。

建议非常简单地增加：

```text
research_status
admission_status
```

例如：

```text
research_status:
pending / running / done / blocked / skipped

admission_status:
not_reviewed / reuse / limited / admitted / rejected
```

这样：

```text
blocked != evidence accepted
done != production ready
```

不用引入复杂状态机。

## 首轮真实样本验证、验收指标与最终可行性判断

首轮不要收集 40～100 个文档。

建议先用 **8～12 份真实、非敏感、具有代表性的教师资料**：

| 样本 | 数量 |
|---|---:|
| 普通 DOCX 试卷 | 2 |
| 浮动图/公式复杂 DOCX | 2 |
| 文字 PDF | 1 |
| 扫描 PDF | 1 |
| 跨页/共享题图试卷 | 1 |
| 旧 DOC / MathType | 1 |
| 已满意 PPT | 1 |
| 含动画/视频 PPT | 1 |

总题量约 30～50 道即可完成第一轮筛选。

第二轮才建立独立留出集。

每条候选路线必须使用同一输入和同一目标，不允许不同 Agent 使用不同题目。

### 核心质量指标

抽题：

```text
指定题完整率
严重漏图数
图题错配数
公式严重错误数
无法处理项是否显式标记
```

不建议首轮追求“99.7% OCR 准确率”这类看起来精确但业务意义不强的指标。

真正硬门禁：

```text
严重未发现错误 = 0
静默内容丢失 = 0
原件损坏 = 0
```

### 人机效率指标

必须把所有隐性人工都计入：

```text
教师操作
审查
返工
异常确认
主动等待
重新解释任务
寻找输出
恢复中断
```

核心指标：

\[
\text{教师净省时率}
=
\frac{人工基线时间-辅助后教师时间}
{人工基线时间}
\]

V6 提出的首轮目标 ≥30% 是合理的探索门槛，而不是生产 SLA。

如果某方案：

```text
质量没有更好
教师时间没有降低
还增加模型额度消耗
```

应直接 DROP。

### 异常检测指标

异常驱动人工介入的最大危险不是误报，而是**漏报**。

至少要记录：

```text
auto_pass_count
auto_pass_with_hidden_serious_error
manual_escalation_count
false_alarm_count
```

真正关键的是：

\[
\text{自动放行严重漏检率}
\]

这一指标如果不能接受，就不能取消抽检。

不要让 AI 的自报 `confidence` 直接决定自动通过。

### Word/PPT 验收

必须在真实最终环境测试：

```text
Word / WPS
PowerPoint / WPS Presentation
打印
放映
动画
视频
字体
```

Open XML 结构合法不能证明排版正确。citeturn913018search2

### Visual QA 验收

先比较：

```text
无视觉 AI
vs
visual-qa
vs
PPT Master review
```

记录：

```text
额外 Token
额外墙钟
检出的真实问题
误报
教师最终人工时间
```

如果 Visual QA 减少不了教师时间，就不要加入日常流程。

### Skills 验收

每个 Skill 应做：

```text
Direct Agent
vs
Agent + Skill
```

而不是只验证“Skill 能被加载”。

OpenAI 当前官方的 repo-local Skill 实践本身也强调 Skills 应服务于可重复工作流和测试，而不是因为存在 Skill 格式就认为一定有价值。citeturn853813search2

### 项目最终可行性

我对 V6.0 的最新评估是：

| 方向 | 可行性 |
|---|---|
| Agent-first 教师专业资产体系 | **很高** |
| 项目级 Skills | **很高** |
| 教师个人 Profile / 模板 | **很高** |
| 现成题库 + Agent 智能组卷 | **高** |
| 异常驱动人工切图 | **高** |
| TeacherDB/ZhiTi/ExamSplit 复用 | **高概率有价值，待实测** |
| 有限 Word/PPT 模板 | **高** |
| 旧 PPT 复杂动画保真编辑 | **中低** |
| 通用自动切题 | **低，不建议作为目标** |
| 通用视觉自动验收 | **低，不建议作为目标** |
| 自动科学图形语义理解 | **低，暂缓** |
| Evolution Core | **高，但应保持轻量** |
| 自建完整教师 AI 软件 | **没有必要** |

本项目现在最大的失败风险已经不是“某个很难的算法突破不了”，而变成另外两个更现实的问题：

**第一，研究范围又慢慢扩大。** 为了证明不应该开发什么，反而花大量时间把所有工具、Agent、Skills 全部测试一遍。

**第二，辅助系统开始吞噬实际业务。** 为了做异常检测、经验沉淀、跨 Agent 兼容、QA，又逐渐发展出另一套平台。

因此最终建议不是继续加设计，而是进一步收敛：

> **先证明一条公开试卷 → 抽题 → 人工只修异常 → Word/PPT 模板输出 → 真实渲染的纵向流程，确实比“直接找一个 Agent 做”更省教师时间。**

然后证明：

> **一个小题库 → AI 智能组卷 → 程序硬约束 → 原生模板输出，确实比“直接把题目丢给 Agent”更稳定、更快。**

这两条如果成立，V6 就已经成功。

TeacherDB、ZhiTi、ExamSplit、PPT Master、Playwright 等如果能够承担大部分工程，应该直接复用；ZhiTi 和 ExamSplit 当前均为 MIT，TeacherDB 正在快速扩展本地优先的题库/组卷能力，PPT Master 也已经有成熟的原生 PPTX 和有限视觉审核工作流。citeturn697142search0turn697142search1turn853813search6turn697142search5

如果现成工具已经很好，**“最终只写很少代码”应当被视为 V6 最优成功结局之一，而不是项目没有做完。**

当前工程包不建议直接进入“大规模并行编码”。建议先修正 `check_plan.py`、`check_handoff.py` 和任务 DAG 的几个具体缺口，然后立即进入真实 Windows/Office、真实非敏感试卷和现有工具的纵向实测。只有实测暴露的高频、严重、低成本可解决缺陷，才进入正式开发。