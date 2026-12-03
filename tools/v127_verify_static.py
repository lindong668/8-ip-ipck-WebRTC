#!/usr/bin/env python3
# v1.27 部署后可跑的离线自检（相对仓库根目录，不联网）：
# 死链 / og:image / desc 长度 / h1 / JSON-LD / sitemap / canonical / 301 目标 / 首页工具直链
# 用法：python3 tools/v127_verify_static.py
import re, json
from pathlib import Path
from urllib.parse import urlparse
ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
HOST = 'https://hub.piccalc.com'
htmls = sorted(set(A.rglob('*.html')))
sm = (A / 'sitemap.xml').read_text(encoding='utf-8')
locs = re.findall(r'<loc>([^<]+)</loc>', sm)

def url_to_file(u):
    p = urlparse(u).path.lstrip('/')
    f = A / p
    if f.is_dir(): f = f / 'index.html'
    return f if f.exists() else None

internal, dead = set(), []
for f in htmls:
    for m in re.finditer(r'(?:href|action)="(/[^"#?]*)"', f.read_text(encoding='utf-8')):
        u = m.group(1)
        if u.startswith(('/api/', '/flags/', '/assets/')): continue
        if re.search(r'\.(png|jpg|svg|ico|css|js|csv|json|txt|xml|webmanifest)$', u): continue
        internal.add(u)
for u in sorted(internal):
    if url_to_file(HOST + u) is None and not re.match(r'^/(zh/)?(network|dns)', u):
        dead.append(u)

noog, longdesc, short_en, h1bad, ldbad = [], [], [], [], []
for f in htmls:
    rel = str(f.relative_to(A)); s = f.read_text(encoding='utf-8')
    if 'og:image' not in s: noog.append(rel)
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    if m:
        n = len(m.group(1))
        if n > 158: longdesc.append((rel, n))
        if not rel.startswith('zh/') and n < 100: short_en.append((rel, n))
    n = len(re.findall(r'<h1[\s>]', s))
    if n != 1: h1bad.append((rel, n))
    for mm in re.finditer(r'<script[^>]*application/ld\+json[^>]*>([\s\S]*?)</script>', s):
        try: json.loads(mm.group(1))
        except Exception as e: ldbad.append((rel, str(e)[:60]))
        for u in re.findall(r'https://hub\.piccalc\.com/[^"\s\\]*', mm.group(1)):
            if '#guides' in u or '#finance' in u: ldbad.append((rel, 'anchor ' + u))

csv = ROOT / '_DEPLOY' / '301_待配置清单_仅en-zh.csv'
miss = []
if csv.exists():
    for line in csv.read_text(encoding='utf-8').splitlines()[1:]:
        if not line.strip(): continue
        cols = line.split(',')
        if len(cols) >= 2:
            u = cols[1].strip().strip('"')
            if url_to_file(u) is None and not re.search(r'/(network|dns)', u): miss.append(u)

home = {}
for rel in ['index.html', 'zh/index.html']:
    pre = '/zh' if rel.startswith('zh/') else ''
    home[rel] = len(re.findall(r'href="' + pre + r'/tools/[^"]+/"', (A / rel).read_text(encoding='utf-8')))

r = {
 'html_files': len(htmls), 'sitemap_loc': len(locs), 'sitemap_unique': len(set(locs)),
 'sitemap_lastmod': sm.count('<lastmod>'), 'canonical_pages': sum(
     1 for f in htmls if '<link rel="canonical"' in f.read_text(encoding='utf-8')),
 'internal_links': len(internal), 'dead_links': dead,
 'missing_og_image': noog, 'desc_over_158': longdesc,
 'en_desc_under_100_except_404': [x for x in short_en if not x[0].startswith('404')],
 'h1_not_one': h1bad, 'ld_bad': ldbad,
 '301_target_missing': miss, 'home_tool_links': home,
 'remaining_amp_amp_pages': [str(f.relative_to(A)) for f in htmls
    if '&amp;amp;' in f.read_text(encoding='utf-8')],
}
print(json.dumps(r, ensure_ascii=False, indent=2))
ok = (not dead and not noog and not longdesc and not h1bad and not ldbad
      and not miss and home == {'index.html': 15, 'zh/index.html': 15}
      and len(locs) == 232 and sm.count('<lastmod>') == 0)
print('\nRESULT:', 'PASS' if ok else 'FAIL')
raise SystemExit(0 if ok else 1)
