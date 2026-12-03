# -*- coding: utf-8 -*-
"""v1.36b 中文工具页加厚 · 可复跑断言（给豆包/TRAE 核）"""
from pathlib import Path
import re,statistics,collections,sys
A=Path(__file__).resolve().parents[1]/'assets'
zh=[p for p in (A/'zh/tools').rglob('index.html') if p.parent.name!='tools' and 'category' not in str(p)]
en=[p for p in (A/'tools').rglob('index.html') if p.parent.name!='tools' and 'category' not in str(p)]
def mainlen(p):
    s=p.read_text(encoding='utf-8');m=re.search(r'<main[^>]*>(.*?)</main>',s,re.S)
    return len(re.sub(r'<[^>]+>','',m.group(1)).strip())
def grams(t,n=10):
    t=re.sub(r'[^一-鿿A-Za-z0-9]','',t)
    return {t[i:i+n] for i in range(max(0,len(t)-n+1))}
fails=[];blocks=[]
for p in zh:
    s=p.read_text(encoding='utf-8')
    m=re.search(r'<!-- ZH_DEPTH_BEGIN -->([\s\S]*?)<!-- ZH_DEPTH_END -->',s)
    if not m: fails.append('缺 ZH_DEPTH 块: '+str(p));continue
    b=m.group(1);blocks.append((p,b))
    if b.count('<h3')!=5 or b.count('<p ')!=6 or b.count('<tr>')!=4: fails.append('段落/表格数异常: '+str(p))
    if '<a ' in b or 'href="/' in b: fails.append('新块引入了链接: '+str(p))
    if 'v131-netlink' in s or '。,' in s or '。，' in s: fails.append('病句残留: '+str(p))
    if s.count('<!-- ZH_DEPTH_BEGIN -->')!=1: fails.append('重复插入: '+str(p))
per=collections.defaultdict(set)
for p,b in blocks:
    for t in re.findall(r'<p style="margin:0 0 10px">(.*?)</p>',b,re.S): per[p.parent.name]|=grams(t)
c=collections.Counter(g for gs in per.values() for g in gs)
shared={g for g,n in c.items() if n>1}
rate=len(shared)/max(1,sum(len(x) for x in per.values()))
z=statistics.median([mainlen(p) for p in zh]);e=statistics.median([mainlen(p) for p in en])
print('中文工具页',len(zh),'| 英文',len(en))
print('中文 main 中位',int(z),'英文',int(e),'比例',round(z/e,3),'(v1.36 为 959 / 2588 = 0.371)')
print('新增段落',sum(b.count('<p ') for _,b in blocks),'| 每页 5 个 h3 + 6 段 + 1 张 3 行表')
print('跨页 10-gram 共享',len(shared),'占比',round(rate*100,3),'%')
if rate>=0.01: fails.append('跨页重复 >=1%')
if z/e<0.6: fails.append('中文厚度不足 0.6')
print('\nRESULT:', 'FAIL '+str(len(fails)) if fails else 'PASS')
for f in fails[:10]:print(' -',f)
sys.exit(1 if fails else 0)
