# -*- coding: utf-8 -*-
"""v1.37 发版闸门 · M16 五条断言 + 本轮新增硬闸门。
运行：python3 tools/verify_v137.py
退出码 0 = 全绿；非 0 = 有 FAIL（打印明细，不写 PASS 两字）。
"""
import re, glob, json, sys, os
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
HOST = 'https://hub.piccalc.com'
WEAK = ('与', '和', '或', '为', '以', '对', '并', '的', '是', '配', '附', '把', '将', '从', '到', '在', '用', '按', '给')
EN_WEAK = ('with', 'and', 'or', 'for', 'of', 'to', 'a', 'an', 'the', 'by', 'from', 'plus')

files = sorted(A.glob('**/index.html'))
issues = []


def add(code, rel, detail):
    issues.append((code, rel, detail))


def meta(t, name):
    m = re.search(r'<meta[^>]*?(?:name|property)="' + re.escape(name) + r'"[^>]*?content="([^"]*)"', t)
    if m: return m.group(1)
    m = re.search(r'<meta[^>]*?content="([^"]*)"[^>]*?(?:name|property)="' + re.escape(name) + r'"', t)
    return m.group(1) if m else None


for f in files:
    rel = f.relative_to(A).as_posix()
    raw = f.read_bytes()
    if len(raw) < 400:
        add('EMPTY', rel, 'file < 400 bytes')
        continue
    t = raw.decode('utf-8', 'replace')

    # 闸门 0：生成器产物残留
    if re.search(r'For the [a-z0-9-]+ batch', t):
        add('G1-SLUG', rel, 'truncated batch sentence')
    if re.search(r'\.(with|and|or|for|of|to|a|an|the|by|from|plus)\.', t, re.I):
        add('G1-TRUNC', rel, 'period after weak word')
    if '、<a' in t and rel.startswith('lab/'):
        add('G5', rel, 'EN page has Chinese enumeration comma')
    for kw in ('Drawn from the ', 'Reproduced from the ', 'Click to enlarge in place',
               'measurements published on this page', 'comparison table on this page'):
        if kw in t:
            add('G1-CAP', rel, 'template figcaption: ' + kw)
    if t.count('class="zh-depth"') > 1:
        add('G4', rel, 'zh-depth duplicated')
    if '&lt;code&gt;' in t and rel != 'zh/tools/html-entity/index.html':
        add('G7', rel, 'double-escaped <code>')

    # M16-1 截断句：只抓「虚词. + 硬接下一句」的拼接机形态。
    # 合法的英语句末介词（add up to. / connects to. / asked for.）不算问题。
    for m in re.finditer(r'([A-Za-z]+)\.\s+(For the [a-z0-9-]+ batch|Before applying these findings)', t):
        if m.group(1).lower() in EN_WEAK:
            add('M16-1', rel, 'truncated splice: ' + m.group(0)[:60])
            break

    # M16-2 同页 <p> / <h3> 文本完全重复
    ps = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<p[^>]*>([\s\S]*?)</p>', t)]
    ps = [x for x in ps if len(x) > 20]
    h3s = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<h3[^>]*>([\s\S]*?)</h3>', t)]
    h3s = [x for x in h3s if x]
    for txt, n in Counter(ps).items():
        if n > 1: add('M16-2', rel, 'duplicate <p> x%d: %s' % (n, txt[:40]))
    for txt, n in Counter(h3s).items():
        if n > 1: add('M16-2', rel, 'duplicate <h3> x%d: %s' % (n, txt[:40]))

    # M16-3 图注含标题 ≥8 字前缀
    title = (re.search(r'<title>([\s\S]*?)</title>', t) or [None, ''])[1]
    for cap in re.findall(r'<figcaption[^>]*>([\s\S]*?)</figcaption>', t):
        c = re.sub(r'<[^>]+>', '', cap)
        if len(title) >= 8 and title[:8] in c:
            add('M16-3', rel, 'figcaption contains title prefix')

    # M16-4 desc 虚词断尾 / 恰好阈值且非句末
    d = meta(t, 'description') or ''
    if d:
        tail = d.rstrip()
        if len(tail) in (80, 160):
            if tail[-1] in '。！？.!?' and len(tail) >= 2 and tail[-2] in WEAK:
                add('M16-4', rel, 'desc truncated on weak word: ' + tail[-18:])
            elif tail[-1] not in '。！？.!?；;':
                add('M16-4', rel, 'desc exactly at threshold without terminal punctuation')

    # M16-5 / M09 社交图一致
    og, tw = meta(t, 'og:image'), meta(t, 'twitter:image')
    if og is None or tw is None or og != tw:
        add('M16-5', rel, 'og/twitter image mismatch: %s | %s' % (og, tw))

    # M20 canonical 主机名
    c = (re.search(r'<link rel="canonical" href="([^"]+)"', t) or [None, ''])[1]
    if c and not c.startswith(HOST + '/'):
        add('M20', rel, 'canonical host: ' + c)

    # 幂等标记唯一
    for mark in ('ZHEXTRA_BEGIN', 'RESDEMO_BEGIN', 'ZH_DEPTH_BEGIN'):
        if t.count(mark) > 1:
            add('G4', rel, 'non-idempotent marker ' + mark)

# 死图
allimg = set()
for f in files:
    t = f.read_text(encoding='utf-8', errors='replace')
    allimg |= set(re.findall(r'(?:src|content)="(?:https://hub\.piccalc\.com)?(/shots/[^"\s]+)"', t))
shots = {('/' + p.relative_to(A).as_posix()) for p in A.glob('shots/**/*') if p.is_file()}
unused = shots - allimg
if unused:
    add('M13', '-', 'unreferenced shots: %d %s' % (len(unused), sorted(unused)[:3]))

# sitemap / 版本
sm = (A / 'sitemap.xml').read_text(encoding='utf-8')
locs = re.findall(r'<loc>\s*([^<]+?)\s*</loc>', sm)
if len(locs) < 232: add('SITEMAP', '-', 'loc count %d' % len(locs))
if re.search(r'<lastmod>', sm): add('LASTMOD', '-', 'lastmod present (user-defined 0 policy)')
bm = (ROOT / 'src' / 'build-meta.js').read_text(encoding='utf-8')
if 'HUB-V' not in bm: add('M12', '-', 'build-meta missing HUB id')

# 输出
by = Counter(x[0] for x in issues)
print(json.dumps({'pages': len(files), 'shots': len(shots), 'unused_shots': len(unused),
                  'sitemap_locs': len(locs), 'issue_counts': dict(by), 'total': len(issues)},
                 ensure_ascii=False, indent=2))
for code, rel, detail in issues[:60]:
    print('  %-9s %-55s %s' % (code, rel, detail))
if len(issues) > 60:
    print('  ... %d more' % (len(issues) - 60))
sys.exit(1 if issues else 0)
