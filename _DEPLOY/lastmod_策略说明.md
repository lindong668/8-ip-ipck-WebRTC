# lastmod 策略说明（v1.26 修订）

## 结论

本版 `assets/sitemap.xml` 是 **232 条 `<loc>`、0 条 `<lastmod>`**。

`<lastmod>` 在 sitemap 协议里是**可选**字段。站点首次上线、或像这次 220 页一次性整改时，
给所有页面写同一个日期对爬虫没有信息量，人看着也像批量生成的 feed；把日期摊到过去几天
更糟——那天文件根本没改，会与 Git 提交时间、文件系统时间、Google 首次抓取时间三处打架。
按规范省略这一列最干净：Google 按自己实际抓取到的时间判断新鲜度，不靠我们自报。

## 以后怎么变成「一天几条」

`tools/gen_sitemap.py` 已重写：

```
python3 tools/gen_sitemap.py                      # 只刷新 URL 集合，绝不新增/批量刷 lastmod
python3 tools/gen_sitemap.py --stamp <文件...>     # 只给这些真实改动页写当天（北京 UTC+8）
python3 tools/gen_sitemap.py --stamp-from-git     # 从 git diff 取改动文件
```

两个采集 workflow（周更 / 手动）都在重建 lab 页后执行：

```
changed=$(git diff --name-only -- 'assets/**/*.html' 'assets/*.html')
python3 tools/gen_sitemap.py --stamp $changed
```

所以每次只重发少数页面，sitemap 里就只多出那几条的当天日期，**日期 = 真实文件改动 = git 提交时间**，
逐条经得起查。实测传 3 个文件只产生 3 条 lastmod，再跑一次无参数不会新增、不会把其余 229 页刷成同日。

规则细节：

- 已存在的 lastmod 一律保留，且**绝不倒退**（文件被旧副本覆盖时不会被改回旧日期）
- 新增 URL 首次进 sitemap 不带 lastmod
- 一次采集会重发 16 个 lab 报告页，所以那一批会是十几条同日——这是真实的一个数据批次，不是刷日期

## 明确不做的事

- 不把本次 220 页改动分摊到 11-28 / 11-29 / 11-30 之类过去日期
- 不为了「看起来自然」编造任何日期
- 不整站批量刷新 lastmod 来催抓取（Google 对不可靠的 lastmod 会直接忽略，反复刷还可能被当垃圾信号）

## 对收录的影响

无。sitemap 不带 lastmod 完全合法，GSC 提交后状态应为「成功」；
Googlebot 仍会按 sitemap 抓这 232 条 URL，并按自己抓到的时间评估新鲜度。
本版没动任何 URL，已生效的 301 映射目标全部仍有效。
