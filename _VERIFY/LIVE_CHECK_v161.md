# LIVE_CHECK_v161 — v1.61 线上核查（2026-12-05 20:3x–20:4x）

- 提交：`10d1bbe`；线上 version.txt：`BUILD_ID=HUB-V161-20261205`，`BUILD_DATE=2026-12-05T20:31:07+08:00`。
- 核查方式：curl（UA Mozilla/5.0）+ Playwright（沙箱 Chrome 经 liveproxy 127.0.0.1:18080 转发，核查完已停掉转发器）。

## 结果：全部通过（13 项浏览器 + 8 项 curl）

| # | 检查 | 结果 |
|---|---|---|
| 1 | version.txt | HUB-V161-20261205 |
| 2 | sitemap | 248 条，32×12-04 + 216×12-05 |
| 3 | 首页 og:image:height / alt | 675 / 首页标题（磁盘图 1200×675，正确） |
| 4 | ai-tools 页 og:image:height / alt | 675 / 页面标题（磁盘图 1200×675，正确） |
| 5 | BMI 页 og:image:height / alt | 630 / 页面标题（磁盘图 1200×630，正确） |
| 6 | RO 头：6 个工具页（BMI、base64、图片压缩 × 中英） | 全部带 Content-Security-Policy-Report-Only |
| 7 | RO 头：非试点页 /tools/loan-calculator/ | 无 RO 头（0） |
| 8 | BMI 线上 200，72kg/175cm 算出 23.5 | 通过，0 pageerror |
| 9 | 贷款线上 200，10000/5.5%/3y 算出 301.96 | 通过，0 pageerror |
| 10 | 贷款表 390×844：120 个单元格 | 0 折行，无横向溢出 |
| 11 | /nav/ 标题顺序 | H1 → H2:Our Own Tools → H3:PicCalc → H3:LendMath → H2:Image & Media Tools |
| 12 | ai-tools 线上 H3 数 | 6 |
| 13 | /zh/dns/ 线上标题 | DNS 记录查询 — A、AAAA、MX、TXT、CNAME \| Doviren |

## 备注

- 首次 curl 抽查 ai-tools 与 BMI 的 og height 没抓到，是 grep 写了 property-first 顺序、这两页是 content-first 顺序；改用顺序无关的匹配后两页都有，数值与磁盘一致（不是页面问题）。
- 贷款页手机测试：桌面与手机均为真实填写表单后点计算按钮（工具不自动计算），不是只看加载。
- RO 试点页的 CSP 上报需观察一周（KV 里 csp: 开头的 key），本次只核查了响应头已加上。
