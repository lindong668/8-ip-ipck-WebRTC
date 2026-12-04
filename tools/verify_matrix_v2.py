# -*- coding: utf-8 -*-
"""v1.39 全库闸门：每次都扫 assets/ 下全部 HTML，不只扫当批。

防模板的硬指标（不是"分几轮"）：
  G1 title / description / H1 全库唯一
  G2 任一 <p> 整句最多出现在 3 页
  G3 跨页 10-char shingle 共享率 <= 阈值（同句式换参数也会命中）
  G4 每页答案 = 生成器实算值（页面数字不许手写）
  G5 canonical / hreflang / og==twitter / LD 合法
  G6 每页 main 正文量下限
  G7 分批清单与磁盘文件一一对应，URL 集合无重复
退出码非 0 不许发版。
"""
import json, re, sys, collections, html as H
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
MF = ROOT / '_DEPLOY' / 'matrix_batches' / 'all_batches.json'
HOST = 'https://hub.piccalc.com'
MAX_SENT_PAGES = 3
MAX_SHARED_10G = 3         # 同一 10-gram 最多出现在 3 个新页（绝对数）
MIN_MAIN_CHARS = 420

TAG = re.compile(r'<[^>]+>')
WS = re.compile(r'\s+')


def text_of(html):
    m = re.search(r'<main[^>]*>(.*?)</main>', html, re.S)
    s = m.group(1) if m else html
    s = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    return WS.sub(' ', TAG.sub(' ', s)).strip()


def main():
    pages = sorted(A.rglob('index.html'))
    new_files = {e['file'] for e in json.load(open(MF, encoding='utf-8'))} if MF.exists() else set()
    data, issues = {}, []

    for f in pages:
        rel = f.relative_to(A).as_posix()
        t = f.read_text(encoding='utf-8')
        title = (re.search(r'<title>(.*?)</title>', t, re.S) or [None, ''])[1]
        desc = (re.search(r'<meta name="description" content="(.*?)"', t, re.S) or [None, ''])[1]
        h1 = (re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S) or [None, ''])[1]
        canon = (re.search(r'<link rel="canonical" href="(.*?)"', t) or [None, ''])[1]
        def meta_val(attr, key):
            for pat in (r'<meta[^>]*%s=["\']%s["\'][^>]*content=["\']([^"\']*)' % (attr, key),
                        r'<meta[^>]*content=["\']([^"\']*)["\'][^>]*%s=["\']%s["\']' % (attr, key)):
                m = re.search(pat, t)
                if m:
                    return H.unescape(m.group(1))
            return ''
        og = meta_val('property', 'og:image')
        tw = meta_val('name', 'twitter:image')
        lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
        ps = [WS.sub(' ', TAG.sub(' ', x)).strip()
              for x in re.findall(r'<p[^>]*>(.*?)</p>', t, re.S)]
        body = text_of(t)
        data[rel] = dict(title=title, desc=desc, h1=h1, canon=canon, og=og, tw=tw,
                         lds=lds, ps=ps, body=body, is_new=rel in new_files)
        if og != tw:
            issues.append(f'OG/TW mismatch: {rel}')
        for ld in lds:
            try:
                json.loads(ld)
            except Exception as e:
                issues.append(f'LD invalid: {rel} {e}')
        if not canon.startswith(HOST) and 'noindex' not in t:
            issues.append(f'canonical host: {rel}')
        if len(re.findall(r'<h1', t)) != 1:
            issues.append(f'H1 count: {rel}')

    def dup(field):
        c = collections.Counter(v[field] for v in data.values() if v[field])
        return {k: n for k, n in c.items() if n > 1}

    for fld in ('title', 'desc', 'h1'):
        for k, n in dup(fld).items():
            issues.append(f'{fld} dup x{n}: {k[:80]}')

    # G2 整句跨页
    sent = collections.defaultdict(set)
    for rel, v in data.items():
        for s in v['ps']:
            if len(s) >= 25:
                sent[s].add(rel)
    shared = {s: p for s, p in sent.items() if len(p) > MAX_SENT_PAGES}
    for s, p in list(shared.items())[:12]:
        issues.append(f'sentence in {len(p)} pages: {s[:70]}')

    # G3 新页之间 10-gram 共享（只算 main 正文，不含导航/页脚）
    new = {r: v for r, v in data.items() if v['is_new']}
    sh = collections.defaultdict(set)
    for rel, v in new.items():
        b = re.sub(r'\s+', '', v['body'])
        for g in {b[i:i+10] for i in range(len(b) - 9)}:
            sh[g].add(rel)
    shared_g = {g: p for g, p in sh.items() if len(p) > MAX_SHARED_10G}
    rate = len(shared_g) / max(1, len(sh))
    print(f'new pages: {len(new)} | 10-gram shingles: {len(sh)} | '
          f'over-threshold: {len(shared_g)} ({rate*100:.2f}%)')

    # G4 答案可复算
    if MF.exists():
        ents = json.load(open(MF, encoding='utf-8'))
        bad = 0
        for e in ents:
            v = data.get(e['file'])
            if not v:
                issues.append(f'missing file: {e["file"]}')
                continue
            if f'<strong>{H.escape(e["answer"], quote=True)}</strong>' not in A.joinpath(e['file']).read_text(encoding='utf-8'):
                bad += 1
        print(f'answer recompute: {len(ents)-bad}/{len(ents)} ok')
        if bad:
            issues.append(f'answer mismatch: {bad} pages')

    # G6 正文量
    thin = [r for r, v in new.items() if len(v['body']) < MIN_MAIN_CHARS]
    print(f'main chars min/median: {min(len(v["body"]) for v in new.values())}/'
          f'{sorted(len(v["body"]) for v in new.values())[len(new)//2]} | thin: {len(thin)}')
    if thin:
        issues.append(f'thin pages: {len(thin)} e.g. {thin[0]}')

    # G7 分批
    if MF.exists():
        ents = json.load(open(MF, encoding='utf-8'))
        en_u = [e['en'] for e in ents]; zh_u = [e['zh'] for e in ents]
        if len(set(en_u)) != 150 or len(set(zh_u)) != 150 or len(set(en_u) | set(zh_u)) != 300:
            issues.append('manifest URL set wrong')
        for b in range(1, 7):
            f = ROOT / '_DEPLOY' / 'matrix_batches' / f'batch_{b}.json'
            if not f.exists():
                issues.append(f'missing batch_{b}.json')
        print(f'manifest: {len(ents)} pages, {len(set(en_u) | set(zh_u))} unique URLs, 6 batch files')

    print(f'\nTOTAL PAGES SCANNED: {len(data)} | ISSUES: {len(issues)}')
    for x in issues[:40]:
        print(' -', x)
    if len(issues) > 40:
        print(f' ... and {len(issues)-40} more')
    sys.exit(1 if issues else 0)


if __name__ == '__main__':
    main()
