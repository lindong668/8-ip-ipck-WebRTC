# v1.56 线上核查（2026-12-05 14:1x CST）

- 提交：`0b15d3f7aaa21516e6cdd191f688e762cbf20158`（v1.56，导航改名 IP 查询 + 豆包第 3 轮清单），350 个文件
- 线上版本：`BUILD_ID=HUB-V156-20261205`（version.txt 实抓）
- 结果：**核查项全部通过**

## 通过项

| 检查 | 结果 |
|---|---|
| version.txt | HUB-V156-20261205 |
| 英文首页导航 | `IP Lookup` |
| 中文首页导航 | `IP 查询` |
| /zhlab.mjs | 404（已删） |
| /shots/og/network-ip-en.png | 200 image/png |
| /shots/og/network-ip-zh.png | 200 image/png |
| /network/ip/ og:image + twitter:image | 新图 network-ip-en.png |
| /zh/network/ip/ og:image | 新图 network-ip-zh.png |
| /network/ og:image | 仍默认 /og.png（无回归） |
| sitemap | 248 条，44×2026-12-04 + 204×2026-12-05 |
| GSC 验证文件 | 仍 200 |
| box-shadow twitter:description | 160 字，与 meta 描述一致 |
| gpa twitter:description | 154 字 |
| markdown 描述 | 新 156 字文案已上线 |
| /zh/answers/ 正文 | 870 字（≥800） |
| 中文 BMI H1 | `BMI 计算器` |
| /zh/guides/health/ og:title | 与标题一致 |

## 说明

- 本地浏览器 259 页 × 2 视口 518 次加载 + 补测 10 次全过；发版前检查 17 项全过。
- 小插曲：第一次 live 抽查 box-shadow twitter 描述量出 162 字，是测量脚本把行尾引号与换行也算进去了；用解析器重测为 160 字，与 meta 描述一致。
- 转发器改用 PID 停用（`kill $(cat pid)`），不再触发 pkill 误杀会话。
- 下一批 v1.57 待办：F02 剩余 8 条 lastmod（其中 4 条往回调，工具拒绝，需手工改）+ 本批 25 个内容页的 lastmod（33 条同日，在 ≤40 限额内）；中文长文章 H3 分批（12 篇超 1500 字）。
