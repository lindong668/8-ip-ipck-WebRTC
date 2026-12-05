# v1.59 线上核查（2026-12-05 17:4x CST）

- 提交：`abf9ffb03276ded05d7368205afddff87ac8b634`（v1.59，network 两页标题跟导航统一 + lastmod 补打），7 个文件
- 线上版本：`BUILD_ID=HUB-V159-20261205`（version.txt 实抓）
- 结果：**核查项全部通过**

## 通过项

| 检查 | 结果 |
|---|---|
| version.txt | HUB-V159-20261205 |
| /network/ `<title>` | IP Lookup — Public IP, Attribution & WebRTC \| Doviren（源码里是 &amp;，显示为 &） |
| /zh/network/ `<title>` | IP 查询 — 公网 IP、归属与 WebRTC \| Doviren |
| og:title（两页） | 与 `<title>` 一致 |
| ld+json name（两页） | “IP Lookup”×2、“IP 查询”×2（WebApplication + 面包屑） |
| 导航 | 仍为 IP Lookup |
| 中文首页正文 | “讲得明白的 IP 查询” |
| sitemap | 248 条，36×2026-12-04 + 212×2026-12-05；/network/ 与 /zh/network/ 均为 12-05 |

## 残留说明（均属描述性文字，非模块名，本次不动）

- /network/ 仍有 1 处 “Network Status”：可见模块副标题 `IP Lookup · Network Status & Security Check`（src/index.js hubMod），已以 IP Lookup 开头，副标题是功能描述。
- /zh/network/ 仍有 1 处“网络状态自查”：工具内授权文案“……用于本机网络状态自查”，描述性用法，非标题/导航/模块名。
