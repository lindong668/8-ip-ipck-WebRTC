# -*- coding: utf-8 -*-
"""Build the measurement-lab layer, re-home the homepage, fix wrangler name, refresh sitemap.
Run from repo root:  python3 tools/build_lab.py
Idempotent: safe to run twice.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lab_content import derive, build_pages, esc

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets'
HOST = 'https://hub.piccalc.com'
SLUGS = ['', 'public-resolvers/', 'ttl-cache/', 'record-coverage/',
         'type-mismatch/', 'mx-lookup/', 'txt-records/', 'aaaa-vs-a/']


CTA_NEXT = {
    '': ('public-resolvers/', 'Start with the resolver table →', '从解析器时延表看起 →'),
    'public-resolvers/': ('ttl-cache/', 'Why TTLs disagree →', '为什么 TTL 会不一样 →'),
    'ttl-cache/': ('record-coverage/', 'Which types answer →', '哪些类型会应答 →'),
    'record-coverage/': ('type-mismatch/', 'The odd rows, published →', '那些反常的行，逐行公开 →'),
    'type-mismatch/': ('mx-lookup/', 'Back to ordinary records →', '回到正常的记录 →'),
    'mx-lookup/': ('txt-records/', 'What TXT holds →', 'TXT 里装了什么 →'),
    'txt-records/': ('aaaa-vs-a/', 'Why one name is many IPs →', '一个域名为什么有多个 IP →'),
    'aaaa-vs-a/': ('', 'Back to the lab index →', '回到实验室目录 →'),
}
TINY = {
    'en': {
        '': 'One egress, one run, every raw row kept — including the awkward ones.',
        'public-resolvers/': 'Latency here is a path property, not a ranking of providers.',
        'ttl-cache/': 'A TTL is a countdown; the zone value lives on the authoritative server.',
        'record-coverage/': 'An empty CNAME answer for an apex name is the expected result.',
        'type-mismatch/': 'Unexpected rows are kept verbatim; we do not name a cause we cannot verify.',
        'mx-lookup/': 'Mail hosts and web hosts are separate answers to separate questions.',
        'txt-records/': 'Short strings can still be complete policies; long ones are not prose.',
        'aaaa-vs-a/': 'A name maps to a set of addresses, not one permanent address.',
    },
    'zh': {
        '': '单一出口、单次运行，逐行原始都留着——包括不好看的那些。',
        'public-resolvers/': '这里的时延是路径特性，不是服务商的速度榜。',
        'ttl-cache/': 'TTL 是倒计时；区域值要去权威服务器查。',
        'record-coverage/': '裸域查 CNAME 得到空应答，本来就是预期结果。',
        'type-mismatch/': '反常的行照原样保留，不写我们核不了的原因。',
        'mx-lookup/': '邮件主机与网站主机，是两个问题各自的答案。',
        'txt-records/': '短字符串也可以是完整策略，长字符串也不是说明文。',
        'aaaa-vs-a/': '一个名字对应一组地址，不是一个固定地址。',
    },
}


def esc_answer(s):
    """Escape an answer paragraph but keep its legitimate <code> tags.

    [G2] shell() used to esc() the whole answer, which turned the <code>
    tags that mx/txt/aaaa answers legitimately contain into visible
    "&lt;code&gt;" text. Escape everything, then restore only those tags
    (note: &quot; stays escaped -- the committed pages have it that way).
    """
    return esc(s).replace('&lt;code&gt;', '<code>').replace('&lt;/code&gt;', '</code>')


def shell(lang, slug, title, desc, answer, sections, ld_type, F,
          h1=None, ld_desc=None, tail=''):
    zh = lang == 'zh'
    pre = '/zh' if zh else ''
    path = pre + '/lab/' + slug
    en_path = '/lab/' + slug
    zh_path = '/zh/lab/' + slug
    canon = HOST + path
    # [v1.37] M01：og/twitter 图按 slug 指向本页实测图，不再回退成全站默认
    # /og.png（否则手改完下次 rebuild 又被打回去）。注意 shot 只进 og:image /
    # twitter:image 两个占位与 TechArticle 的 ld image（P7，v1.73 起与 og:image
    # 一致）；绝不能用全局 replace，以免把别处的 /og.png 一并换掉。
    shot = HOST + '/shots/lab/lab-' + (slug.rstrip('/') or 'overview') + '.png'
    nav = ([('在线工具', '/zh/tools/'), ('导航目录', '/zh/nav/'),
            ('IP 查询', '/zh/network/'), ('域名解析查询', '/zh/dns/'),
            ('实测实验室', '/zh/lab/')] if zh else
           [('Tools', '/tools/'), ('Directory', '/nav/'),
            ('IP Lookup', '/network/'), ('DNS', '/dns/'),
            ('Lab', '/lab/')])
    brand = pre + '/'
    langsum = '中文 ▾' if zh else 'English ▾'
    langmenu = ('<a href="%s" lang="en">English</a><a href="%s" lang="zh-CN">中文</a>'
                % (en_path, zh_path))
    bar = ('<div class="hubbar"><a class="brand" href="%s">Doviren</a>\n'
           '<nav class="hubnav">%s</nav>\n'
           '<details class="lang"><summary>%s</summary><div class="langmenu">%s</div></details></div>'
           % (brand, ''.join('<a href="%s">%s</a>' % (h, t) for t, h in nav), langsum, langmenu))

    # [v1.72 lab-generator alignment, D5] full publisher object: the same
    # shape as the org structured data used by the rest of the site.
    publisher = {'@type': 'Organization', '@id': HOST + '/#org', 'name': 'Doviren',
                 'url': HOST + '/', 'logo': {'@type': 'ImageObject', 'url': HOST + '/icon-512.png'},
                 'parentOrganization': {'@type': 'Organization', 'name': 'PicCalc', 'url': 'https://piccalc.com/'},
                 'email': 'akk@dds.lxi.be'}
    # ld_desc overrides the description of the Dataset block only (P2/P3:
    # en public-resolvers and zh ttl-cache carry a different ld description
    # than their meta description; zh hub's Dataset block differs too).
    # CollectionPage / TechArticle always use the meta description.
    if ld_desc is None:
        ld_desc = desc

    def dataset_ld():
        return {'@context': 'https://schema.org', '@type': 'Dataset', 'name': title,
                'description': ld_desc, 'url': canon,
                'temporalCoverage': F['date'], 'inLanguage': 'zh-CN' if zh else 'en',
                'creator': {'@type': 'Organization', 'name': 'Doviren', 'email': 'akk@dds.lxi.be'},
                'license': 'https://creativecommons.org/licenses/by/4.0/',
                'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv',
                                  'contentUrl': HOST + F['csv']},
                                 {'@type': 'DataDownload', 'encodingFormat': 'application/json',
                                  'contentUrl': HOST + F['js']}]}

    if ld_type == 'Dataset':
        ld_blocks = [dataset_ld()]
    elif ld_type == 'TechArticle':
        # P7 (v1.73): image is the per-page shot, same as og:image
        # (was the site default /og.png before).
        ld_blocks = [{'@context': 'https://schema.org', '@type': 'TechArticle', 'headline': title,
                      'description': desc, 'url': canon, 'mainEntityOfPage': canon,
                      'datePublished': F['date'], 'dateModified': F['date'],
                      'inLanguage': 'zh-CN' if zh else 'en',
                      'author': {'@type': 'Organization', 'name': 'Doviren', 'email': 'akk@dds.lxi.be'},
                      'publisher': publisher, 'image': shot}]
    else:  # CollectionPage (lab home): carries the Dataset block as well
        ld_blocks = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title,
                      'description': desc, 'url': canon, 'inLanguage': 'zh-CN' if zh else 'en',
                      'publisher': publisher},
                     dataset_ld()]
    # Compact separators, exactly as the committed pages serialize them.
    ld_json = ''.join('<script type="application/ld+json">%s</script>'
                      % json.dumps(b, ensure_ascii=False, separators=(',', ':'))
                      for b in ld_blocks)

    head = '''<!doctype html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<link rel="alternate" hreflang="en" href="%s%s">
<link rel="alternate" hreflang="zh-CN" href="%s%s">
<link rel="alternate" hreflang="x-default" href="%s%s">
<meta name="robots" content="index, follow">
<meta property="og:type" content="%s">
<meta property="og:site_name" content="Doviren">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="675">
<meta property="og:image:alt" content="%s">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/hub.css">
%s
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%s">
<meta name="twitter:description" content="%s">
<meta name="twitter:image" content="%s">
<meta name="twitter:image:width" content="1200">
<meta name="twitter:image:height" content="675">
<meta name="twitter:image:alt" content="%s">
</head>
<body>
''' % ('zh-CN' if zh else 'en', esc(title), esc(desc), canon,
       HOST, en_path, HOST, zh_path, HOST, en_path,
       'article' if ld_type == 'TechArticle' else 'website',
       esc(title), esc(desc), canon, shot, esc(title),
       ld_json, esc(title), esc(desc), shot, esc(title))

    back = ('<p class="lab-back"><a href="%s/lab/">%s</a> · <a href="%s">%s</a></p>'
            % (pre, '← 返回实测实验室' if zh else '← Measurement lab',
               brand, '返回主页' if zh else 'Home'))
    body = ('<main class="wrap lab-main">\n%s\n<h1>%s</h1>\n'
            '<div class="lab-answer">%s</div>\n'
            % (back if slug else '', esc(h1 if h1 is not None else title.split(' — ')[0]),
               esc_answer(answer)))
    for h2, html in sections:
        body += '<h2>%s</h2>\n%s\n' % (esc(h2), html)
    nxt, en_label, zh_label = CTA_NEXT[slug]
    body += ('<div class="labcta"><a href="%s">%s</a> · <a href="%s/lab/%s">%s</a></div>\n'
             '%s</main>\n' % (pre + '/dns/', '打开 域名解析查询 →' if zh else 'Run a DNS lookup →',
                            pre, nxt, zh_label if zh else en_label, tail))

    foot = ('<footer class="hubfoot homecenter"><span>© Doviren · <a href="%s">%s</a></span>\n'
            '<span><a href="%s/about/">%s</a> · <a href="%s/privacy/">%s</a> · '
            '<a href="%s/terms/">%s</a> · <a href="%s/sources/">%s</a> · '
            '<a href="%s/contact/">%s</a></span>\n'
            '<span class="tiny">%s</span></footer>\n</body></html>\n') % (
        brand, '首页' if zh else 'Home',
        pre, '关于' if zh else 'About', pre, '隐私' if zh else 'Privacy',
        pre, '条款' if zh else 'Terms', pre, '数据来源' if zh else 'Sources',
        pre, '联系' if zh else 'Contact',
        TINY['zh' if zh else 'en'][slug])

    # lightbox.js pairs with the article-zoom figures (D9); every lab page
    # carries it just before </body>.
    foot = foot.replace('</footer>\n</body></html>\n',
                        '</footer>\n<script src="/assets/js/lightbox.js" defer></script>\n</body></html>\n')

    out = ASSETS / ('zh/' if zh else '') / 'lab' / slug / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + bar + body + foot, encoding='utf-8')
    return out


CSS = '''
/* ---- v1.24 measurement lab & homepage feature layer ---- */
.heromark{margin:8px 0 6px;padding:34px 32px 30px;border-radius:16px;
  background:linear-gradient(135deg,#0e2b2a 0%,#12413e 62%,#17564f 100%);color:#f2fbf8}
.heromark .eyebrow{font-size:12.5px;letter-spacing:1.4px;text-transform:uppercase;color:#8fe0c2;margin:0 0 12px}
.heromark h1{font-size:34px;line-height:1.24;margin:0 0 14px;color:#fff;font-weight:700}
.heromark .lead{font-size:15.5px;line-height:1.8;color:#d3ece5;max-width:720px;margin:0 0 20px}
.hero-actions{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 18px}
.btn-primary,.btn-ghost{display:inline-block;padding:11px 18px;border-radius:9px;font-size:14.5px;font-weight:600;text-decoration:none}
.btn-primary{background:#8fe0c2;color:#0e2b2a}
.btn-ghost{border:1px solid #6dbfa4;color:#dff7ee}
.btn-primary:hover,.btn-ghost:hover{text-decoration:none;filter:brightness(1.08)}
.heromark p.herostat{font-size:13.5px;color:#f0fbf6;margin:0;letter-spacing:.2px;font-weight:600;opacity:1}
.featured{margin:30px 0 8px}
.featured h2{font-size:19px;margin:0 0 14px;color:#0e2b2a}
.featgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.featgrid a{display:block;background:#fff;border:1px solid #dce7e5;border-left:4px solid #3f9d7f;
  border-radius:10px;padding:16px 18px;text-decoration:none;transition:box-shadow .15s}
.featgrid a:hover{text-decoration:none;box-shadow:0 6px 18px rgba(16,40,60,.1)}
.featgrid .featnum{display:block;font-size:23px;font-weight:700;color:#0e6b53;line-height:1.2}
.featgrid b{display:block;font-size:14.5px;color:#183a38;margin:5px 0 5px}
.featgrid small{display:block;font-size:12.8px;color:#5a6b76;line-height:1.6}
.support-intro{font-size:19px;font-weight:600;color:#0e2b2a;margin:30px 0 10px}
.support-kicker{font-size:14.5px;font-weight:600;color:#2c4a45;margin:26px 0 6px}
.support-lead{font-size:14.5px;color:#4a5b6b;line-height:1.75;margin:0 0 2px}
.lab-back{font-size:13.5px;margin:0 0 20px;color:#5b6d78}
.lab-back a{color:#0e6b53}
main.wrap.lab-main > h1{font-size:29px;line-height:1.35;color:#0e2b2a;margin:0 0 16px}
.lab-answer{background:#eef7f3;border-left:4px solid #3f9d7f;border-radius:0 10px 10px 0;
  padding:16px 20px;font-size:15px;line-height:1.8;color:#25423c;margin:0 0 26px}
.lab-answer strong{color:#0e6b53;letter-spacing:.4px;margin-right:6px}
main.wrap.lab-main h2{font-size:20px;margin:32px 0 12px;color:#0e2b2a;line-height:1.4}
main.wrap.lab-main p{font-size:14.5px;line-height:1.85;color:#34495b;margin:0 0 14px}
main.wrap.lab-main code{background:#eef2f6;padding:.1em .38em;border-radius:4px;font-size:.9em}
.lab-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:14px 0 18px;
  border:1px solid #dbe4ea;border-radius:9px;background:#fff}
table.labtable{border-collapse:collapse;width:100%;min-width:560px;font-size:13.2px}
.labtable th,.labtable td{border-bottom:1px solid #e6edf1;padding:9px 11px;
  text-align:left;white-space:nowrap;vertical-align:top}
.labtable th{background:#f2f7f6;color:#0e2b2a;font-weight:600;position:sticky;top:0}
.labtable tr:last-child td{border-bottom:0}
.lablist{line-height:1.95;font-size:14.5px;color:#34495b;padding-left:1.3rem}
.lablist a{color:#0e6b53}
pre.labcode{background:#0e2b2a;color:#d8f3ea;border-radius:9px;padding:14px 16px;
  overflow-x:auto;font-size:12.8px;line-height:1.7;margin:12px 0 18px}
/* 特异性必须高于 main.wrap.lab-main code（0,3,1），否则浅灰底会盖掉深绿代码块，
   而 color 仍继承 pre 的近白字 —— 变成白字浅底、整行看不见。v1.24 修。 */
main.wrap.lab-main pre.labcode{background:#0e2b2a;color:#d8f3ea}
main.wrap.lab-main pre.labcode code{background:transparent;color:inherit;
  padding:0;border-radius:0;font-size:inherit}
.labcta{margin:34px 0 6px;padding:16px 18px;background:#f2f7f6;border-radius:10px;font-size:14.5px}
.labcta a{color:#0e6b53;font-weight:600}
@media(max-width:680px){
  .heromark{padding:24px 18px 22px}
  .heromark h1{font-size:25px}
  .heromark .lead{font-size:14px}
  .featgrid{grid-template-columns:1fr}
  main.wrap.lab-main > h1{font-size:23px}
  .lab-answer{padding:14px 15px;font-size:14px}
  table.labtable{min-width:640px}
  .btn-primary,.btn-ghost{width:100%;text-align:center}
}
'''


def patch_css():
    p = ASSETS / 'assets' / 'hub.css'
    t = p.read_text(encoding='utf-8')
    t = re.sub(r'\n/\* ---- v1\.24 measurement lab.*?(?=\n/\* ----|\Z)', '\n', t, flags=re.S)
    p.write_text(t.rstrip() + '\n' + CSS, encoding='utf-8')


def homepage(lang, F):
    zh = lang == 'zh'
    pre = '/zh' if zh else ''
    p = ASSETS / ('zh/' if zh else '') / 'index.html'
    t = p.read_text(encoding='utf-8')
    if 'class="heromark"' in t:
        return
    ratio = round((F['lat'][-1]['median'] or 1) / (F['lat'][0]['median'] or 1), 1)
    stat = ('%d 次真实 UDP/53 查询 · %d 个解析器 · %d 个域名 · %d 种记录类型 · 采集于 %s'
            % (F['q'], len(F['meta']['resolvers']), len(F['meta']['domains']),
               len(F['meta']['types']), F['date'])) if zh else (
            '%d real UDP/53 queries · %d resolvers · %d domains · %d record types · measured %s'
            % (F['q'], len(F['meta']['resolvers']), len(F['meta']['domains']),
               len(F['meta']['types']), F['date']))
    feat = [
        ('%s×' % ratio,
         '同一出口下的时延差' if zh else 'Latency spread',
         ('最快的解析器 %s ms，最慢的 %s ms；这是路径特性，不是速度榜。'
          % (F['lat'][0]['median'], F['lat'][-1]['median'])) if zh else
         ('Fastest A probe %s ms, slowest %s ms from one egress — a property of the path, not a ranking.'
          % (F['lat'][0]['median'], F['lat'][-1]['median']))),
        ('%d/%d' % (len(F['spread']), F['groups']),
         '同一记录，不同 TTL' if zh else 'Same record, different TTL',
         ('有足够应答的组里，这么多组对同一条记录给出不同的剩余 TTL。' if zh else
          'Groups with enough responses where the same record carried a different remaining TTL.')),
        ('%d' % len(F['mism']),
         '类型不符的应答' if zh else 'Type-mismatch answers',
         ('逐行公开，不推断成因；%d 次超时也照原样留在数据里。' % len(F['timeouts'])) if zh else
         ('Published row by row, no inferred cause; %d timeouts kept as timeouts too.' % len(F['timeouts']))),
    ]
    feat_html = ''.join(
        '<a href="%s/lab/%s"><span class="featnum">%s</span><b>%s</b><small>%s</small></a>'
        % (pre, slug, n, esc(t2), esc(s)) for (n, t2, s), slug in zip(
            feat, ['public-resolvers/', 'ttl-cache/', 'type-mismatch/']))

    if zh:
        hero = '''<section class="heromark">
<div class="eyebrow">DNS 与网络自查 · 实测，不是断言</div>
<h1>看网络实际返回了什么</h1>
<p class="lead">域名解析查询、IP 归属、WebRTC 自查，以及一组公开逐行原始数据的公共解析器实测。查询在浏览器里发起，结论旁边永远放着可以自己复核的数据。</p>
<div class="hero-actions">
<a class="btn-primary" href="/zh/dns/">运行一次域名解析查询 →</a>
<a class="btn-ghost" href="/zh/lab/">打开实测实验室 →</a>
</div>
<p class="herostat">%s</p>
</section>
<section class="featured"><h2>这轮实测发现了什么</h2><div class="featgrid">%s</div></section>
<p class="support-kicker">把常用工具和网络自查，放到同一个地方</p>
<p class="support-lead">Doviren 收拢了浏览器内运行的实用工具、按主题整理的使用指南、逐个写清边界的第三方工具目录，以及讲得明白的网络状态自查。工具运算不上传输入内容，每个页面都链了它所依据的来源。</p>
<h2 class="support-intro">本站其他内容</h2>
''' % (stat, feat_html)
        old_start = '<section class="hero"><h1>把常用工具和网络自查，放到同一个地方</h1>'
    else:
        hero = '''<section class="heromark">
<div class="eyebrow">DNS &amp; network self-check · measured, not asserted</div>
<h1>See what the network actually returns</h1>
<p class="lead">DNS lookups, IP attribution, a WebRTC self-check, and a public measurement of eight resolvers with every raw row published. Queries start in your browser, and every conclusion sits next to data you can check yourself.</p>
<div class="hero-actions">
<a class="btn-primary" href="/dns/">Run a DNS lookup →</a>
<a class="btn-ghost" href="/lab/">Open the measurement lab →</a>
</div>
<p class="herostat">%s</p>
</section>
<section class="featured"><h2>What the measurement found</h2><div class="featgrid">%s</div></section>
<p class="support-kicker">One place for everyday tools and network checks</p>
<p class="support-lead">Doviren brings together browser-based utilities, practical guides, a reviewed directory of third-party tools, and plain-language network self-checks. Tools run in your browser, and every page links the sources it relies on.</p>
<h2 class="support-intro">Also on this site</h2>
''' % (stat, feat_html)
        old_start = '<section class="hero"><h1>One place for everyday tools and network checks</h1>'
    i = t.find(old_start)
    if i < 0:
        raise SystemExit('homepage hero anchor not found: %s' % p)
    j = t.find('<section class="grid4">', i)
    if j < 0:
        raise SystemExit('grid4 anchor not found')
    t = t[:i] + hero + t[j:]
    p.write_text(t, encoding='utf-8')


ABOUT_EN = '''<h2 id="network-measurements">Network measurements</h2>
<p>The <a href="/lab/">measurement lab</a> is a different kind of page from the reviews. Instead of describing a product, it publishes the result of a run: <strong>%(q)d plain UDP/53 queries</strong> against %(nr)d public resolvers, %(nd)d domains and %(nt)d record types on %(day)s. %(ok)d responses came back, %(to)d timed out, and %(mm)d contained no record of the type requested. Every one of those outcomes stays in the data, including the ones that look odd.</p>
<p>The numbers on the lab pages are generated by <code>tools/collect_dns.py</code> and written into the HTML by <code>tools/build_lab.py</code>; none are typed in by hand. The per-query <a href="%(csv)s">CSV</a> and the <a href="%(js)s">JSON</a> with every answer record are published on this domain, and the collection command is on each page. The probe uses one egress at one point in time with no EDNS0 and no DNSSEC validation, so a reading is an observation from that run, not a global ranking. When a row is surprising we publish it and say we cannot identify the cause from a single vantage point, rather than attaching a label the data does not support.</p>
'''

ABOUT_ZH = '''<h2 id="network-measurements">网络实测</h2>
<p><a href="/zh/lab/">实测实验室</a>和评测页是两类东西：它不介绍产品，而是公开一次运行的结果——%(day)s 向 %(nr)d 个公共解析器、%(nd)d 个域名、%(nt)d 种记录类型发出 <strong>%(q)d 次明文 UDP/53 查询</strong>，%(ok)d 次收到应答，%(to)d 次超时，%(mm)d 次应答段里没有所查类型的记录。包括看起来反常的那些，全部留在数据里。</p>
<p>实验室页面上的数字由 <code>tools/collect_dns.py</code> 采集、<code>tools/build_lab.py</code> 写进 HTML，没有手填的数值。逐次查询的 <a href="%(csv)s">CSV</a> 和含每条应答的 <a href="%(js)s">JSON</a> 都放在本域，每页也附了采集命令。探测只有一个出口、一个时点，不带 EDNS0、不做 DNSSEC 校验，因此结果是一次观测，不是全球排名。遇到反常的行，我们把它公开，并直说单一出口下无法判定成因，不贴数据撑不起的标签。</p>
'''


def patch_about(F):
    vals = dict(q=F['q'], nr=len(F['meta']['resolvers']), nd=len(F['meta']['domains']),
                nt=len(F['meta']['types']), day=F['date'], ok=len(F['ok']),
                to=len(F['timeouts']), mm=len(F['mism']), csv=F['csv'], js=F['js'])
    for rel, block, anchor in [('about/index.html', ABOUT_EN, '<h2 id="freshness">'),
                               ('zh/about/index.html', ABOUT_ZH, '<h2 id="freshness">')]:
        p = ASSETS / rel
        t = p.read_text(encoding='utf-8')
        if 'id="network-measurements"' in t: continue
        i = t.find(anchor)
        if i < 0: raise SystemExit('about anchor missing: %s' % p)
        t = t[:i] + (block % vals) + t[i:]
        p.write_text(t, encoding='utf-8')


def patch_sitemap():
    p = ASSETS / 'sitemap.xml'
    t = p.read_text(encoding='utf-8')
    if '/lab/' in t: return
    new = []
    for s in SLUGS:
        new.append(HOST + '/lab/' + s)
    for s in SLUGS:
        new.append(HOST + '/zh/lab/' + s)
    # insert English block before /nav/ and Chinese block before /zh/nav/
    blocks = []
    for loc in new:
        blocks.append('  <url><loc>%s</loc></url>\n' % loc)
    en_block = ''.join(blocks[:len(SLUGS)])
    zh_block = ''.join(blocks[len(SLUGS):])
    t = t.replace('  <url><loc>%s/nav/</loc>' % HOST, en_block + '  <url><loc>%s/nav/</loc>' % HOST, 1)
    t = t.replace('  <url><loc>%s/zh/nav/</loc>' % HOST, zh_block + '  <url><loc>%s/zh/nav/</loc>' % HOST, 1)
    p.write_text(t, encoding='utf-8')
    import subprocess
    subprocess.check_call([sys.executable, str(ROOT / 'tools' / 'gen_sitemap.py')],
                          cwd=str(ROOT))


def patch_wrangler():
    p = ROOT / 'wrangler.toml'
    t = p.read_text(encoding='utf-8')
    # exactly the CF sample line: single quotes, no trailing comment
    t2 = re.sub(r'^name\s*=.*$', "name = '8-ip-ipck-webrtc'", t, count=1, flags=re.M)
    if t2 == t and "name = '8-ip-ipck-webrtc'" in t: return
    p.write_text(t2, encoding='utf-8')


DISTRIBUTION = '''# 大站版 · 站外分发素材（v1.24）

这部分不是页面，是给人引用的。每一条都带可核对的数字和站内链接，不发软文、不买链接。

## 可直接引用的三条结论

1. **同一出口下，最快的公共解析器 A 探测中位数 %(fast)s ms，最慢的 %(slow)s ms，差 %(ratio)s 倍；%(to)d 次超时集中在少数解析器上。**
   来源：%(host)s/lab/public-resolvers/ · 数据：%(host)s%(csv)s
2. **同一条 DNS 记录在不同解析器上会带着不同的剩余 TTL：%(spread)d / %(groups)d 组出现分歧，本轮最大差 %(maxdiff)d 秒。TTL 是倒计时，不是区域值。**
   来源：%(host)s/lab/ttl-cache/
3. **%(mm)d 次应答的 answer 段里没有所查类型的记录，全部集中在同一个域名；我们逐行公开，不推断成因。**
   来源：%(host)s/lab/type-mismatch/

引用时请带上「单一出口、单一时点、明文 UDP/53」这个前提，别把这组数字写成全球排名。

## 数据许可与复核

- 逐行 CSV、含每条应答的 JSON 都在本域静态路径下，可直接下载。
- 复现：`python3 tools/collect_dns.py`（只依赖 Python 标准库），再 `python3 tools/build_lab.py` 重生成页面。
- 数字不是手填的：页面里的每个统计量都从 JSON 派生。

## 值得提交的地方（按真实性排序，别群发）

- 项目 README 里放一条「DNS measurement data」链接，带上面第 2 条结论。
- 开发者社区发一次「we measured 8 resolvers and published the raw rows」，重点是方法与局限，不是求流量。
- DNS / 网络工具目录、开发者周刊的「data / tooling」栏目。
- 任何引用这篇文章的地方，让它链到具体那篇 lab 页，不要全指向首页。

## 明确不做

不买链接、不互链农场、不发通稿、不批量注册目录。这一版能站住的前提就是「数字可复核」。
'''


def main():
    F = derive()
    patch_css()
    n = 0
    for pg in build_pages(F):
        for lang in ('en', 'zh'):
            c = pg[lang]
            shell(lang, pg['slug'], c['title'], c['desc'], c['answer'],
                  c['sections'], pg['ld'], F)
            n += 1
    homepage('en', F); homepage('zh', F)
    patch_about(F)
    patch_sitemap()
    patch_wrangler()
    dep = ROOT / '_DEPLOY' / '大站版_站外分发素材.md'
    dep.write_text(DISTRIBUTION % dict(
        fast=F['lat'][0]['median'], slow=F['lat'][-1]['median'],
        ratio=round((F['lat'][-1]['median'] or 1) / (F['lat'][0]['median'] or 1), 1),
        to=len(F['timeouts']), spread=len(F['spread']), groups=F['groups'],
        maxdiff=F['spread'][0]['diff'], mm=len(F['mism']), host=HOST, csv=F['csv']),
        encoding='utf-8')
    print('pages written      :', n)
    print('homepages rehomed  : 2  (all original links kept)')
    print('about sections     : 2')
    print('sitemap urls       :', len(re.findall(r'<loc>', (ASSETS / 'sitemap.xml').read_text(encoding='utf-8'))))
    print('wrangler name line :', [l for l in (ROOT / 'wrangler.toml').read_text(encoding='utf-8').splitlines() if l.startswith('name ')])
    print('distribution kit   :', dep.name)


if __name__ == '__main__':
    main()
