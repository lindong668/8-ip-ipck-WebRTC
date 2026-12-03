本目录在交付 zip 里只放这个说明文件，不放库。

IP 归属查询读的是同一个 Workers 项目绑定的静态资源 /geo/meta.json、
/geo/dict.json 与 /geo/idx/、/geo/idx6/ 下的分片（8 号原仓库实测 292 个
文件、解压约 435 MB，rowCount 6,323,334，version 2026-11；meta.json 记 290 个逻辑分片（idx/ 221 + idx6/ 子片））。

部署目标就是 8 号 IP 站那个 GitHub 仓库，仓库里本来就有完整的 assets/geo/。
因此 zip 刻意不重复打包 435 MB：推送时按「增量覆盖」把本包文件并进仓库，
**绝对不要先清空仓库、也不要删 assets/geo/**，否则 /api/lookup 会读不到库。

月度更新 .github/workflows/dbip-monthly.yml 原样保留、一行不改：
每月 1 号 UTC 06:07 由 GitHub Actions 重建 assets/geo → 端到端校验 →
commit/push → Workers Builds 纯上传；失败自动还原上一版库，不阻断站点。

推送前请跑 _DEPLOY/部署前自检.py，逐项确认 geo / src/core/geodb.js /
tools/build-lib.mjs / workflow 都在。