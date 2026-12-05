# v1.60 线上核查（2026-12-05 18:0x CST）

- 提交：`e5b88b728936a97fb5e1f591362cce54cfdb6810`（v1.60，修复 120 面破损国旗 SVG），122 个文件
- 线上版本：`BUILD_ID=HUB-V160-20261205`（version.txt 实抓）
- 结果：**核查项全部通过**

## 通过项

| 检查 | 结果 |
|---|---|
| version.txt | HUB-V160-20261205 |
| 线上 /flags/cn.svg | 含 `id="cn-a"`，五角星定义恢复 |
| 线上 /flags/us.svg | 含 `id="us-a"` |
| 线上 /flags/kr.svg | 含 `id="kr-a"` |
| 线上实测 /network/ip/ 查 114.114.114.114 | 显示 /flags/cn.svg（200×150），截图：红底五颗黄星 |
| 线上实测 /network/ip/ 查 8.8.8.8 | 显示 /flags/us.svg（200×150），截图：蓝底 50 星 + 红白条纹 |

截图：`live_flag_cn.png`、`live_flag_us.png`（线上实测截图）。
本地修前修后对比图：`flagcheck_before_after.png`（13 面抽样）。
