# 02 工程终态与技术栈（可变基线）

## 1 逻辑架构
```mermaid
flowchart TD
 A[现有Agent与订阅] --> B[项目级Skills与按需Workflow]
 B --> C[Profile/规范/模板/题库/案例]
 B --> D[现成工具/本地脚本/Office]
 D --> E[轻量检查]
 E -->|证据充分| F[成果]
 E -->|异常| G[人工局部确认/原生界面]
 G --> D
 F --> H[Evolution Core: 反馈/筛选/更新/淘汰]
 H --> B
 H --> C
```
独立离线学生数据工具不接入联网宿主工作区。Evolution Core 是行为规范和项目资产维护过程，不是运行时服务。

## 2 技术选择及条件
| 层 | 默认候选 | 替代及边界 |
|---|---|---|
| Agent | Codex、Antigravity、WorkBuddy、ZCode、DSH、ChatGPT | 逐任务实测主备；聊天型宿主文件手动交接，不假定可运行本地程序 |
| Skill | Agent Skills格式，`.agents/skills/` 单一源 | 宿主项目级入口实测；不用全局安装；不兼容则手动引用/受控同步 |
| 脚本 | Python 3.11+ venv、标准库优先，pytest或unittest | Windows PowerShell用于简单启动；检查 native exit code；依赖仅按任务添加 |
| Office | 原生Office/WPS优先实测，docxtpl/python-docx/python-pptx、Open XML SDK按需 | 新建和局改分流；不保证旧动画/OLE保真；COM仅交互会话、单机串行、另存 |
| PDF | 已有切题工具、PDF.js、pypdf/pypdfium2候选 | PyMuPDF许可核查；OCR/PaddleOCR/Docling/MinerU按需求，禁止默认重模型部署 |
| 题库 | 现成题库+开放导出 | 小规模JSONL/CSV；SQLite FTS5按需，中文短词LIKE/分词对照；不默认向量DB |
| 视觉GUI | TeacherDB/ZhiTi/ExamSplit优先 | 必要时HTML+PDF.js+Canvas/SVG；PyQt候选，禁止先搭Electron/Tauri壳 |
| 动画 | HTML/SVG/Canvas + Playwright | 复用已有动画，必要时单个组件，暂缓通用物理引擎 |
| 媒体 | FFmpeg/LosslessCut | 不自研编辑器；下载及使用需授权 |
| 安全学生工具 | 独立本地Python/openpyxl或现有Excel | 不连接联网Agent；OS权限及网络阻断实测，非真正物理气隙不要宣称air gap |
| 版本 | Git/独立worktree | 规则/脚本版本化；真实大型/私密材料在本地权限目录，不进Git |
| 测试 | unittest/pytest+真实渲染 | 少量缺陷注入、独立审查按需；不自研QA平台 |

## 3 宿主适配
项目级核心Skill只有一份，优先宿主原生发现；验证发现/显式调用/脚本执行/文件权限/异常恢复/非项目不生效。Codex/Antigravity `.agents/skills/` 为优先路径；其他候选目录 `.zcode/skills/`、`.dsh/skills/`、`.workbuddy/skills/` 或企业CodeBuddy路径存在版本差异，先核实。ChatGPT普通聊天/项目/Work能力不同，手动上传必要非敏感资产即可。不能假定云端读取本地联接。Windows junction只在验证安全边界后使用；否则生成只读副本，清单记录源hash，禁止覆盖用户文件。默认不安装第三方Skill、不执行下载脚本。

## 4 集成阶梯与成本
直接调用→文件交接→CLI→薄适配→组件吸收/上游PR→小型自研；能满足即停止。许可证不明确不得复制源代码。主/备路线记录能力/版本/额度/数据权限/输入/输出/实测结果；切换针对失败原因。不自建调度/自动路由。
C0本地工具，C1已有订阅，C2明确免费额度，C3专用付费API默认关闭。付费必须明确本次价格上限、数据范围、重试次数及用户授权；未知费用停止。订阅不能擅自转为通用API或逆向凭证。记录操作时间、墙钟、额度、费用；无法取得Token则标unknown。

## 5 数据与交接
普通文件优先，必要时采用 contracts/ 最小清单；不强制所有Agent输出统一IR。每个任务独立目录，源、工作副本、输出、证据分离。用ID关联图片、原始页、题号；显式待处理状态；人工确认后锁定对应资产hash，输入变更则仅失效相关依赖。源坐标需注明页/单位/旋转/视口变换；不在未知坐标系自动裁切。任务中断可手动对话恢复，不需要状态机。禁止自动覆盖原始文件。
