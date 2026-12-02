# 高频组合工作流（可直接交给Agent，不是运行时）

所有配方先检查许可与任务范围，原件不改，调用当前已准入工具；没有准入记录则说明是探索性任务。只有证据不足或高风险才请求人工；用户可查看全部。交付后按 learn-and-improve 判断是否值得沉淀，不强制新增规则。

| 配方 | 入口示例 | 顺序/技能 | 交付及保底 |
|---|---|---|---|
| R01 试卷→讲评 | 从这份公开物理试卷抽3、5、8题，生成讲评课件 | teacher-question-processing→原生抽取/现成裁切→异常补图→teacher-document-production→teacher-quality-review | 原题、图源、PPTX，必要时原貌图；答案科学性待核实则标注 |
| R02 题库组卷 | 欧姆定律基础巩固，6道选择、2道计算，按我的规范 | teacher-exam-assembly→索引候选→AI精选排序→程序校验→teacher-document-production | 组卷清单、学生卷/答案；候选不足先扩大搜索再询问 |
| R03 旧课件局改 | 只统一第3–6页的标题字体，不动动画 | teacher-document-production→白名单→原生编辑→teacher-quality-review | 副本、真实放映及未改部分检查；不支持则交原生Office |
| R04 教学资料检索 | 找我以前讲变阻器的材料，设计复习课 | teacher-resource-workflow→文件索引→AI评价→教学设计→引用核实 | 教案、来源清单；不建全量向量库 |
| R05 动画制作 | 参考原有HTML修改滑片触屏交互 | teacher-resource-workflow→AI局部编码→浏览器状态/交互测试→teacher-quality-review | 可运行HTML、测试结果；科学不确定转教师 |
| R06 成绩统计 | 整理成绩表中的缺考和重名 | 独立离线程序/Excel+个人统计规范；本地异常表；禁止联网Agent读取原表 | 本地Excel及统计；未经匿名化授权不交给AI |
| R07 Word清洗 | 将原卷无关重复页脚清理后抽题 | teacher-question-processing→原件渲染/预检→工作副本→原生抽取→teacher-document-production | 原件hash、修改说明、排版成果；版权及来源水印默认保留 |
| R08 教研 | 综合获准教材/课标和已有教案做问题链 | teacher-resource-workflow→Agent/NotebookLM→来源定位→AI综合→模板 | 可核实引用及教学建议；重要结论不猜测 |

## 异常接续最小示例
Agent：已提取3、5、8题；Q08-FIG01与图甲归属不确定。请在原卷第3页框选，保存 Q08-FIG01.png，或在现有工具中确认并导出。已正确的3、5题保持不变。

教师：第8题已经补图，继续。

Agent：读取对应文件及来源清单，确认修正项，等比替换预留位置，局部渲染与复查，不重新生成全部。若找不到文件，明确请求位置，不猜补。交付后按真实问题决定是否补充检查项。
