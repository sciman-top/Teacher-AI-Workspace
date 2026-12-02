# 规划修订验证报告（2026-12-02）

## 前轮规划修订范围与结果
- 基于0669703修订现有产品/架构/契约/计划与任务数据；用户授权修复规划，暂不编码。未修改业务代码、tools/、tests/或6份Skill，未执行M0、Office、外部模型或付费API。
- 计划37项，新增M1-06c条件PDF接入与M1-15内部试用。全部status仍pending；文档修订不能算任何产品任务完成。
- 已运行python -B tools/check_plan.py：37项通过既有DAG/枚举/单目录写集检查。已运行python -B -m unittest discover -s tests -v：21/21通过。
- 另用内存状态验证M0-01完成后M3-01不就绪；核对M0-05资源为office、M4-02依赖最终题库验收及迁移、所有任务卡具备拥有文件/测试/接入请求/停止条件。此为规划数据核查，不新增测试代码。

## 前轮证明边界
- owned_paths/test_scope/integration_requests/resource_notes等新增说明字段由协调者人工审阅；现有校验器不校验完整写集、Windows盘符路径、实际资源锁或授权。工具补强留待编码授权，本轮不修改校验器。
- conditional前置跳过后ready可能仍列下游；M1-06c仍须M0-06=done且路线采纳。就绪仅作协调参考。
- 现有21项测试包含合成字节，不能证明真实PDF/图片、公式语义、Office编辑渲染或隔离。正文OLE路线、默认公式双端验证、PDF、Excel原生图表、普通办公机安装与学生历史恢复均待后续实证。
- Git回滚依据实际历史；本轮规划改动单独提交。未公开历史草案不改写；当前裁决D20–D23覆盖旧计数和纸型口径。

## 本轮深度审查修复（2026-12-02）
- 授权范围：落实审查的4项契约修复与2项补强，包含既有校验器与回归测试；不启动产品任务、M0/Office实验或付费API。37项任务仍pending，6份Skill未改。
- 科学批准绑定生效题干/答案/关键图版本与哈希；改变生效答案或手绘图撤销相关批准和QA证据，未生效草稿与纯版式变化不误失效。M1-02验收承接。
- docs/08定义loopback/Host/Origin/会话令牌/目录实际路径边界，M1-12承接负向验收；M0-04/M1-04承接外部链接更新阻断与任务会话设置恢复。
- M2-03/M3-03/M4-03明确整合者最小界面接入，M3-03增加M1-12前置并同步任务表；M3-04/M4-04验收普通教师无需终端的常用路径。M0-03在M0-07前完成默认公式链Word/PPT证据。
- check_handoff.py仅接受指定整数version/rotation，拒绝bool和float。新增3项测试：类型拒绝与四种合法旋转兼容；修复前测试明确捕获5个误放行子用例（退出码1）。
- 修复后基线：python -B tools/check_plan.py通过37项；python -B -m unittest discover -s tests -v通过24/24；git diff --check通过。CLI临时合成样本：合法输入exit=0，version=True及rotation=False均exit=1；临时样本自动清理。
- 证明仅到repo_verified：HTTP/Office/状态引擎/UI目前是规范与验收归属修复，尚无对应生产实现；测试与CLI使用合成字节，不证明PDF/图像语义或真实Office行为。无新增依赖、无外部写入、无付费API费用。回滚用本轮独立提交git revert，不覆盖其他会话改动。
