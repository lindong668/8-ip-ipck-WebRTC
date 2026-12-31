# Doviren — hub.piccalc.com

免费双语在线工具站：56 个浏览器端小工具 + IP 查询 + 域名解析查询 + DNS 实测数据 Lab。
英文为主，中文（`/zh/`）同步。

- 线上地址：https://hub.piccalc.com/
- 部署：Cloudflare Workers，推 `main` 分支后自动部署，约 2 分钟上线。
- 版本：看线上 `/version.txt` 的 `BUILD_ID`（如 `HUB-V155-20261205`）；每次推送都会升版本号，提交信息里也带版本号。

## 现在的状态（2026-12-05）

- 可索引页 248 个，站点地图 248 条、全部带最后修改日期：https://hub.piccalc.com/sitemap.xml
- 14 个试点答案页（中英各 7 个）正在验证收录，2–4 周后看 Google Search Console 数据再决定是否扩量。
- 旧站 301：四个旧站（box.599568.xyz、nav.599568.xyz、dns.599568.xyz、ipck.piccalc.com）共 211 条一对一重定向到本站，走 Cloudflare 批量重定向，**不要动**。
- Google Search Console 已验证（DNS 方式）；必应已验证（HTML Meta 标记）。
- 暂不放广告代码，目标先做流量；以后挂 Google AdSense。
- 每周看一次 Search Console（首次约 2026-12-11）。

## 更新日志

### v2.11（2026-12-31）手机端导航按钮缩小
- 用户手机实测 v2.10 两行按钮比站名图标还大。手机端字号 17px→14px（域名解析查询 13px 防换行）、按钮高 48px→36px（与右上角语言选择框齐平）、间距 8px→6px；按钮加工具卡同款右上+左下切角（clip-path），选中黄框跟切角走；桌面端不变，英文版同理。资产缓存版 210→211。URL/canonical/试点/211 条 301 未动。

### v2.10（2026-12-31）手机端五大类导航两行大按钮
- 用户手机实测：顶部五大类字太小，IP 查询/域名解析查询注意不到。手机端（≤680px）改两行大按钮：第一行在线工具/IP 查询/域名解析查询，第二行导航目录/实测实验室，17px 加粗、48px 高、带边框底色；只有当前选中页黄框黄字，其余白字中性边框，IP/DNS 不常驻高亮。桌面端不变，英文版同理。
- 实现：src/index.js wrapper 内联样式 + 按路径给选中链接打 is-active，hub.css/hub-unify.css 同步同款；资产缓存版 209→210。推送前已同步远端 2026-12-28 周度 DNS bot 更新，URL/canonical/试点/211 条 301 未动。

### v2.09（2026-12-27）首页黄底按钮黄字看不清修复
- 根因：全局黄字链接规则 `main a:not(...)` / `body a:not(...)` 没排除 `.btn-primary`，高优先级把黄底按钮文字压成黄色；中英首页「全部 56 工具 / All 56 tools」中招。
- 修 hub.css + hub-unify.css 两处：黄字规则排除 btn/btn-primary/cta/nav-cta，黄底按钮类统一黑字 `!important`；全站同类黄底（alltools/btn/cta/nav-cta/is-active/图标块/selection/ipck-run-main）逐类核过均为黑字。资产缓存版 206→209 防旧 CSS。URL/canonical/试点/211 条 301 未动。

### v2.08（2026-12-26）IP 库月度更新防误删 + 手动更新 12 月版
- token 无 Workflows/Actions 权限，workflow 改不了也手动触发不了；改把 asn-category.json 挪到 assets/ 根（ip.js 新路径优先、旧路径兜底），1 月 1 日 workflow 整目录重建 geo 也删不到类别表。workflow 本地修复稿已备，待 token 加 Workflows 权限后补推。
- 线上库仍 2026-11 版（12-02 bot 更新被 12-03 仓库重置冲掉），本次本地拉建 2026-12 版推送。

### v2.07（2026-12-25）Lab 英文页数据矛盾修复
- lab/type-mismatch 英文版：12-14 周度批次（GitHub 出口）测出 0 条类型不符，页面却残留旧批 24 条标题、空表格、空域名。改成两批对照：最新批 0/560、旧批 24 条 wikipedia.org 行逐条列出；TCP 对照段数字与表格对齐（32/40 含所查类型）。
- lab/public-resolvers 英文版：超时表为空表，补「本批无超时」行，标题去误导。
- 生成器 tools/lab_content.py 同步去旧批静态标题、TCP 句改真实计数，防下周批次复发。两页 sitemap lastmod 2026-12-25。


### v2.06（2026-12-20）WebRTC 看不清整类修复
- 用户截图两处：检测中主按钮黑字深底、泄露结果白底浅字。根因是 network.css 旧浅色皮肤层 !important 状态色没被装甲层覆盖。
- 整类翻深：verdict 三态（ok/leak/gray）、error-box、hint/risk、badge/tag、diag 三态、cross、net-legend、subject、loading/spinner、progress、表格滚动条、卡内链接全部深底亮字；禁用态整类（主按钮检测中黄字深棕底、普通/幽灵按钮、输入框、DNS 按钮）可读。样式表 ?v=206，worker 改写正则兼容已有 ?v= 串。
- 旧截图全更新防缓存：93 张站内图（shots 92 + og.png）已是当前黑黄风且与对应页面对齐，线上哈希与仓库一致；同名 URL 被浏览器缓存旧图，worker 给全部 shots/og 引用打 ?v=206 强制取新图。

### v2.05（2026-12-20）IP 页按钮配色收尾
- v2.04 深色字规则误伤 IP 页普通/幽灵按钮（清空黑字黑底、查询该 IP 白底）；普通按钮恢复深底浅字、幽灵按钮透明浅字、主按钮黄底深字。样式表 ?v=205。

### v2.04（2026-12-20）黄底黄字修复
- v2.03 全局链接黄字覆盖了黄底按钮/激活页签：首页「全部 56 工具」、DNS/IP 激活页签、工具按钮文字改回深色；IP 页禁用态「查询该 IP」保持深底灰字。样式表 ?v=204。

### v2.03（2026-12-20）整站逐页点查修复：错位/白底/旧截图/favicon
- 左边缘统一：hubcrumb、导航/指南/Lab 内层 980 容器、DNS/IP 动态页模块头与内容统一到 1180 容器 24px 左缘，返回主页与标题同线（修用户红框两处错位）。
- 残留浅底翻深：answers 表格、lab-answer、guide info、代码块、IP 风险提示等白底浅字清零；旧绿链接与暗色列表字在黑底提亮。
- 旧截图全换新：92 张 shots（导航评测/指南/Lab/分类索引/OG/answers）按对应页面真实标题与表格数据重绘为 ARMOR 黑黄风，Lab 图数据与当前页面对齐（旧图为 2026-12-02 的 519/41，现页为 2026-12-14 的 560/0）；og.png 同步换新。
- favicon 全套换新：favicon.ico（16/32/48/64）、apple-touch-icon、icon-192/512 全部由切角 D 标重新生成（此前只有 svg 是新的，ico/png 仍是旧绿标）；图标与样式表链接打 ?v=203 防缓存。
- URL/title/canonical/试点页/正文未动；211 条旧站 301 与根域名未动。

### v2.02（2026-12-19）ARMOR 收尾：CSP 内联样式
- 品牌注入去掉内联 style（布局已由 hub.css/hub-unify.css 的 .brand 覆盖），消除 IP 页 CSP style-src 报错；IP 页禁用态按钮改深色。样式表版本 ?v=201→202。

### v2.01（2026-12-19）ARMOR 补修：IP 页白盒子
- 线上截图发现 IP 页顶部 runbar/lookup/diag 仍是白底（旧浅底层 `body .ipck-main>… !important` 优先级更高，字几乎看不见）；hub-unify.css 末尾加同级前缀强覆盖，按钮/输入框/面板一并压住。样式表版本 ?v=200→201 防缓存。

### v2.00（2026-12-19）全站 UI 重做：ARMOR 重工风（用户选定图）
- 按用户选定的黑底黄橙切角图落全站：顶栏切角 D 标 + DOVIREN 双色字标 + TOOLS // ARMOR // LAB + ALL 56 TOOLS 黄按钮；中英首页 hero 改 BUILT LIKE MACHINERY. / 像机器一样造出来 + 状态框 + UNIT-01~04 切角卡（QR/百分比/抛硬币/房贷，带搜索量）+ 分类药丸。
- 静态 274 页、工具页、指南、Lab、导航、答案页共用 hub.css 主题层；IP/DNS 动态页 hub-unify.css 同步翻深色装甲；favicon 换切角 D 标；样式表链接统一打 ?v=200 防一天缓存旧皮。
- URL/title/canonical/试点页/正文内容一字不动（首页 hero 文案按图改，原 lead 与实测数据行保留在 hero 下方）；211 条旧站 301 与根域名未动。

### v1.99（2026-12-19）第二批长尾查量改标题（剩余 44 工具页）
- 依据 seodata.dev 美国月搜索量逐词查剩余工具词（coin flip 122万、gpa calculator 67.3万、tip/due date calculator 各45万、dice roller 30.1万、color picker 24.6万、salary/time card calculator 各20.1万、json formatter 13.5万、sleep calculator 11万、base64 decoder 9.05万等），44 个英文工具页标题全改 Free+核心词在前（≤60 字符，去品牌后缀），描述改 ≤160 字符核心词开头带功能，og 同步；试点页、中文页、URL/canonical 未动。
- 首页 Popular tools 新增 Coin Flip / GPA Calculator / Tip Calculator 三卡；sitemap 改动页 lastmod 打 2026-12-19。

### v1.98（2026-12-19）修复 v1.97 head 误吞
- v1.97 正则误吞 12 个工具页 title/description 等 head 标签，已从原版恢复后以安全正则重做 v1.97 标题/描述，逐文件 diff 核对（每页仅标题/描述行变化）。

### v1.97（2026-12-19）按搜索量×CPC优化高价值工具页
- 依据 Keywords Everywhere 美国月量/CPC 排序（QR code generator、percentage calculator、mortgage calculator、loan calculator 等），12 个英文工具页标题改 Free+核心词在前（≤60 字符），描述从约285字符文学腔改 ≤160 字符带核心词与功能，og/twitter 同步；试点页未动。
- 首页 Popular tools 12 卡按价值重排，loan/compound/calorie/age/unit 进精选；sitemap 13 条 lastmod 打 2026-12-19。

### v1.96（2026-12-19）SEO 标题优化（免费工具审计）
- Lab 切片 10 页长标题去掉品牌后缀（问句保留），About/Privacy/Answers 索引短标题补长；试点页标题未动。
- 依据：Lighthouse + 自写爬虫审计（替代 Screaming Frog/Detailed SEO，免费）；英文工具页标题均长 51、已在 60 内。


每次推送都在这里记一条，最新在最上面。数字以推送时的实测为准。

### v1.95 — 2026-12-17（本次推送）— 低价值整改再上一档，60 个文件

- 剩余薄页清零：v1.94 后静态可见文本 <2000 字符的 21 页（中文 answers 索引与 7 个试点、中文分类 5 页、中文信任页 5 页、中文指南索引、英文 answers 索引、中文 HTML 实体工具）逐页手写扩写 668–929 字，具体数值场景、判断步骤与核对方法，每页 3 条站内内链，跨页重复句 0，URL/title/canonical 不动。
- 工具页补真实说明：中文低文本工具 18 页各补 523–671 字、英文低文本工具 14 页各补 736–819 字，均为具体输入输出验算、边界与核对方法，逐页对照工具 JS 实际行为写；顺手修正旧文与实际功能不符处（文本对比实为逐字 LCS 非按行、SQL 格式化删 -- 注释、字数统计换行计入总字符、进制转换只有 2/8/10/16 且用 BigInt、速度换算含节、哈希只有文本输入）。
- 中文首页与中文工具索引各补一段独有说明（624/585 字）；中文 DNS 页线上可见文本此前仅约 1188 字，补记录类型/TTL/查不到排查说明 1128 字，英文 DNS 页补独立成文的迁移收敛说明 963 字。
- 结果：sitemap 248 页中静态可见文本 <2000 字符只剩 8 个动态页静态壳（线上渲染均 >2000 字，中文 DNS 页补后约 2300 字）；新增站内内链约 150 条，改动页内链死链 0；改动 58 页 sitemap lastmod 打 2026-12-17；check_release PASS。

### v1.94 — 2026-12-17（本次推送）— 低价值内容整改

- 照根域 piccalc.com AdSense 低价值被拒问题整改 hub（子域随根域审核）：中文 nav 18 页、answers 中英 16 页、中文分类/指南/实验室薄页、信任页（关于/联系/隐私/条款/免责/数据权利/来源）逐页扩写真实独有内容（场景、判断标准、常见错误、计算复核），不套话、不改 URL/title/canonical，试点页 URL 不动。
- 可见文本 <2000 字符页由 63 降至 29（余为 8 个 JS 渲染动态页静态壳与中文页，中文 1600+ 字已属完整内容）。
- 改动页 sitemap lastmod 打 2026-12-17；ads.txt 正式授权行不变，未放广告代码。

### v1.93 — 2026-12-10（本次推送）— 4 个文件

- 修 DNS 查询 IPv6 地址不显示国家/国旗：AAAA 结果改走与 IP 查询页相同的离线库（idx6 分片）查归属，返回国家、运营商与 ASN；此前 IPv6 只硬编码认 Cloudflare 前缀，其余一律不显示。IPv4 逻辑不动。
- DNS 中英两页 sitemap lastmod 打 2026-12-10。
- README 补填 v1.92 条目 hash/时间（25d6915，2026-12-09 08:08）。

### v1.92 — 2026-12-09 08:08（25d6915）— 7 个文件

- AdSense 整改第一批：页脚统一注入 PicCalc 图片工具姐妹站链接（中英对应，与免责声明同处注入、不重复）。
- ads.txt 改为与根站相同的正式授权行。
- 联系页中英写清同一运营主体与两个邮箱用途；联系页 sitemap lastmod 打 2026-12-09。
- README 补填 v1.91 条目 hash/时间（608472d，2026-12-08 22:47）。

### v1.91 — 2026-12-08 22:47（608472d）— 5 个文件

- 修 IP 页手机导航旧样式根因：注入样式补 CSP nonce，不再被浏览器拦截，动态页与静态页一致。
- 菜单字号/间距自适应再收一档，本地无头浏览器实测 320/360/375/390/414/430/480/680 八档宽度、中文首页与 IP 页均完整显示不截断。
- README 补填 v1.90 条目 hash/时间（82faa9b，2026-12-08 22:39）。

### v1.90 — 2026-12-08 22:39（82faa9b）— 5 个文件

- 手机端菜单去掉粗点分隔，字号略收小保证小屏一排完整显示、不截断实验室；桌面端不动。
- README 补填 v1.89 条目 hash/时间（7d5ab3e，2026-12-08 22:37）。

### v1.89 — 2026-12-08 22:37（7d5ab3e）— 3 个文件

- 手机端导航内联样式全部强制生效，IP/DNS 等动态页与静态页菜单字号粗细间距一致，不被旧样式覆盖。
- README 补填 v1.88 条目 hash/时间（96547a8，2026-12-08 22:34）。

### v1.88 — 2026-12-08 22:34（96547a8）— 5 个文件

- 手机端菜单项之间加绿色粗点分隔，大小适中明显；桌面端不动。
- README 补填 v1.87 条目 hash/时间（8ffc5cc，2026-12-08 22:33）。

### v1.87 — 2026-12-08 22:33（8ffc5cc）— 5 个文件

- 手机端菜单字再加大加粗（700 粗细强制生效），间距自适应收紧保证一排放得下；桌面端不动。
- README 补填 v1.86 条目 hash/时间（7217c7f，2026-12-08 22:31）。

### v1.86 — 2026-12-08 22:31（7217c7f）— 5 个文件

- 手机端导航自适应屏幕宽度：菜单字号/间距、品牌字号/图标随屏幕宽度平滑缩放（clamp），小屏不挤、大屏不空；桌面端不动。
- README 补填 v1.85 条目 hash/时间（04cc44b，2026-12-08 22:29）。

### v1.85 — 2026-12-08 22:29（04cc44b）— 5 个文件

- 手机端菜单不再两端拉开：靠左紧凑排列，字号加大加粗变白；桌面端不动。
- README 补填 v1.84 条目 hash/时间（8729b59，2026-12-08 22:27）。

### v1.84 — 2026-12-08 22:27（8729b59）— 5 个文件

- 手机端导航间距微调：品牌与语言选择上移一点但保留顶部缝隙，菜单排在下方并留出行距；桌面端不动。
- README 补填 v1.83 条目 hash/时间（760b737，2026-12-08 22:25）。

### v1.83 — 2026-12-08 22:25（760b737）— 5 个文件

- 手机端（≤680px）导航改版：品牌左上、语言选择右上、五个菜单整排在下面；桌面端不动。关键布局内联注入防旧 CSS 缓存。
- README 补填 v1.82 条目 hash/时间（95907c2，2026-12-08 22:21）。

### v1.82 — 2026-12-08 22:21（95907c2）— 3 个文件

- 品牌图标加内联尺寸/样式防旧 CSS 缓存（hub.css 缓存 1 天，旧样式下图标也不会撑大变形）。
- README 补填 v1.81 条目 hash/时间（22ed3f5，2026-12-08 22:19）。

### v1.81 — 2026-12-08 22:19（22ed3f5）— 5 个文件

- 全站左上角品牌换成 V3 立体立方体图标 + E 白绿蓝渐变字（Worker 层统一注入，静态/动态页一致）；导航高度与链接不动。
- README 补填 v1.80 条目 hash/时间（a4cbac2，2026-12-08 22:03）。

### v1.80 — 2026-12-08 22:03（a4cbac2）— 5 个文件

- 中英 IP 页标题与描述补上家宽/机房检测（中文「家宽/机房检测与归属」，英文 Residential or Datacenter），经 src/seo.js 单源同步 og/twitter/结构化数据；网址、H1、canonical、导航与功能不动，不写纯净度。
- README 补填 v1.79 条目 hash/时间（48aad2f，2026-12-08 21:22）。

### v1.79 — 2026-12-08 21:22（48aad2f）— 4 个文件

- 接入 ipverse/as-metadata 免费 ASN 分类库（CC0，压缩后约 730KB）与现有规则互补：现有 ASN/组织名规则优先，判不出时用 ASN 类别兜底（hosting→疑似机房、isp→疑似家宽、business/教育/政府→疑似企业/机构）。
- 全量扫描 IPv4 地址段：未知由约 12.5% 降至约 0.01%；另约 15.6% 地址段离线库无 ASN/组织名，仍如实显示未知。
- README 补填 v1.78 条目 hash/时间（03491ee，2026-12-08 21:15）。

### v1.78 — 2026-12-08 21:15（03491ee）— 10 个文件

- 全量核查离线库 IPv4 地址段分类覆盖后扩充规则：新增疑似企业/机构类别，补全球常见家宽、移动与机房运营商/组织名；未知占比（按 IPv4 地址数）由约 38.6% 降至约 12.5%，另约 15.6% 地址段离线库无 ASN/组织名、如实显示未知。
- README 补填 v1.77 条目 hash/时间（efde777，2026-12-08 21:11）。

### v1.77 — 2026-12-08 21:11（efde777）— 3 个文件

- 补机房分类：Google Ireland（AS43515）等 Google/Microsoft/Meta 机房 ASN 与组织名纳入疑似机房，修复截图中 Google IP 显示未知的问题。
- README 补填 v1.76 条目 hash/时间（25fd7e5，2026-12-08 21:03）。

### v1.76 — 2026-12-08 21:03（25fd7e5）— 13 个文件

- IP 检测新增网络类型：根据离线库已有 ASN 与组织名启发式判断疑似家宽 / 疑似机房 / 疑似移动网络 / 未知，中英文 IP 查询与总览页同步显示；不接外部接口、不打纯净度分，另加不打分的风险提示（较低/中等/较高/未知），判断不了显示未知。
- 同步 src 分类逻辑、渲染、客户端兜底、双语文案与 6 个 network-runtime bundle；6 个 network 页 sitemap lastmod 补打到 2026-12-08。
- README 补填 v1.75 条目 hash/时间（8a851d5，2026-12-06 23:08）。

### v1.75 — 2026-12-06 23:08（8a851d5）— 5 个文件（删 2、新增 1、改 2）

- 仓库清理：删除 v1.74 误带入的 2 个 Python 缓存文件（`tools/__pycache__/build_lab.cpython-312.pyc`、`tools/__pycache__/lab_content.cpython-312.pyc`；推送前跑 lab --check 生成、被脚本按 git status 带入；位于 `tools/`、不被 Worker 引用，对线上零影响）；新增仓库根 `.gitignore`（`__pycache__/` 与 `*.pyc`）防复发——push 脚本按 `git status` 收集文件，忽略后不会再被带入。
- 网站可见内容零变化：未改任何页面、脚本与样式；sitemap.xml 一字未动（分布仍 124×12-05、124×12-06，总数 248）。
- README 补填 v1.74 条目 hash/时间（60d42cd，2026-12-06 22:23）。

### v1.74 — 2026-12-06 22:23（60d42cd）— 4 个文件

- 页脚 `/disclaimer/` 链接统一注入（方案 B）：`src/index.js` 新增 `injectFooterDisclaimer`，Worker 层对 GET + 状态 200/404 + `text/html` 响应统一注入页脚免责声明链接；无页脚块跳过（16 个 answers 页）、已有检查限定页脚块内、动态页多页脚块时选第一个含 Sources 链接的块注入、语言按页脚内容判定、分隔符原样复用；注入改动 body 时删除 `Content-Length` 头，避免页面截断。
- finance H1 对齐：`assets/zh/guides/finance/index.html` 仅 H1 改为「财务计算器：报价与到手差在哪」，与标题短 form 一致；该页 sitemap lastmod 本已是 2026-12-06，sitemap.xml 一字未动（分布仍 124×12-05、124×12-06，总数 248）。

### v1.73 — 2026-12-06 21:59（99e8d17）— 21 个文件

- Lab 页缺陷修复（P1–P9 + Q3）：zh aaaa 标题改回“，”版与 H1 统一；en public-resolvers 与 zh ttl-cache 的 ld+json 描述分别同步为 meta 长句版/手写版；7 个英文页 lab-sources 页名去 28 字符截断、引完整页名；8 个中文页 labtool 首句全部重写为各页 meta 描述逐字原文（单源规则，4 处半截句与双标点一并消除）；TechArticle ld image 6 页改成本页专属图；删英文 hub slices 块里非法嵌套的 h3；英文 type-mismatch “Of 40 UDP/53 replies”改为 “Of 40 UDP/53 queries, 38 came back”；16 页补 twitter:image:alt（=页面标题）；另中文 hub labtool “本页「index」”改为“本页”；Q1/Q2 维持现状。
- 生成器同步改动：`tools/build_lab.py`、`tools/lab_content.py` 与 16 个 Lab 页同步修，`rebuild_lab_pages.py --check` 16/16 逐字节复现、幂等，`check_release.py` PASS；本地渲染 16 页 × 桌面/手机两轮 0 失败。
- 16 个 Lab 页内容真实改动，lastmod 补打到 2026-12-06（8 个英文页 12-05→12-06，中文 8 页已是 12-06；分布 124×12-05、124×12-06，总数 248）。

### v1.72 — 2026-12-06 21:28（a8f024d）— 5 个文件

- Lab 生成器对齐（独立大活）：`tools/build_lab.py`、`tools/lab_content.py`、`tools/rebuild_lab_pages.py` 3 个工具文件；`rebuild_lab_pages.py --check` 16/16 逐字节复现已提交页、幂等，`check_release.py` PASS；16 个 Lab 页 0 改动、sitemap 未动。
- 修：导航旧名（Network/网络自查→IP Lookup/IP 查询）、中文 public-resolvers answer 数字颠倒、answer 里 `<code>` 被转义；补：og 图片宽高/alt、twitter 图片宽高、ld+json 完整 publisher/creator（含邮箱）、每页 figure、v131-labtool 段、lab-sources 段、lightbox.js、mx/txt/aaaa JSON 链接、3 页 h3、type-mismatch TCP 对照段、hub 版本段（每周一 03:00 UTC，下一次 2026-12-07）、hub slices 索引块、中文 CTA 空格。
- 漂移根因：已提交页与生成器在 v1.39 同批提交里就已分叉（页是生成后手工精修的成品，生成器只留初版骨架），其后 v1.46、v1.61 各加一层手工内容；本轮把生成器补齐到与成品一致（漂移清单见 LAB_DRIFT.md：+102/−428 行，数字零漂移）。页疑似错误 9 项（P1–P9：zh aaaa 标题≠H1、两页描述内外不一、英文 sources 截断、中文 labtool 双标点与半截句、LD 图片用默认图等）另行定夺，本批不动页。

### v1.71 — 2026-12-06 20:56（6a4327c）— 47 个文件

- 第 1 项：`src/seo.js` 头注释修正（仅注释，代码一行不动）：壳只是占位文件，线上由 `src/index.js` 的 `seoOverride` 逐项覆盖（title/描述/og/twitter 用 seo.title、seo.desc，og:image 按 seo.ogImage 换专属图；壳 LD 是壳自有变体，url=页面 canonical 且带邮箱）；v1.70 的 webrtc 中文壳 80→88 字是前车之鉴。
- 第 2 项：27 页过期 lastmod 补打到真实改动日 2026-12-05（v1.61 的 25 页 + v1.63 的 2 页；方法 B 单提交取法是错的——bca6c94 是 2026-12-06 的提交、只改 10 个非页面文件，已按窗口 diff B′ 修正；命令写 12-06 与期望分布矛盾，已按真实改动日 12-05 执行）。打后分布 0×2026-12-04、132×2026-12-05、116×2026-12-06，总数 248/248。
- 第 3 项（P2 复核）：(a) slogan 当 og:title 不属实（v1.56 F04 已修，5 页 og:title 全部 = `<title>`），关闭；(b) 中文标题超 30 字修 2 处（ilovepdf 36→29、smallpdf 34→29，5 槽位同步），36 处保留（各有理由：试点页观测期、用户定的 /zh/dns/ 41 字、Lab noindex、仅超 1 字、无干净改法等），另 2 处 seo.js 标题提案（/zh/network/ip/ 33→30、/zh/network/webrtc/ 32→30）本批一并执行、壳已重生成；(c) markdown 描述 167 字不属实（v1.56 F03 已重写 156 字，全站 0 页 >160），关闭；(d) 5 个中文分类页偏薄不属实（1844–3078 字，结构中英一一对应、远超 ≥800 线），关闭，不补。
- 第 4 项 + 延伸：82 处正文旧名清零（9 文件：F06 改名后正文残留的旧名变体）+ 65 处跨页引用改 59 处（35 文件：56 链接文字 + 2 分类表 + 1 ld+json 描述）；未改 18 处全部只在 `data-search` 搜索关键词属性内（6 处大写 + 12 处小写），页面不可见、不进索引，保留可让用户搜旧名仍命中（`app.js` 的 utilixoFilter 做子串匹配）。
- 第 5 项（页脚 /disclaimer/ 链接）：未做。页脚来自 4 个互不统属的位置（258 个静态文件内联页脚有 26 种写法、Worker `hubFoot()` 只服务动态页、`build_seo.py` 只管 8 个壳、`build_lab.py` 只管 lab 页），不存在全站共享来源；只有两个首页页脚有 Disclaimer 链接。后续选项 A（脚本批量改 256 文件 + 3 模板）、B（Worker 层统一注入）、C（维持现状）留待定夺。
- sitemap：本批 43 个内容改动页的 lastmod 已是 2026-12-06（真实改动日），统一打 lastmod 时 0 页需移动（两批 40+3 执行，脚本 0 newly stamped、文件 md5 不变）；分布仍 0×2026-12-04、132×2026-12-05、116×2026-12-06，总数 248/248。
- 发版前检查：`tools/check_release.py` 全 PASS；`python3 tools/build_seo.py --check` 8/8 OK；本地 43 页逐页渲染核对（标题/H1/新名/链接）+ Playwright 10 页 × 桌面/手机抽查（CSP 0 违规、旧名 0 残留）+ DNS 查询出 A 记录 + BMI 72/175 得 23.5。

### v1.70 — 2026-12-06 20:30（8b2627a）— 4 个文件

- 新增 `tools/build_seo.py`：8 个动态页静态占位壳与 `src/seo.js`（DYNAMIC_SEO）同源生成、可复现；`--check` 逐字节比对 8 壳全空、零漂移；二次运行零改动（幂等）。壳的 LD 变体（Organization/WebSite url=页面 canonical + 邮箱）与固定默认 og 图 `/og.png` 按壳自有格式生成，seo.js 的 ogImage 只在线上由 seoOverride 替换。
- webrtc 中文壳 3 处描述补全 88 字：`assets/zh/network/webrtc/index.html` 的 meta description / og:description / twitter:description 由截断的 80 字（以“无法判定。”结尾）改为与 seo.desc 及壳内 LD 一致的完整 88 字（以“；检测不留存数据。”结尾）；线上实际输出本就是 88 字（seoOverride 覆盖），修壳线上零可见变化；该页 lastmod 已是 2026-12-06，不再打。
- 其余 7 壳一字不动；`src/seo.js` 不动（头注释“壳与线上逐字一致”与实测不符是遗留问题，本次不改）；sitemap 不动（总数仍 248/248）。
- 发版前检查：`tools/check_release.py` 全 PASS；`python3 tools/build_seo.py --check` 8/8 OK；`python3 tools/build_seo.py` 二次运行 0 改动。

### v1.69 — 2026-12-06 20:01（485a9c8）— 10 个文件

- L01：中文 DNS 页改名「域名DNS解析查询」（用户 19:50 定）：标题 41 字「域名DNS解析查询 — A、AAAA、MX、TXT、CNAME | Doviren」（AAAA 保留、DNS 与域名两个词都有了），H1/LD 名/og:site_name/页头 span 同步；英文 `/dns/` 标题 48 字一字不动；L02A 短 form 不再单独做，页面名就取这个新名。
- L03：全局 CSP_POLICY 在 `report-uri` 前加 `frame-ancestors 'self'`（防点击劫持加固，一行改动）；network 页与 `/api/health` 自有策略不动；全库 `<iframe` 0 处；跨域试嵌实测被拦截。
- L04：`tools/gen_build_meta.py` 支持 `WORKERS_CI_COMMIT_SHA`（SHA 优先级 env[:7] > git > 内容哈希；版本号优先级 --version > 已提交 buildId > git log）；后台构建命令由用户在 Settings > Build 填好，本版 BUILD_SHA 是否对上以线上 `/version.txt` 为准。
- L05：删 `app.js` 第 134–207 行同意横幅死代码（74 行）+ 死 CSS 两处各 13 行；主题切换/搜索过滤/复制按钮回归通过（BMI 页 + 分类页过滤实测）。
- sitemap：只 `/zh/dns/` 一页可见内容变了，lastmod 已是 2026-12-06 不动；分布仍 27×2026-12-04、105×2026-12-05、116×2026-12-06，总数 248/248。
- 发版前检查：`tools/check_release.py` 全 PASS；本地渲染门禁（/zh/dns/ 标题/H1/og/LD 全同步）+ CSP 响应头抽查 + app.js 回归 + gen_build_meta 四项模拟全部通过。

### v1.68 — 2026-12-06 19:48（e9014ef）— 3 个文件

- sitemap lastmod 补打：108 页从旧日期补到 2026-12-06（106 页 2026-12-05→2026-12-06、2 页 2026-12-04→2026-12-06），分布 27×2026-12-04、105×2026-12-05、116×2026-12-06，总数仍 248/248。
- 原因：v1.66 改名改了这 108 页的标题/H1/og/ld+json，可见内容变了但 lastmod 没打，Google 复爬会晚几天到几周；补打的是真实改动日（2026-12-06），让 Google 尽早复爬改名后的标题。
- 可见内容一字不动：只改 sitemap 日期，页面本身、标题、H1 均未变；分 3 次打（40/40/28，每次 ≤40 条 guard），一次推送。
- 发版前检查：tools/check_release.py 全 PASS；108 页清单经两种方法交叉重算一致（sitemap×git 日期比对、v1.66 diff 116 页减已打 8 页）。

### v1.67 — 2026-12-06 13:04（d1e49a2）— 8 个文件

- K01：3 个中文动态页 H1 与标题主题对齐（标题不动）：/zh/network/「网络总检」→「IP 查询」、/zh/network/ip/「IP 归属查询」→「我的 IP 地址查询」、/zh/network/webrtc/「WebRTC 泄露查询」→「WebRTC 泄露检测」；src/i18n.js 中文键 + 3 个中文 network-runtime bundle 各同步 1 处。
- K03：src/index.js:204–205 注释改成与实测一致（ld+json 是非执行数据块、不受 script-src 拦截，Report-Only 实测 0 上报；第 244 行 nonce 为防御性保留），代码一行不动。
- K02 关闭：/zh/dns/ 中文标题保留 40 字现状（含 AAAA），未动。
- sitemap 只给 3 个 H1 变化页打 2026-12-06 lastmod（/zh/network/、/zh/network/ip/、/zh/network/webrtc/），分布 29×2026-12-04、211×2026-12-05、8×2026-12-06，总数仍 248/248。
- 发版前检查：tools/check_release.py 全 PASS；本地渲染核查桌面+手机通过。

### v1.66 — 2026-12-06 10:33（fb3e854）— 143 个文件

- 中文工具名改名：全站中文“DNS查询”→“域名解析查询”，英文 DNS Lookup 不动；共 227 处实际替换（228 处扫描计数减 1 处保留注释与 2 处重叠计数），网址/slug/canonical 不动，技术术语里的 DNS 不动。
- 标题字数：DNS 页 title 40→40 字（AAAA 保留）；首页中文 title 31→30 字；线上真实 H1 `域名 DNS 解析记录查询` 13 字 → `域名解析记录查询` 8 字。
- sitemap 打 lastmod 5 条（/zh/、/zh/dns/、/zh/guides/dns/、/zh/guides/、/zh/about/，2026-12-05→2026-12-06；/zh/404/ 不在 sitemap，未打；仅导航变的页不打），总数仍 248/248。
- 发版前检查与本地渲染核查结果见 V166_PREP.md。
- 发版前检查：tools/check_release.py 全 PASS；本地 248 页渲染 grep 0 命中；浏览器逐页复测桌面+手机通过，DNS 查询出 A 记录，CSP 违规 0 条。

### v1.65 — 2026-12-06 01:47（bca6c94）— 10 个文件

- CSP：全局策略与 network 页 nonce 策略放行 Cloudflare Web Analytics 信标（static.cloudflareinsights.com）；全局 CSP 改每响应新鲜 nonce，使边缘注入的行内脚本（`__CF$cv$params`）放行、不再违规（network 页 0 违规已证明该路可行）。
- 对比度全修（A 组扫描 2804 条全覆盖）：P0 webrtc 免责声明白字改深色 #243746（1.06→11.54）；导航 meta 绿字 #66aa77→#2e7d46、工具卡片描述 --tx3→#5f6b7d、Copy 按钮橙渐变加深（白字 2.15→5.56/7.80）、相关链接小字、图注、DNS hero 正文、hero 内链接、状态提示青字（.ok-t #0D9488→#0F766E）全部 ≥4.5；本地 12 页 × 桌面/手机 × 浅色/深色 48 次加载 0 flagged，实测颜色与截图复核通过。
- `/zh/dns/languages/` 404 本次未修：根因是 index.js 把它映射为 `/zh-CN/languages/` 而 dns-handler 只认 `/languages/`，且语言总览页只有英文版、无中文版，最小修复会错发英文内容、canonical 错位，留待定夺；该 URL 不在 sitemap，sitemap 不动。
- sitemap 不动（颜色修复不打 lastmod）。

### v1.64 — 2026-12-06 00:04（`15203d5`）— 9 个文件

- 全站 CSP 转强制（DNS 页 3 段行内脚本外链化、404 页 1 段外链化、全局强制头、network 页豁免沿用 nonce 策略）。

### v1.63 — 2026-12-05 23:30（`f2278da`）— 35 个文件

- 豆包第 5 轮 J01–J08 全修（用户确认）：J01 两份线上核查报告进仓库 _VERIFY/（v161、v162）；J02 首页与 /tools/ 的 4 行头图说明 H3 改为 <p>（文字不动）；J03 10 个分类页合并重复含义的 H2 标题（正文一字未动，合并后每页 H2 3–4 个）；J04 4 个动态页（webrtc/dns × 中英）各做一张 1200×630 专属分享图（另修 seoOverride 使 DNS 页 og:image 真换图，之前只补尺寸不换图）；J05 英文 network 页旧名清零（i18n.js 3 行：Dashboard→Overview、Network Info→IP Lookup，/network/ H1 改为 IP Lookup、Network Overview 降为第一节 H2）；J06 CSP 转强制：策略 img-src 补 blob:，8 个试点页从观察模式转强制（本地强制测试桌面+手机 16/16 通过、0 违规），同意横幅 onclick 改 addEventListener、隐私链接修正；J07 5 个中文标题改短（24/30/23/24/23 字，均 ≤30，H1 不动，DNS 标题保留 40 字），另同步 3 页相关链接框里指向 Photoshop 指南的旧标题锚文本；J08 README 补 lastmod 规则句。
- sitemap 不动（J07 的 5 页 lastmod 已是 2026-12-05，无需重打；仍 248/248）。

### v1.62 — 2026-12-05 22:36（`232b746`）— 3 个文件

- DNS 查询页深色模式修好（用户手机反馈）：iPhone 开深色模式时 /dns/ 与 /zh/dns/ 的文字变浅、底还是浅的，标题和正文看不清。根因是旧 DNS 站的一段 `@media (prefers-color-scheme:dark)` 只把文字颜色改浅，而 hub-unify.css 用 `!important` 把整站底色钉死在浅色，浅字配浅底。全库仅此一处系统深色模式规则，已删掉；DNS 页在深色模式下也按浅色渲染，与关闭深色模式时一致。Node 直测中英 DNS 页 12 项全过；线上深色/浅色模式实测通过。
- sitemap 不动（可见内容没变）。

### v1.61 — 2026-12-05 20:36（`10d1bbe`）— 372 个文件

- 豆包第 4 轮 H01–H05 全修（用户确认）：H01 全站 CSP 准备——112 个工具页的 350 个行内事件属性改 addEventListener 绑定、242 段行内脚本外链化为 114 个新 .js（assets/assets/js/tools/，共享 theme.js + date-picker.js），行内脚本与事件属性双双归零；CSP 观察模式新加 base64、图片压缩工具页（中英文共 6 页，BMI 早已在列）；H02 英文长文章补 73 个 H3（13 页，正文逐字未动）；H03 分享图补尺寸与 alt（248 页五项齐全，alt 一律为页面标题；重要发现：98 页图实为 1200×675 不是 1200×630，按磁盘实测写才没写错，26 页旧 height 630 已纠正）；H04 两导航目录页加 H2，标题层级不再跳级；H05 四小项：5 份线上核查报告进仓库 _VERIFY/、/zh/dns/ 占位标题与线上统一、"HTML每"→"HTML 每"、贷款表加 nowrap 不再从中间折行。
- lastmod 只打可见内容变化的页：新打 4 条（/about/、/guides/generate/、/guides/text/、/privacy/，其余 12 个已是 12-05）；sitemap 仍 248/248（32×12-04 + 216×12-05）；D-① 的 29 条继续保留 12-04。只有正文有实质修改的页面才更新 lastmod；导航改名、批量替换标签不算。
- 本地浏览器 H01 122 页×2 视口 244 次 + 各组抽查全部通过；发版前检查 17 项全过；线上核查见 LIVE_CHECK_v161.md。

### v1.60 — 2026-12-05 17:57（`e5b88b7`）— 122 个文件

- 国旗修复（用户反馈：中国国旗只有红底没有五角星）：全库核查 247 面国旗，120 面破损——SVG 里的 id 属性被某次处理整批删掉了，但引用还在（`<use xlink:href='#cn-a'>` 指向不存在的 id），五角星、星条、太极四卦、法轮等图案全部没画出来；中国、美国、韩国、印度受影响最明显（日本、巴拿马等地的缺失引用是裁剪路径，丢了不影响显示）。120 面全部用上游 flag-icons 4x3 原版文件替换（逐个核对：去 id/空白后与本地逐字一致、XML 合法、引用全部闭合；其余 127 面未动，与上游仅元素顺序差别、显示一致）。复核 247 面 0 悬空引用；修前修后截图逐面核对，中国五星、美国 50 星、韩国四卦、印度法轮全部画出来了。
- 本地浏览器复核：发版前检查 17 项全过；线上核查见 _VERIFY/LIVE_CHECK_v160.md。

### v1.59 — 2026-12-05 17:43（`abf9ffb`）— 7 个文件

- /network/ 与 /zh/network/ 浏览器标签标题跟导航统一（用户确认）：英文“Network Status and My IP Lookup — Free Check”→“IP Lookup — Public IP, Attribution & WebRTC”（53 字），中文“网络状态自查 — 查我的 IP 与 WebRTC”→“IP 查询 — 公网 IP、归属与 WebRTC”（34 字，与旧标题同长）；seo.js 里 title 与 name 一并改，线上 <title>、og:title、twitter:title、结构化数据 WebApplication name 与面包屑第二项同步更新；两个静态壳文件按“与线上输出逐字一致”同步改好；中文首页正文一句“讲得明白的网络状态自查”→“讲得明白的 IP 查询”。
- 两页 sitemap lastmod 打到 2026-12-05（内容今天改了，之前还是 12-04）；sitemap 仍 248/248。
- Node 直测 16 项全过（其余 6 个动态页 title/name 未动、描述未动、死文件与线上输出逐字一致）；本地浏览器 3 页 × 2 视口 6 次全过；发版前检查 17 项全过；线上核查见 _VERIFY/LIVE_CHECK_v159.md。

### v1.58 — 2026-12-05 15:58（`8248e1f`）— 16 个文件

- 中文长文章 H3 全部做完：本批 9 篇共 49 个（ai-tools 6、free-photoshop 6、compress 5、developer-tools 5、generate 6、online-pdf 6、convert 6、health 6、dns 3）+ 财务篇 §四 3 个、文本篇 §三 2 个 + §五 1 个补齐；12 篇累计 73 个（v1.57 的 18 个 + 本批 55 个），去掉 H3 后与改前逐字节一致，正文一个字未动。
- 中英混排空格 9 处（首页 4、条款 4、网络页 1）：“与IP 查询”→“与 IP 查询”；中文首页模块卡片标题“网络状态”→“IP 查询”，与英文卡片“IP Lookup”对应。
- 本地浏览器 14 页 × 2 视口 28 次全过；发版前检查 17 项全过；线上核查见 _VERIFY/LIVE_CHECK_v158.md。

### v1.57 — 2026-12-05 15:18（`eada0a7`）— 18 个文件

- lastmod 收尾（F02 闭合）：正向 4 条打 2026-12-05（guides/finance、zh/guides/dns、zh/guides/finance、zh/guides/health）+ v1.56 内容页 2 条（zh/tools/category/finance、health），实际新打标 6 条（计划 33 条是按“全部未打”估的，21 个现值已是 12-05）；反向 4 条不用改回——v1.56 导航改名已顺带把那 4 个文件改成 12-05，改回反而造错；sitemap 仍 248/248，分布 38×12-04 + 210×12-05。
- 中文长文章 H3（前 3 篇）：best-free-background-removers、finance、text 各加 6 个，共 18 个；去掉 H3 后与改前逐字节一致，正文一个字未动。
- /network/ 分享图：2 张 1200×630（network-en 33,931 字节、network-zh 42,082 字节），经 seo.js 接线；/network/ip/ 两张沿用 v1.56 的。
- 导航全盘排查与修复（用户反馈：动态页导航仍显示“网络自查”、各页顶栏高矮字体不一）：根因是动态页导航由 Worker 代码 `src/index.js` 的 hubBar() 生成，v1.56 只改了静态文件；已改 hubBar 中英文标签为“IP 查询”/“IP Lookup”、og:site_name 同步；静态页 hub.css 顶栏样式与动态页 hub-unify.css 对齐（字体、行高、不换行、680px 紧凑断点），实测静态页顶栏由 60px 变为 57px，与动态页一致；修好 DNS 页顶栏多出的 9px（原站 `details{margin-bottom:9px}` 漏进语言下拉）与语言下拉在 DNS 页被加粗的问题；中文正文“网络自查”14 处改名“IP 查询”（首页、关于、条款、网络页），英文首页模块卡片改为“IP Lookup”，指南相关链接“Network Overview”改为“IP Lookup”。旧 ipck 壳文案（Dashboard / Network Info / Network Overview）仍在 i18n 包里，但对应组件已被全站隐藏，页面上不可见，改它们要重编包、零可见收益，本次不动。
- 本地浏览器 3 篇 H3 页 × 2 视口 6 次 + 导航 8 页 × 2 视口 16 次全过；发版前检查 17 项全过；线上核查见 _VERIFY/LIVE_CHECK_v157.md。

### v1.56 — 2026-12-05 14:06（`0b15d3f`）— 350 个文件

- 导航改名：中文导航“网络自查”→“IP 查询”（130 个文件）、英文导航“Network”→“IP Lookup”（129 个文件），只改锚点文字、不改链接与标题；另有 1 处中文相关链接锚点一并换了。
- F01：删 `assets/zhlab.mjs`（无引用却线上可访问，还暴露本机路径），`tools/check_release.py` 加 E1 卡点（assets/ 下禁入脚本文件则发版失败）；顺带修好该脚本已过期的 A1 检查（硬编码 HUB-V139 改为格式判定），发版前检查 17 项全过。
- F02：38 个英文工具页 lastmod 按 git 日期修正为 2026-12-05（sitemap 仍 248/248，分布 44×12-04 + 204×12-05）；其余 8 条留给 v1.57。
- F03：box-shadow、gpa 的 twitter:description 同步为新描述（160 / 154 字）；markdown-to-html 描述重写为 156 字、四处同步；全量扫 248 页三处描述 248/248 一致。
- F04：5 个指南页 slogan 式 og:title 同步为页面标题（用户已同意）。
- F05：7 个中文偏薄页补到 ≥800 字（answers 870、contact 844、disclaimer 854、sources 1047、terms 928、finance 分类 1020、health 分类 990）；顺带修好 finance 分类页一处既有矛盾（折扣对照表“未包含：叠加折扣”是错的，折扣工具本身支持两档叠加，改成“税费、运费”）。
- F06：10 个中文工具页统一名称（标题、H1、og:title、结构化数据 name 六处一致；markdown-to-html 取全称“Markdown 转 HTML”，标题后缀缩为“预览”以守住 ≤30 字标准）；56 个中文工具页全量核对 0 处不一致。
- F07：给 /network/ip/ 中英做 2 张分享图（1200×630，约 21.9KB），动态页 og:image 接线经 `src/seo.js` + `src/index.js` 的 `seoOverride()`，其余动态页仍用默认图；CSP 500 上限维持现状（KV 计数代价倒挂，不做）。
- F08：16 个 v124–v138 历史脚本 + 25 个 v124–v139 说明文件移入 `_archive/`（保留不删除）。
- 订正：v1.50 的 sitemap 实际改动是 38 条（26 新增 + 12 重打），不是之前记的 40 条；FIX_LOG_11 与本 README 的 v1.50 条目已更正。
- 未做：中文长文章 H3（12 篇超 1500 字，超上限，分批再做）；F02 剩余 8 条与本批 25 个内容页的 lastmod 留给 v1.57。
- 本地浏览器 259 页 × 2 视口 518 次加载 + 补测 10 次全过；线上核查见 _VERIFY/LIVE_CHECK_v156.md。

### v1.55 — 2026-12-05 13:33（`58d735f`）— 2 个文件

- 新增本 README：项目说明 + 全量更新日志，以后每次推送都往上加一条。
- 只改文档与版本号，不动线上页面。

### v1.54 — 2026-12-05 13:14（`01b022c`）— 3 个文件

- 必应验证归一：全库排查，仓库里没有任何旧站的必应验证文件（无 `BingSiteAuth.xml`、无第二串码）；唯一一串码 `922DCA6E…` 是必应账号级验证码，全账号通用。
- 真正的问题是这串码之前只在 `/network/` 等动态页上、首页没有，必应按 Meta 方式验首页会失败；已把同一串码加到中英文首页 head，全站只留这一个验证。
- 验证方式本身不影响必应收录与流量，只用于证明所有权。
- 线上核查：两首页 200 且含码，`/network/` 码仍在；sitemap 仍 248/248。

### v1.53 — 2026-12-05 12:06（`ee309eb`）— 21 个文件

- 全盘自查 P0 + P1 修复：GSC 验证文件 `google6474e28bb6098302.html` 线上 404 已修（在 `src/index.js` 的静态分支前直出，Node 直测 10/10；事后确认 GSC 是 DNS 验证，该 404 实际零影响，修复现为备用保障）。
- 16 页 `og:title` / `twitter:title` 同步为现标题；box-shadow、gpa 两页 `og:description` 同步（160 / 154 字）。
- 自查其余结果全过：sitemap 248/248、标题描述 H1 零缺失零重复、canonical 全自指、hreflang 124 对 124、结构化数据 453 块零解析失败、死链 0、404 带 noindex 头、211 条 301 完好。
- 遗留 P2 5 项未修：slogan 分享标题定性、20 个中文标题超 30 字、markdown 描述 167 字、5 个中文分类页内容偏薄、窄屏贷款表金额折行。
- 本地 18 页 × 2 视口 36 次加载全过；线上核查全部通过。

### v1.52 — 2026-12-05 11:39（`7a9d1d8`）— 3 个文件

- E03 收尾：最后 26 条 lastmod 打完（逐个核对 git 修改日全是 2026-12-05），sitemap 248/248 全齐（83×12-04 + 165×12-05），E03 闭环。
- E06：补 `_VERIFY/v146_验收报告.md`（11,776 字节，只存仓库不部署），E06 闭环。
- `BUILD_SHA` 滞后是生成时序所致、非 bug，构建期重生成方案不做。
- 线上核查全部通过。豆包第二轮 E01–E06 至此全部做完。

### v1.51 — 2026-12-05 11:30（`594af60`）— 2 个文件

- E03 第一批：仅改 sitemap，补 40 条 lastmod（25 条 2026-12-04、15 条 2026-12-05，各按文件 git 最后修改日核对），sitemap 带 lastmod 182→222；剩 26 条下批打。
- 线上核查全部通过。

### v1.50 — 2026-12-05 09:08（`ef75cd6`）— 124 个文件

- E01：10 张分类分享图（5 分类 × 中英，1200×630，18–29KB）；112 个工具页 `og:image` / `twitter:image` 换成分类图，`og:title` / `twitter:title` 同步新标题 118 处；还用 `/og.png` 的可索引页剩 22 个（14 法律 + 8 动态，符合修正后的 ≤22 验收）。
- lastmod 实际改动 38 条（26 新增 + 12 重打 2026-12-04→2026-12-05；sitemap lastmod 156→182）。
- 本地 112 页 × 2 视口 224 次加载全过；线上核查 51 项全过。

### v1.49 — 2026-12-05 08:34（`1a832a0`）— 9 个文件

- E02：7 个中文试点页补到 1157–1335 字（分步计算、对照表、边界说明；数字用 Decimal 独立重算全对；重复度最高 0.083；顺带修好 unit 页表格行标签英文残留）。
- lastmod 复打 7 页为 2026-12-05（总数不变 156 条）。
- 本地 128 项断言 + 7 页 × 2 视口全过；线上核查 46 项全过。

### v1.48 — 2026-12-05 03:49（`b657aa0`）— 71 个文件

- C06 跟进：`style-src` 加 `'unsafe-inline'`（BMI 页 CSP 上报 45 条/访问 → 3 条）；上报去重（按路径 + 指令 + 来源 + 行号，Node 30 项全过）。
- E04：55 个中文工具页标题全 ≤30 字、互不相同。
- E05：3 个英文标题去 "free online"、答案索引页标题去后缀、health 指南标题 66→55 字、box-shadow 描述 164→160、gpa 161→154、删 `exact6.mjs` / `peek_zh.mjs`、中文 contact / sources / terms 补到 681 / 722 / 753 字。
- lastmod 打 40 个（sitemap lastmod 138→156；26 个中文工具页下批再打）。
- 本地 66 页 × 2 视口全过；线上核查 43 项全过（中文贷款 10000 / 5.5% / 3 年双视口均出 ¥301.96）。

### v1.47 — 2026-12-05 01:58（`56428da`）— 3 个文件

- C06 CSP 试运行：`POST /api/csp-report` 收报告进 KV（30 天过期、每日软上限 500 次），3 个试点页（首页、BMI、背景移除指南）加 Report-Only 头。
- KV 命名空间 `doviren-csp-reports`（`bbc4f14a39704aaebf2ebd76366aaa2b`），免费版全账号共用 1,000 次写入/天，超了只写失败、网站不受影响。
- Node 测试 15/15；线上核查 25 项全过。试运行观察 2–4 周再定收紧策略；报告在 Cloudflare 后台 KV 里看。

### v1.46 — 2026-12-05 01:07（`7752e8d`）— 121 个文件

- 第 4 批：FAQPage 样本 3 页、中文文章 Article + BreadcrumbList、dns 分类页 Article、Lab 主页 Dataset、中文导航 20 页 BreadcrumbList；顺带修好 8 个 Dataset 坏链接。
- 47 页中文描述补到 70–120 字 + 8 处英文描述截断；悬空句 9 处；convert / finance 数字改 eleven、标题加关键词；PicCalc 文章 24→26 个工具（56 是本站的工具数，不是根域名图片站的）。
- Terms / Disclaimer 扩写加生效日期、广告表述改回事实（本站目前无广告）；首页页脚加 Disclaimer 链接；5 处“站内推荐”重写；Lab 加 JSON 链接；删 `flags.js`（1.68MB）；通用 host 301；兜底 404 加 noindex；删 6 个死 CSS。
- C03 再打 40 个 lastmod（sitemap lastmod 66→138）。
- 本地 109 页 × 2 视口 218 次加载全过；线上核查 38 项全过。

### v1.45 — 2026-12-05 00:07（`77ad818`）— 118 个文件

- 第 3 批：C03 前 40 个 lastmod 打完（sitemap lastmod 26→66）；C02 删 113 张未引用截图（9.26MB）；C04 删 `ipck-handler` 死代码、`buildId` 改为从 git 派生；C05 补 `_VERIFY/v144_验收报告.md`（只存仓库）。
- C01 HSTS（用户在 Cloudflare 后台开的）：开、有效期 1 个月、不含子域、预加载关；线上已验证带该头、http→https 301 正常。稳定后可调到 6 个月。

### v1.44 — 2026-12-04 23:32（`18cfe98`）— 130 个文件

- 第 2 批：50 个英文工具页标题逐页核对功能后重写；16 个答案页换新分享图；sitemap 246→248（`/answers/` 两索引页入内）；112 页相关链接按 5 分类重配。
- 版本号改为 `HUB-V144-20261204`；以后每次推送都改版本号（源码 `buildId` + 线上 `/version.txt` + 提交信息）。

### v1.43 — 2026-12-04 22:02（`24b733e`）+ 空提交重触发（`9291173`）— 31 个文件

- 第 1 批：14 个试点页逐页手写重写（标题给结果且 ≤60 字符，范围句按表实测最小–最大）；删 3 个矩阵生成器脚本；6 个英文工具页示例表去中文；8 个分类页图注改对；补 3 个中文分类页偏短描述。
- 部署事故：`24b733e` 首次 Cloudflare 构建失败（无错误文本，判为偶发），空提交重触发后成功；以后推完要等构建成功再验线上。
- 关键数字独立复核：贷款总还款 10,870.52（精确值 10,870.5246），豆包写的 10,870.50 差 0.02。

### v1.42 — 2026-12-04 20:54（`54bd09a`）

- 删除 286 个非试点矩阵页文件（`git rm` 143 英文 + 143 中文），保留 14 试点 + 2 索引页；残留死链 0；本地 16 保留页全部 200、抽查已删页本地 404；线上已验证已删页 404、试点页仍 200、sitemap 仍 246。文件可从 git 历史找回（`git revert 54bd09a`）。

### v1.41 — 2026-12-04 20:15（`8b4c47c`）— 60 个文件

- 英文指南 18 处互链修复；24 个 `/lab/slices/` 页改 noindex 并移出 sitemap（270→246）；7 个中文试点页修复；10 条截断描述重写；22 个指南页加可见日期。

### v1.40 — 2026-12-04 15:38（`51952ec`）— 326 个文件

- 286 个非试点答案页改 noindex 并移出 sitemap（556→270）；14 个试点页死链修复；新建 `/answers/` + `/zh/answers/` 索引页；12 个工具页加试点页入链；Top 10 工具标题与描述重写；3 个样本页加 FAQPage；首页 H1 改写。

### v1.39 及之前 — 2026-12-04 13:46（`bdb8c48`）

- 四站合并上线：IP 检测、DNS 检测、导航站、在线工具站合并为 hub.piccalc.com；旧站 211 条 URL 一对一 301 到新站。
- 一天加了 300 个矩阵页（英文 150 + 中文 150，30 工具 × 5 类型 × 2 语言）；审计发现 600 条死链、孤岛页、模板占比约 70–75%，决定只留 14 页试点、其余先 noindex 再删除（见 v1.40–v1.42）。

## 目录结构

- `assets/` — 线上静态文件（页面、图片、sitemap、robots.txt）。只有这里的文件会被公开访问。
- `src/` — Worker 代码（路由、301、404、CSP 上报、验证文件直出）。
- `tools/` — 生成脚本（站点地图、版本号等），不上线。
- `_DEPLOY/` — 301 映射与部署说明，不上线。
- `_VERIFY/` — 验收报告，只存仓库不部署。
- `wrangler.toml` — Cloudflare Workers 配置。
