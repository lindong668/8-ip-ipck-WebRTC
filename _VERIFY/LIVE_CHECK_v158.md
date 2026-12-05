# v1.58 线上核查（2026-12-05 16:0x CST）

- 提交：`8248e1f0de69d90ccac911dc72ac5f64b50a88fd`（v1.58，中文长文章 H3 收尾 + 中英混排空格），16 个文件
- 线上版本：`BUILD_ID=HUB-V158-20261205`（version.txt 实抓）
- 结果：**核查项全部通过**（附 2 项遗留说明，见下）

## 通过项

| 检查 | 结果 |
|---|---|
| version.txt | HUB-V158-20261205 |
| /zh/guides/finance/ H3 | 9 个 |
| /zh/guides/text/ H3 | 9 个 |
| /zh/guides/ai-tools-for-content-creators/ H3 | 6 个 |
| /zh/guides/dns/ H3 | 3 个 |
| /zh/guides/health/ H3 | 6 个 |
| /zh/guides/convert/ H3 | 6 个 |
| 中文首页“DNS 与 IP 查询” | 有 |
| 中文首页卡片 `<h2>IP 查询</h2>` | 有 |
| /zh/terms/“与 IP 查询的条款” | 有 |
| 14 个改动页 sitemap lastmod | 13 个为 2026-12-05（见说明） |
| sitemap 总数 | 248 |

## 说明（不影响本次上线）

1. **/zh/network/ 的空格改动线上不可见，是正常的**：线上那句“这一页是 IP 查询总览”只存在于 `assets/zh/network/index.html` 这个死静态文件里，线上 /zh/network/ 是 Worker 动态渲染的，根本没有这句话；改死文件只是为了仓库一致性。动态页本身无此句，无需再改。
2. **/zh/network/ 的 sitemap lastmod 仍是 2026-12-04**：同上原因——该 URL 的线上内容是动态的，本次没变；死文件改了不影响线上内容，lastmod 12-04 对线上 URL 仍准确。这是自 v1.57 起就有的口径问题（死文件 git 日期 12-05），不是 v1.58 新造的。
3. **动态页标题仍用旧名（下批问用户）**：线上 /zh/network/ 的 `<title>` 仍是“网络状态自查 — 查我的 IP 与 WebRTC | Doviren”，/network/ 仍是“Network Status and My IP Lookup — …”，源头在 `src/seo.js` 的 DYNAMIC_SEO（title 与 name 两处）。导航、卡片、og:site_name 都已改成 IP 查询/IP Lookup，只有浏览器标签与搜索结果标题还是旧名。改标题会影响搜索结果显示，措辞需用户定，留给 v1.59。
