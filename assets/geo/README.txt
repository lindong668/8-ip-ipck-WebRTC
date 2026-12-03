本目录在精简交付 zip 里只放这个说明文件，不放库。
IP 归属查询读的是同一个 Workers 项目绑定的静态资源 /geo/meta.json、
/geo/dict.json 与 /geo/idx/、/geo/idx6/ 下的分片。

【重要 · 口径】
桌面仓库里实际存在的库，才是线上正在用的那份；这份精简包不覆盖 geo 目录，
所以增量覆盖部署不会换库。要换库请用「真正全量源码包」整包覆盖，
或直接更新仓库里的 assets/geo/ 后提交。

全量 zip 内含一份 DB-IP Lite 快照（版本、行数、分片数见包内
assets/geo/meta.json 与 _DEPLOY/ 里的全量包说明），仅在整包覆盖时生效。
验收报告只写「仓库实物 + 线上 /version.txt 返回值」，不把 zip 内含库
写成「线上已换库」。
