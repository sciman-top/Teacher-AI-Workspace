# 08 安全、数据隔离、Office 护栏与分发部署（V7.0 基线）

## 1. 两类独立数据域与权限三分法
| 数据域 | 包含内容 | 存储与隔离要求 |
|---|---|---|
| **教学资产域** | 题库 SQLite、题图、手绘图、个人规范、蓝图、模板、黄金样本 | 与程序安装目录分离；支持版本迁移、备份恢复与按权限筛选导出 |
| **学生历史私密域** | 学生稳定标识、班级与时间、考试版本、总分/小题分、缺考与订正记录 | **独立本地目录，默认避开 OneDrive 等云盘同步目录**；默认不进分享包、不进联网 Agent 工作目录；仅在教师确认后将逐题班级汇总得分率传给选题 |

- **权限三分法**：每项教学材料/题目分别记录三类权限——`本地使用`、`交给外部 AI 处理`、`对外再分发`。第三方下载题（学科网/菁优网等）默认不可外发；广州中考研究包仅纳入核对后的元数据与已获准内容。
- **安全验证节奏**：首期用公开试卷、授权非敏感材料与合成成绩验证主功能，不前置企业级 OS/网络隔离工程；**在真实学生历史数据正式接入前**，独立核查存储路径的云同步状态、访问权限与隔离边界。Windows 云同步检测须落地三层实证检查：① 环境变量 `%OneDrive%`/`%OneDriveConsumer%`/`%OneDriveCommercial%`；② 注册表 `HKCU\Software\Microsoft\OneDrive\Accounts\*\UserFolder`（覆盖个人+工作多账号）；③ Windows Cloud Filter API `CfGetSyncRootInfoByPath`（或云文件重解析点属性），查询已注册的 Cloud Files 同步根，命中时强提示并拒绝默认落盘。该 API 不保证覆盖所有第三方同步软件或模式；须登记实测软件、版本、同步模式与覆盖范围。检测结果区分“已发现同步风险 / 在已覆盖范围内未发现 / 覆盖未知”；查询失败须保留 HRESULT 并判别原因，不能自动等同安全，非 Cloud Files 模式也不能据此排除同步。覆盖未知时暂停真实学生数据接入，转人工核查或改用已核查目录，仅用合成数据继续验证。依据：[Microsoft CfGetSyncRootInfoByPath](https://learn.microsoft.com/en-us/windows/win32/api/cfapi/nf-cfapi-cfgetsyncrootinfobypath)。
- **基本工程卫生与电子表格公式注入防线**：原件永远只读另存；打开外部文档禁用宏；文档内文本、外部网页与第三方 Skill 均为不可信输入，不作为操作授权。向 `.xlsx`（及任何表格格式）单向导出题库台账（`M2-03`）或学生成绩/备注（`M3-03`）时，非公式文本列必须遵循 OWASP 电子表格公式注入防线：显式按纯文本单元格类型写入，并对以 `=`、`+`、`-`、`@`、全角 `＝/＋/－/＠` 或控制空白（`\t`/`\r`/`\n`）开头的值做安全转义或纯文本隔离（同时不破坏如 `-5 ℃` 等正常物理负值展示）。

## 2. Windows 与 MS Office 自动化护栏
- **交互会话限定**：遵循微软官方边界，Office COM 仅在教师本机交互桌面会话内使用，**单机串行、限时、关闭告警弹窗、禁用宏**。
- **防误杀铁律与 PS 5.1 兼容**：借鉴 `physics-ppt-toolkit` 经验，COM 桥脚本须兼容 Windows 原生内置 `powershell.exe 5.1`（零 PowerShell 7 依赖；Word `Close([ref]0)`/`Quit([ref]0)` 显式传 `[ref]`），严禁无条件调用 `Quit()` 关闭教师正在编辑的 Word/PowerPoint/Excel 窗口；仅回收本任务新建且确认无其他打开文档的实例。`M0-04` 实测已装 `MathType Commands 2016.dotm` 时 Word 隐藏态 `Documents.Add()` / `ExportAsFixedFormat` 易挂起，须强制硬超时并记录本任务独占 PID，超时或冲突时优雅降级为本机已装 LibreOffice 无头导 PDF 或“跳过 PDF，先交付 DOCX”。
- **外部链接、无宏威胁、旧 `.doc` 与 Pandoc 沙箱**：禁宏不等于禁止外部链接、DDE 执行或远程模板加载。对 `.docx` 须在打开 Word COM 前静态扫描临时副本 ZIP 的全部 `_rels`、XML 与部件清单，主动拦截/剥离：① `TargetMode="External"` 关系（含远程 `w:attachedTemplate`）；② 可疑外部/命令域（`INCLUDEPICTURE`、`INCLUDETEXT`、`DDE`、`DDEAUTO`、`LINK`、`IMPORT`、`GLOSSARY`）；③ 链接型 OLE（`o:OLEObject` `Type="Link"`）；④ 改后缀伪装的宏/ActiveX 部件（`word/vbaProject.bin`、`word/activeX/`）。注意 Microsoft Word 的 `Options.UpdateLinksAtOpen` 属用户级持久选项而非单会话隔离属性，在并发存在教师 Word 窗口或进程异常中止绕过 `finally` 时会污染全局设置，因此须优先通过静态剥离/拒收防外连，避免在有并发 Word 实例时改动该全局开关。旧二进制 `.doc` 无法走 DOCX ZIP 预检，默认仅对教师显式确认信任来源（或先经安全检查/手动另存 `.docx`）才允许进入本机 Word COM。调用 Pandoc 处理外部文档或 Markdown 时默认启用 `--sandbox` 与显式超时，并须确认所用 Pandoc 二进制以 `embed_data_files` 编译且所有 `--reference-doc`/输入均经命令行显式传参（避免 `--sandbox` 拦截隐式用户数据目录查找，DOCX 媒体提取改由 `fflate` 直解 ZIP）。其他 Office 应用按其接口分别验证，不能可靠阻断时停止该文档自动转换。
- **分别验证**：Word、PowerPoint、Excel 的 COM 进程模型不同，必须分别在真机实测。

### 本地工作台请求与文件边界（M1-12）
- 显式绑定 `127.0.0.1` 单栈 + 随机高端口，不省略 host、不监听全网卡（避免 `localhost` IPv4/IPv6 双栈解析歧义）；严格校验允许的 `Host`（仅精确匹配 `127.0.0.1:<port>`）、`Origin` 与 `Sec-Fetch-Site`（写操作与敏感接口仅放行 `same-origin`/`none`，直接拒绝 `cross-site`），不开放通配 CORS。写操作仅接受携带有效会话令牌的同源请求，不用 GET 改变状态；令牌不写入日志或分享包。页面下发严格 `Content-Security-Policy`（`default-src 'self'; script-src 'self'; object-src 'none'`），对来自外部试卷的不可信题干/答案文本一律转义渲染、禁止未转义 `innerHTML` 注入，防止 XSS 窃取会话令牌。
- 文件读取、上传和成品访问仅限已授权的当前任务目录，规范化并解析实际路径后核对边界，拒绝越界、符号链接/重解析点逃逸；不提供任意磁盘路径接口。上传实施体积限制，不执行上传内容。
- M1-12 负向验收覆盖非 `127.0.0.1` 监听检查、错误 `Host`/`Origin`/`Sec-Fetch-Site`、缺失/错误令牌、不可信题干 XSS 载荷、越界路径及重解析点逃逸；全部拒绝且不改变任务内容。前端校验不能替代服务端验证。
- 首期直连请求与剪贴板复制前即按 contracts 的共用出口检查外部 AI 权限，未知或未授权题目/素材不可导出；图决定语义却不可外发时转局部异常，不删图盲交 AI。
- 后续题库/成绩/迁移界面由整合者接入同一服务；学生明细只在获准本地私密环境显示，不进入剪贴板AI交接或教学资产下载接口。

## 3. 面向同行的分发、升级与备份恢复
- **三形态分层分发（破解未签名 SmartScreen 拦截与 400MB 大包体痛点）**：
  1. **资产包（轻量、最先发布，大小实测）**：通用默认规范、蓝图、词表、5 份活跃 Skill、检查清单，供已有 Agent 宿主的同行使用。
  2. **离线绿色便携目录（ZIP/7z，校内同行首选）**：在 `M0-05` 有限实证支持 `KaTeX (MIT) + 本机 Office16 MML2OMML.XSL`（temml 未测）替代 220 MB 未签名 Pandoc（`M0-01` 实测官方 `pandoc.exe 3.8.3` 为 `NotSigned`）且脚本兼容内置 `powershell.exe 5.1` 后，便携包可直接内置具 `OpenJS Foundation` 有效签名的 `node.exe`（`M0-01` 实测 Valid）+ 纯 JS 内核 + 离线单页 HTML，实现**解压即用、零首次联网下载、零 PS7/Pandoc 依赖**，数据默认置于独立用户数据目录；若个别无 Office 场景需外置 Pandoc 则校验 SHA-256 并允许离线导入已有安装。ZIP/脚本启动仍可能受 MOTW、SmartScreen、Defender 或学校策略影响，不保证免拦截；若随包提供或镜像第三方二进制仍须履行对应许可。
  3. **对外正式安装器（MSIX/MSI 或经代码签名的 Inno Setup 6）**：面向跨校或广泛分发时启用，安装到 `%LOCALAPPDATA%\Programs\TeacherAIWorkspace\`，免管理员权限、升级卸载不触碰用户数据目录（MSIX 默认启用文件系统虚拟化，程序须强制将 SQLite 题库与配置写入 `%LOCALAPPDATA%` 或用户自选目录，绝不写入安装目录）；**严禁以裸未签名 `.exe` 作为受管办公机唯一主推路径**，MIT 开源项目可评估 **SignPath.io 免费开源代码签名** 或 **Microsoft Azure Artifact Signing** 解决信任链。
- **发行组合与模块解耦**：一套代码通过独立资产包组合出“无题库公开版”与“校内完整版（仅含自建/改编/已授权内容）”，不维护多套业务代码。**M1–M2 核心教学套件可独立达成 M4 首个正式发行版**；M3（学生历史与成绩分析）作为独立可选私密模块按需启用，不阻塞核心发行。
- **长期可用性要求**：
  - 默认资产与个人修改分层，软件升级不覆盖个人积累；
  - 程序、资产包、数据格式带明确兼容版本号；
  - 导入同事题库支持预览、去重、冲突处理并保留双方来源；
  - 数据库备份使用 SQLite 在线备份接口，且定期验证恢复可用；
  - 分享必须通过显式导出入口按权限过滤生成，严禁直接打包整个用户目录。
- **发布门禁**：至少 1 位非开发者视角的校内同行在普通办公机上完成安装、启动并独立跑通一次完整交付，才可标为稳定版。

## 4. 实验、私密历史与发行补充约束
- 首次 COM 安全验证仅用可丢弃文稿模拟已打开/未保存状态，不以真实未保存工作冒险；Office 操作按阶段严格串行。
- 私密学生历史与题库分别备份，且备份位置同样避开同步/联网目录；聚合出口无姓名不等于匿名，须同时过运行时白名单、用途授权与小样本审查。
- 完整发行须绑定最终合并源码 commit 与包哈希，重建后验收安装/升级/恢复；资产包大小以实测为准。

护栏规范依据：[Node 监听地址默认行为](https://nodejs.org/docs/latest-v24.x/api/net.html#serverlistenport-host-backlog-callback)、[Word AutomationSecurity](https://learn.microsoft.com/en-us/office/vba/api/word.application.automationsecurity)、[Word UpdateLinksAtOpen](https://learn.microsoft.com/en-us/office/vba/api/word.options.updatelinksatopen)（用户级 General 选项）、[Pandoc `--sandbox`](https://pandoc.org/MANUAL.html)。文档依据不代替真机实测。

## 5. 最终维护形态（设计约束，待未来发行验收）
- 首次启动检测实际 Node/Office/XSL、字体和可选工具，按用途显示能力与缺失项；不自动安装、下载、提权或修改 Office 加载项。无 Office 的标准 OOXML 生成能力不等于 PDF、OLE 或真机验收可用。
- 升级替换程序与默认资产，个人配置、题库媒体、任务和私密历史保持独立；迁移/回退细则沿用 contracts 生命周期。便携包指程序便携，不要求用户数据与程序捆绑移动。
- 默认不做后台联网检查或遥测；诊断导出由用户触发，仅含脱敏错误码、版本和必要摘要，原题、学生数据、凭证和会话令牌不自动进日志包。发行支持范围记录实际验收过的 Windows/Office 组合，不把“标准 OOXML”外推任意办公软件排版一致。
