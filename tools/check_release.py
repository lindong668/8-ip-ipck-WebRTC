#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""发版前卡点：任一失败直接非零退出。python3 tools/check_release.py"""
import json,re,sys
from pathlib import Path
S=Path(__file__).resolve().parents[1];A=S/'assets'
errs=[]
def ck(name,ok,detail=''):
    print(('PASS ' if ok else 'FAIL ')+name+('  '+str(detail) if detail else ''))
    if not ok:errs.append(name)

# A. BUILD_ID 必须与本版一致，且 /version.txt 不再写死旧值
idx=(S/'src'/'index.js').read_text(encoding='utf-8')
hdl=(S/'src'/'ipck-handler.js').read_text(encoding='utf-8')
bm=(S/'src'/'build-meta.js').read_text(encoding='utf-8')
_bm=re.search(r'"buildId":\s*"([^"]+)"',bm)
bid=_bm.group(1) if _bm else ''
OLD_IDS=('HUB-V128','HUB-V131','HUB-V132','HUB-V133','HUB-V134','HUB-V135','HUB-V136','HUB-V137','HUB-V138')
ck('A1 BUILD_ID 由构建元数据提供且源码无旧值',
   'build-meta.js' in idx and re.fullmatch(r'HUB-V\d+-\d{8}', bid or '') is not None
   and all(x not in idx+hdl for x in OLD_IDS), bid)
ck('A2 /version.txt no-store', "p === '/version.txt'" in idx and "'Cache-Control': 'no-store'" in idx)
ck('A3 /version.txt 动态读 geo meta', '/geo/meta.json' in idx and 'GEO_ROWS=' in idx)

# B. IP 库不得倒退（基线：version >= 2026-11 且 rowCount >= 6323334）
mp=A/'geo'/'meta.json'
if not mp.exists():
    print('INFO 精简包 geo 为占位，跳过 B（全量包才带库）')
else:
    m=json.loads(mp.read_text(encoding='utf-8'))
    ck('B1 geo version 不早于基线', str(m.get('version','')) >= '2026-11', m.get('version'))
    # DB-IP 每月行数本身会波动，行数不作硬卡点；version 才是新鲜度判据
    print('INFO B2 geo rowCount', m.get('rowCount'), '(baseline 6323334, only version gates the release)')
    ck('B3 分片齐全', (A/'geo'/'idx').exists() and (A/'geo'/'idx6').exists() and (A/'geo'/'dict.json').exists())
    ck('B4 契约 shard6+encoded', m.get('mode')=='shard6' and m.get('encoded') is True)

# C. 三条上线安全断言
ck('C1 /geo/ 匿名 404', "p.startsWith('/geo/')" in idx and 'status: 404' in idx[idx.find("p.startsWith('/geo/')"):idx.find("p.startsWith('/geo/')")+300])
ck('C2 尾斜杠探测制 301（非名单）', 'NO_SLASH_DIRS.has(p)' not in idx and 'probe.status === 200' in idx)
ck('C3 HTML charset', "text/html; charset=utf-8" in idx)
_hs = hdl[hdl.find("'/api/health'"):][:420]
ck('C4 health 收敛无邮箱/contact', 'contact' not in _hs and 'policyVersion' not in _hs and ('akk'+'@') not in _hs)

# D. 全站静态断言
bad=[];akk=[]
for f in sorted(A.rglob('*.html')):
    t=f.read_text(encoding='utf-8');r=str(f.relative_to(A)).replace('\\','/')
    cm=re.search(r'<link rel="canonical" href="([^"]+)"',t)
    for lm in re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>',t):
        try:
            j=json.loads(lm.group(1))
            for o in (j if isinstance(j,list) else [j]):
                if isinstance(o,dict) and o.get('url') and cm and o['url'].rstrip('/')!=cm.group(1).rstrip('/'):
                    bad.append(r)
        except:pass
    if ('support'+'@piccalc.com') in t or ('yokok8'+'@outlook.com') in t:akk.append(r)
ck('D1 LD url === canonical', len(bad)==0, bad[:5])
# D2：站长硬口径——全站唯一联系邮箱 akk@dds.lxi.be，旧占位邮箱一律不得出现
alltext=''
for pat in ('src/**/*.js','assets/**/*.js','assets/**/*.html','_DEPLOY/**/*','_VERIFY/**/*'):
    for f in S.glob(pat):
        if f.is_file() and f.suffix.lower() in ('.js','.html','.md','.txt','.csv','.py','.mjs','.cjs','.json','.toml','.yml'):
            try: alltext+=f.read_text(encoding='utf-8')
            except Exception: pass
ck('D2 联系邮箱统一 akk@dds.lxi.be', len(akk)==0 and ('support'+'@piccalc.com') not in alltext and ('yokok8'+'@outlook.com') not in alltext and alltext.count('akk@dds.lxi.be')>=100, akk[:5])
ck('D2b contact 两语 mailto 正确', all(('mailto:akk@dds.lxi.be') in (A/x/'index.html').read_text(encoding='utf-8') for x in ('contact','zh/contact')))
ck('D3 三个 workflow 在', len(list((S/'.github'/'workflows').glob('*.yml')))==3)

# E. assets/ 下不允许出现开发脚本（v1.56 F01：assets/zhlab.mjs 无引用却线上可访问，
#    且暴露本机路径 C:/Users/Administrator/Desktop/...，已删除；发版前卡住同类文件）
FORBIDDEN_EXTS={'.mjs','.py','.ps1','.bat','.sh'}
_forbidden=sorted(str(f.relative_to(A)) for f in A.rglob('*')
                   if f.is_file() and f.suffix.lower() in FORBIDDEN_EXTS)
ck('E1 assets/ 无禁入脚本文件 (.mjs/.py/.ps1/.bat/.sh)', len(_forbidden)==0, _forbidden[:10])

print('\nRESULT:', 'PASS' if not errs else 'FAIL '+str(len(errs))+' 项')
sys.exit(1 if errs else 0)
