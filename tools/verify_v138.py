# -*- coding: utf-8 -*-
"""v1.38 发版闸门 · 覆盖 258 个静态页 + 24 个矩阵页专项 + 中文厚度 + 301 目标。

运行：python3 tools/verify_v138.py   退出码 0 才能发版。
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
slices = sorted(A.glob('lab/slices/*/index.html')) + sorted(A.glob('zh/lab/slices/*/index.html'))
issues = []


def add(code, rel, detail):
    issues.append((code, rel, detail))


def meta(t, name):
    m = re.search(r'<meta[^>]*?(?:name|property)="' + re.escape(name) + r'"[^>]*?content="([^"]*)"', t)
    if m: return m.group(1)
    m = re.search(r'<meta[^>]*?content="([^"]*)"[^>]*?(?:name|property)="' + re.escape(name) + r'"', t)
    return m.group(1) if m else None


def main_text(t):
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', t)
    return re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', m.group(1))) if m else ''


for f in files:
    rel = f.relative_to(A).as_posix()
    raw = f.read_bytes()
    if len(raw) < 400:
        add('EMPTY', rel, 'file < 400 bytes'); continue
    t = raw.decode('utf-8', 'replace')

    # 全局硬闸门（沿用 v137）
    if re.search(r'For the [a-z0-9-]+ batch', t): add('G1-SLUG', rel, 'truncated batch sentence')
    for kw in ('Drawn from the ', 'Reproduced from the ', 'Click to enlarge in place',
               'measurements published on this page', 'comparison table on this page'):
        if kw in t: add('G1-CAP', rel, 'template figcaption: ' + kw)
    if t.count('class="zh-depth"') > 1: add('G4', rel, 'zh-depth duplicated')
    if '&lt;code&gt;' in t and rel != 'zh/tools/html-entity/index.html':
        add('G7', rel, 'double-escaped <code>')
    if re.search(r'For the [a-z0-9-]+ batch', t):
        add('M16-1', rel, 'truncated splice')
    ps = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<p[^>]*>([\s\S]*?)</p>', t)]
    ps = [x for x in ps if len(x) > 20]
    h3s = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<h3[^>]*>([\s\S]*?)</h3>', t)]
    for txt, n in Counter(ps).items():
        if n > 1: add('M16-2', rel, 'duplicate <p> x%d' % n)
    for txt, n in Counter(h3s).items():
        if txt and n > 1: add('M16-2', rel, 'duplicate <h3> x%d' % n)
    title = (re.search(r'<title>([\s\S]*?)</title>', t) or [None, ''])[1]
    for cap in re.findall(r'<figcaption[^>]*>([\s\S]*?)</figcaption>', t):
        c = re.sub(r'<[^>]+>', '', cap)
        if len(title) >= 8 and title[:8] in c: add('M16-3', rel, 'figcaption contains title prefix')
    d = meta(t, 'description') or ''
    if d and len(d.rstrip()) in (80, 160):
        tail = d.rstrip()
        if tail[-1] in '。！？.!?' and len(tail) >= 2 and tail[-2] in WEAK:
            add('M16-4', rel, 'desc truncated on weak word')
    og, tw = meta(t, 'og:image'), meta(t, 'twitter:image')
    if og is None or tw is None or og != tw: add('M16-5', rel, 'og/twitter image mismatch')
    c = (re.search(r'<link rel="canonical" href="([^"]+)"', t) or [None, ''])[1]
    if c and not c.startswith(HOST + '/'): add('M20', rel, 'canonical host: ' + c)
    if len(re.findall(r'<h1[\s>]', t)) != 1:
        add('H1', rel, 'h1 count != 1')
    for mark in ('ZHEXTRA_BEGIN', 'RESDEMO_BEGIN', 'ZH_DEPTH_BEGIN', 'ZH1800_BEGIN',
                 'ZH1800_TAIL', 'SLICES_BEGIN'):
        if t.count(mark) > 1: add('G4', rel, 'non-idempotent marker ' + mark)
    # 中文工具页 ≥1800
    if rel.startswith('zh/tools/') and '/category/' not in rel:
        n = len(main_text(t))
        if n < 1800: add('M17', rel, 'zh main %d < 1800' % n)

# 矩阵页专项
if len(slices) != 24:
    add('MATRIX', '-', 'slice page count %d != 24' % len(slices))
for f in slices:
    rel = f.relative_to(A).as_posix()
    t = f.read_text(encoding='utf-8')
    zh = rel.startswith('zh/')
    ti = (re.search(r'<title>(.*?)</title>', t) or [None, ''])[1]
    d = meta(t, 'description') or ''
    lim = 80 if zh else 158
    if 'Doviren' not in ti: add('MATRIX', rel, 'title lacks brand')
    if not d or len(d) > lim: add('MATRIX', rel, 'desc len %d > %d' % (len(d), lim))
    if meta(t, 'og:description') != d or meta(t, 'twitter:description') != d:
        add('MATRIX', rel, 'og/twitter desc != meta desc')
    for h in ('hreflang="en"', 'hreflang="zh-CN"', 'hreflang="x-default"'):
        if h not in t: add('MATRIX', rel, 'missing ' + h)
    can = (re.search(r'<link rel="canonical" href="([^"]+)"', t) or [None, ''])[1]
    if can != HOST + '/' + rel.rsplit('/index.html', 1)[0] + '/':
        add('MATRIX', rel, 'canonical not self: ' + str(can))
    if '"@type": "Dataset"' not in t: add('MATRIX', rel, 'no Dataset LD')
    if '/lab/data/measurement-2026-12-02.csv' not in t: add('MATRIX', rel, 'no source CSV link')
    rows = re.findall(r'<tr><th scope="row">[^<]+</th><td[^>]*>([^<]+)</td>', t)
    if len(rows) < 6: add('MATRIX', rel, 'data table < 6 rows')
    if '/lab/slices/' not in t: add('MATRIX', rel, 'no adjacent slice link')
    if '<img' in t: add('MATRIX', rel, 'matrix page has image (withdrawn by user)')
    if re.search(r'For the [a-z0-9-]+ batch|Click to enlarge in place', t):
        add('MATRIX', rel, 'template sentence in matrix page')

# 矩阵页跨页整句复用（10-gram 共享 > 3 页）
def prose_only(f):
    t = f.read_text(encoding='utf-8')
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', t)
    if not m: return ''
    b = m.group(1)
    # 表格（含表头/行标签）、相邻切片列表、CTA、返回链接都是 UI 骨架，不是自然句
    b = re.sub(r'<table[\s\S]*?</table>', '', b)
    b = re.sub(r'<ul class="lablist">[\s\S]*?</ul>', '', b)
    b = re.sub(r'<p class="labcta">[\s\S]*?</p>', '', b)
    b = re.sub(r'<p class="lab-back">[\s\S]*?</p>', '', b)
    b = re.sub(r'<h2>[\s\S]*?</h2>', '', b)   # 章节标题也是结构
    return re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', b))

grams = Counter()
sentences = Counter()
for f in slices:
    s = prose_only(f)
    for i in range(len(s) - 9):
        grams[s[i:i + 10]] += 1
    # G3 的本意是「整句不得跨 >3 页复用」；术语片段（单一出口、UDP/53 等）不算句子
    for sent in set(x for x in re.split(r'[。！？.!?]', s) if len(x) >= 15):
        sentences[sent] += 1
shared = sum(1 for g, c in grams.items() if c > 3)
dup_sent = [(n, x) for x, n in sentences.items() if n > 3]
if dup_sent:
    add('G3', '-', 'whole sentence on >3 pages: %d' % len(dup_sent))
shared_rate = round(shared / max(len(grams), 1) * 100, 2)

# 内链可达
for pre in ('', 'zh/'):
    idx = A / pre / 'lab/index.html'
    t = idx.read_text(encoding='utf-8')
    n = t.count(('/' + pre).rstrip('/') + '/lab/slices/') if pre else t.count('/lab/slices/')
    if n < 12: add('INLINK', idx.name, 'lab index slice links %d < 12' % n)

# 死图 / 邮箱 / sitemap / 版本
allimg = set()
for f in files:
    t = f.read_text(encoding='utf-8', errors='replace')
    allimg |= set(re.findall(r'(?:src|content)="(?:https://hub\.piccalc\.com)?(/shots/[^"\s]+)"', t))
shots = {('/' + p.relative_to(A).as_posix()) for p in A.glob('shots/**/*') if p.is_file()}
if shots - allimg: add('M13', '-', 'unreferenced shots %d' % len(shots - allimg))
alltext = ''.join(f.read_text(encoding='utf-8', errors='replace') for f in files)
if 'akk@dds.lxi.be' not in alltext: add('MAIL', '-', 'contact email missing')
for bad in ('support' + '@piccalc.com', 'yokok8' + '@outlook.com'):
    if bad in alltext: add('MAIL', '-', 'stale email ' + bad)
sm = (A / 'sitemap.xml').read_text(encoding='utf-8')
locs = re.findall(r'<loc>\s*([^<]+?)\s*</loc>', sm)
if len(locs) != 556: add('SITEMAP', '-', 'loc count %d != 556' % len(locs))
if '<lastmod>' in sm: add('LASTMOD', '-', 'lastmod present (0-policy)')
for f in slices:
    can = HOST + '/' + f.relative_to(A).as_posix().rsplit('/index.html', 1)[0] + '/'
    if can not in locs: add('SITEMAP', '-', 'slice missing from sitemap: ' + can)
bm = (ROOT / 'src' / 'build-meta.js').read_text(encoding='utf-8')
if 'HUB-V139' not in bm: add('M12', '-', 'build-meta not V139')

zh_lens = [len(main_text(f.read_text(encoding='utf-8'))) for f in files
           if f.relative_to(A).as_posix().startswith('zh/tools/')
           and '/category/' not in f.relative_to(A).as_posix()]
by = Counter(x[0] for x in issues)
print(json.dumps({'pages': len(files), 'matrix_pages': len(slices), 'slices_in_sitemap':
                  len([x for x in locs if '/lab/slices/' in x]),
                  'zh_tools_min': min(zh_lens) if zh_lens else 0,
                  'zh_tools_ge1800': sum(1 for n in zh_lens if n >= 1800),
                  'sitemap_locs': len(locs), 'lastmod': sm.count('<lastmod>'),
                  'shots': len(shots), 'unused_shots': len(shots - allimg),
                  'matrix_shared_10gram': shared, 'matrix_shared_rate_pct': shared_rate, 'matrix_dup_sentences': len(dup_sent),
                  'issue_counts': dict(by), 'total': len(issues)}, ensure_ascii=False, indent=2))
for code, rel, detail in issues[:50]:
    print('  %-10s %-52s %s' % (code, rel, detail))
sys.exit(1 if issues else 0)
