# v1.57 线上核查（2026-12-05 15:2x–15:30 CST）

- 提交：`eada0a784f0e43b277d96b67d7099c93e2df11c0`（v1.57，lastmod 收尾 + H3 前 3 篇 + /network/ 分享图 + 导航全盘修复），18 个文件
- 线上版本：`BUILD_ID=HUB-V157-20261205`（version.txt 实抓）
- 结果：**核查项全部通过**

## 通过项

| 检查 | 结果 |
|---|---|
| version.txt | HUB-V157-20261205 |
| 动态页导航 /network/、/dns/ | `IP Lookup` |
| 动态页导航 /zh/network/、/zh/dns/ | `IP 查询` |
| og:site_name /network/、/zh/network/ | `IP Lookup` / `IP 查询` |
| 顶栏高度（8 页实测，桌面 1280px） | 全部 57px（修前：静态 60、network 57、DNS 66） |
| 顶栏字体 / 行高（8 页） | 全部 system-ui / 21px |
| DNS 语言下拉 margin-bottom | 0px（修前 9px） |
| DNS 语言下拉 font-weight | 400（修前 600 加粗） |
| /network/ og:image | 新图 network-en.png |
| /zh/network/ og:image | 新图 network-zh.png |
| sitemap | 248 条，38×2026-12-04 + 210×2026-12-05 |
| 中文首页卡片 | `进入IP 查询 →` |
| 英文首页卡片 | `<h2>IP Lookup</h2>` |
| /zh/guides/finance/ H3 | 6 个 |
| GSC 验证文件 | 仍 200 |

## 说明

- 中文首页“进入IP 查询”中间没空格是原文如此（“进入网络自查”本来也没空格），替换后中英混排略紧；下批顺手把“与IP 查询”这类改成“与 IP 查询”。
- 转发器改用 PID 停用，正常。
- 下一批 v1.58 待办：H3 补齐（财务篇 §四 3 个、文本篇 §三 2 个 + §五 1 个）；中英混排空格；其余 9 篇中文长文章 H3 分批。
