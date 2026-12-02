# V7.0 最小数据与交接契约

本文件定义模块之间、资产之间与跨仓复用时的最小数据结构边界（普通文件与 JSON 优先，不建重型治理平台）。

## 1. 任务快照、双轨 IR 与三层内容状态（M1-01 / M1-02）
每次组卷/处理任务独占一个普通文件目录：`input/`（只读副本 + SHA-256）、`ir/paper.json`、`ir/items/<itemId>.json`、`assets/`（内容哈希命名）、`work/drawing-templates/`（作图题空白底图）、`checks.json`、`output/{01_交付物,02_阶段副本,03_原始备份}`。

- **双轨混合表示**：每题同时保存**语义内容块**（题干/选项/小问/公式/配图引用，供 AI 标注、精简与 PPT 排版）与**原始来源依据**（源文档 SHA-256、页码/位置、原始 OOXML 节点/关系/OLE 引用，供保真提取与复核）。
- **原子单位**：共享材料题组通过统一 `groupId` 与 `sharedContext` 绑定，选题、冷却、换题与分页均以题组为单位整体进出，禁止拆散。
- **三层内容状态与版本绑定**：
  - `source`（只读原值） / `ai_draft`（AI 标注或精简产出，可重跑刷新） / `teacher_override`（教师手工修改、手绘答案图或锁定标记）。
  - `teacher_override` 必须记录 `bound_source_version` 与 `bound_content_hash`；当来源题干/选项/条件变更时，保留人工修改不删除，但自动标记 `status: "needs_review"` 并使旧科学批准状态失效；仅版式调整不使科学批准失效。
- **三类权限与冷却三级状态**：
  - 每题分别记录 `allow_local`、`allow_external_ai`、`allow_redistribute`（第三方下载题默认 `allow_redistribute: false`）。
  - 使用记录区分 `selected`（本次选择）、`exported`（已导出）、`administered`（实际布置或考试），冷却期默认依据 `administered`。
- **文件夹多卷近似去重（无题库时）**：多卷精选先做去题号/标点归一化文本指纹聚类，将跨卷重复原题折叠为候选组，优先保留解析最全且题图最清的版本。

## 2. 学生历史明细与成绩口径契约（M3-01 / M3-03）
存储于独立本地私密目录（默认避开云盘同步与联网 Agent 目录，绝不进分享包）：
- **学生稳定标识**：生成本地稳定 `student_uid`，学号强制按文本读取；支持转班、离校时间区间与同班重名人工确认，不因学号或班级微调断裂个体曲线。
- **考试与成绩实体**：每次考试绑定 `exam_id`、`exam_date`、`paper_version`、`max_total_score`、`cohort_id`（群体/班级）、各小题 `item_id / item_version / max_score`。成绩明细严格区分 `absent`（缺考）、`missing`（未录入）、`0`（实得零分），另记录订正状态。
- **跨考比较与纠错审计**：不同满分或不同试卷禁止直接以原始分差断言进退步，报表同时提供标准化指标（得分率、群体百分位）并显式标注群体与样本数；任何人工改分留存 `before / after / reason / timestamp` 审计记录，不静默覆写历史。
- **外传脱敏接口**：传给选题或讲评课件的仅限聚合 JSON（`[{ item_id, cohort_label, sample_size, score_rate }]`），接口类型层面禁止包含姓名与学号。

## 3. 资产包版本兼容与导入冲突契约（M4-01 / M4-03）
- **清单与版本兼容**：每个资产包/题库包根目录含 `manifest.json`，声明 `package_type`（`asset_pack | bank_pack`）、`schema_version`、`min_app_version`、`license`、逐文件 `sha256` 与权限过滤断言（硬拒绝含 `private/` 或 `allow_redistribute: false` 的条目）。
- **分层升级**：默认模板/规范位于程序或 `defaults/` 只读层，个人修改位于用户数据目录覆写层；升级仅替换程序与默认层，不覆盖用户积累。
- **同事题库导入冲突**：按内容指纹与 `source_hash` 预检冲突，导入前展示预览清单并支持三种逐项或批量动作：`skip`（跳过重复）、`keep_both`（保留双方作为多版本并记录各自来源）、`overwrite`（显式确认覆盖）。

## 4. 外部裁切交接（`examples/handoff.json`，兼容保留）
需要外部框选裁切时沿用 `examples/handoff.json` 与 `tools/check_handoff.py` 契约：源 PDF SHA-256、1 起页码、旋转后渲染页左上原点 `rect=[x0,y0,x1,y1]`（未知填 `null` 且 `needs_human`）、相对路径禁越界；该校验仅保证文件与边界一致，不代表图像语义正确或安全沙箱。
