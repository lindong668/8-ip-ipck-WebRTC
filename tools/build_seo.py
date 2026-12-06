# -*- coding: utf-8 -*-
"""Regenerate the 8 static placeholder shells for the Worker dynamic pages.

Source of truth
---------------
* SEO fields (title / desc / name / lang / ogImage) come from
  ``src/seo.js`` (``DYNAMIC_SEO``). The script reads that file, it never
  hard-codes a title or description.
* The fixed shell chrome (head order, nav, footer, language menu,
  breadcrumb) and the per-page module paragraph are shell data kept in
  this file: they are the same for every regeneration and are not SEO
  fields, so they live here, not in seo.js.

Known shell-only variants (verified v1.70, FIX_LOG_30 §2 — not drift)
----------------------------------------------------------------------
* LD JSON in the shells is the shells' own fixed variant: Organization
  and WebSite ``url`` are the page canonical (not the home page as in
  ``ldFor()``), and Organization carries ``"email":"akk@dds.lxi.be"``.
* og:image / twitter:image are always the fixed default
  ``https://hub.piccalc.com/og.png`` (1200x630); the per-page
  ``seo.ogImage`` is applied live by the ``seoOverride`` in
  ``src/index.js`` and is NOT baked into the shells.
* Attribute escaping follows ``escHtml`` in ``src/index.js`` (``&`` first,
  then ``<``, ``>``, ``"``, ``'``). The only title containing ``&`` is
  ``/network/``.

Usage (from repo root)
----------------------
  python3 tools/build_seo.py
      Regenerate all 8 shells in place (assets/<path>/index.html).
      Only files whose bytes change are rewritten.

  python3 tools/build_seo.py --check
      Compare only, write nothing. Prints OK/DIFF per shell and exits
      non-zero listing every shell that differs by even one byte.
      This is the release gate: a non-empty diff means the shells have
      drifted from seo.js + this template and must be investigated,
      never silently overwritten.

Idempotency
-----------
Running the script twice in a row changes nothing the second time:
the output is a pure function of ``src/seo.js`` plus the fixed data
in this file. Byte format is UTF-8 without BOM, LF line endings,
starting with ``<!doctype html>`` and ending with ``</body></html>`` + LF.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEO_JS = ROOT / 'src' / 'seo.js'
ASSETS = ROOT / 'assets'
BASE = 'https://hub.piccalc.com'
EMAIL = 'akk@dds.lxi.be'
OG_DEFAULT = BASE + '/og.png'

# Per-page module paragraph (shell data, verbatim from the shells).
# The three English /network/* pages share one paragraph.
MODULE = {
    '/dns/': 'Queries are relayed to Cloudflare, Google and Alibaba public DoH endpoints. The worker does not keep a query log.',
    '/network/': 'The IP lookup and WebRTC self-check run on this page. <a href="/network/ip/">Open IP lookup</a> · <a href="/network/webrtc/">Open WebRTC check</a>.',
    '/network/ip/': 'The IP lookup and WebRTC self-check run on this page. <a href="/network/ip/">Open IP lookup</a> · <a href="/network/webrtc/">Open WebRTC check</a>.',
    '/network/webrtc/': 'The IP lookup and WebRTC self-check run on this page. <a href="/network/ip/">Open IP lookup</a> · <a href="/network/webrtc/">Open WebRTC check</a>.',
    '/zh/dns/': '查询由服务端转发到 Cloudflare、Google 与阿里的公共 DoH 端点，Worker 不留存查询日志。',
    '/zh/network/': '这一页是 IP 查询总览：先看连接地址与归属地，再看浏览器有没有把本地地址泄露出去。两个入口都在下面，按需打开。',
    '/zh/network/ip/': '这一页只回答「我的公网 IP 是什么、归属哪里」。想知道浏览器是否通过 WebRTC 暴露了本地地址，去 WebRTC 自查页。',
    '/zh/network/webrtc/': '这一页只检查 WebRTC 是否泄露本地地址。想读连接 IP 与归属地，回 IP 归属查询页；两者查的不是同一件事。',
}

# Per-language fixed chrome. {EN_PATH} / {ZH_PATH} are the two language
# versions of the page path; {BRAND} is the home link for that language.
CHROME = {
    'en': {
        'brand': '/',
        'nav': '<a href="/tools/">Tools</a><a href="/nav/">Directory</a><a href="/network/">IP Lookup</a><a href="/dns/">DNS</a><a href="/lab/">Lab</a>',
        'lang_label': 'English',
        'crumb': '<a href="/">← Home</a>',
        'home_text': 'Home',
        'foot_links': ('<a href="/about/">About</a> ·\n'
                       '<a href="/privacy/">Privacy</a> ·\n'
                       '<a href="/terms/">Terms</a> ·\n'
                       '<a href="/sources/">Sources</a> ·\n'
                       '<a href="/contact/">Contact</a>'),
        'foot_tiny': 'Tools run locally in your browser. <a href="/privacy/">Privacy &amp; cookies</a> · <a href="/data-rights/">Your data rights</a>.',
    },
    'zh-CN': {
        'brand': '/zh/',
        'nav': '<a href="/zh/tools/">在线工具</a><a href="/zh/nav/">导航目录</a><a href="/zh/network/">IP 查询</a><a href="/zh/dns/">域名解析查询</a><a href="/zh/lab/">实测实验室</a>',
        'lang_label': '中文',
        'crumb': '<a href="/zh/">← 返回主页</a>',
        'home_text': '首页',
        'foot_links': ('<a href="/zh/about/">关于</a> ·\n'
                       '<a href="/zh/privacy/">隐私</a> ·\n'
                       '<a href="/zh/terms/">条款</a> ·\n'
                       '<a href="/zh/sources/">数据来源</a> ·\n'
                       '<a href="/zh/contact/">联系</a>'),
        'foot_tiny': '工具运算在浏览器本地完成。<a href="/zh/privacy/">隐私与 Cookie</a> · <a href="/zh/data-rights/">数据权利</a>。',
    },
}


def esc_html(v):
    """Mirror escHtml in src/index.js: & first, then < > " '."""
    return (str(v).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;')
            .replace("'", '&#39;'))


def load_dynamic_seo():
    """Extract the DYNAMIC_SEO object literal from src/seo.js and parse it
    as JSON (the literal uses double-quoted keys/values only)."""
    text = SEO_JS.read_text(encoding='utf-8')
    m = re.search(r'export const DYNAMIC_SEO\s*=\s*\{', text)
    if not m:
        sys.exit('ERROR: DYNAMIC_SEO not found in %s' % SEO_JS)
    i = m.end() - 1  # at the opening brace
    depth = 0
    in_str = False
    esc = False
    j = i
    while j < len(text):
        ch = text[j]
        if in_str:
            if esc:
                esc = False
            elif ch == '\\':
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0:
                    break
        j += 1
    if depth != 0:
        sys.exit('ERROR: unbalanced braces in DYNAMIC_SEO (%s)' % SEO_JS)
    try:
        data = json.loads(text[i:j + 1])
    except json.JSONDecodeError as e:
        sys.exit('ERROR: DYNAMIC_SEO is not valid JSON: %s' % e)
    for path, seo in sorted(data.items()):
        for field in ('title', 'desc', 'name', 'lang', 'ogImage'):
            if field not in seo:
                sys.exit('ERROR: %s is missing field %r in DYNAMIC_SEO' % (path, field))
        if seo['lang'] not in CHROME:
            sys.exit('ERROR: %s has unknown lang %r' % (path, seo['lang']))
        if path not in MODULE:
            sys.exit('ERROR: %s has no module paragraph in MODULE '
                     '(add it before regenerating)' % path)
    if len(data) != 8:
        sys.exit('ERROR: expected 8 dynamic pages in DYNAMIC_SEO, got %d'
                 % len(data))
    return data


def ld_json(path, seo):
    """Shell-variant JSON-LD: Organization/WebSite url = canonical page
    URL, Organization carries the contact email. Mirrors the shells as
    shipped since v1.39 (not ldFor(), which uses the home URL)."""
    canon = BASE + path
    lang = seo['lang']
    home_name = '首页' if lang == 'zh-CN' else 'Home'
    graph = [
        {'@type': 'Organization', '@id': BASE + '/#org', 'name': 'Doviren',
         'url': canon, 'email': EMAIL},
        {'@type': 'WebSite', '@id': BASE + '/#website', 'name': 'Doviren',
         'url': canon, 'inLanguage': lang,
         'publisher': {'@id': BASE + '/#org'}},
        {'@type': 'WebApplication', '@id': canon + '#app', 'name': seo['name'],
         'url': canon, 'description': seo['desc'], 'inLanguage': lang,
         'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any',
         'isPartOf': {'@id': BASE + '/#website'},
         'publisher': {'@id': BASE + '/#org'}},
        {'@type': 'BreadcrumbList', '@id': canon + '#breadcrumb',
         'itemListElement': [
             {'@type': 'ListItem', 'position': 1, 'name': home_name,
              'item': BASE + '/'},
             {'@type': 'ListItem', 'position': 2, 'name': seo['name'],
              'item': canon}]},
    ]
    # Same '<' escaping as ldFor() in src/seo.js.
    return (json.dumps({'@context': 'https://schema.org', '@graph': graph},
                       ensure_ascii=False, separators=(',', ':'))
            .replace('<', '\\u003c'))


def render(path, seo):
    """Render one shell, byte-exact. All slots are filled from seo.js
    (title/desc/name/lang) or the fixed chrome/module data above."""
    canon = BASE + path
    en_path = path[3:] if path.startswith('/zh/') else path
    zh_path = '/zh' + en_path
    chrome = CHROME[seo['lang']]
    title = esc_html(seo['title'])
    desc = esc_html(seo['desc'])
    name = esc_html(seo['name'])
    lines = [
        '<!doctype html>',
        '<html lang="%s">' % seo['lang'],
        '<head>',
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>%s</title>' % title,
        '<meta name="description" content="%s">' % desc,
        '<link rel="canonical" href="%s">' % canon,
        '<link rel="alternate" hreflang="en" href="%s">' % (BASE + en_path),
        '<link rel="alternate" hreflang="zh-CN" href="%s">' % (BASE + zh_path),
        '<link rel="alternate" hreflang="x-default" href="%s">' % (BASE + en_path),
        '<meta name="robots" content="index, follow">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Doviren">',
        '<meta property="og:title" content="%s">' % title,
        '<meta property="og:description" content="%s">' % desc,
        '<meta property="og:url" content="%s">' % canon,
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="icon" href="/favicon.ico" sizes="any">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="stylesheet" href="/assets/hub.css">',
        '<script type="application/ld+json">%s</script>' % ld_json(path, seo),
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % title,
        '<meta name="twitter:description" content="%s">' % desc,
        '<meta name="twitter:image" content="%s">' % OG_DEFAULT,
        '<meta name="twitter:image:width" content="1200">',
        '<meta name="twitter:image:height" content="630">',
        '<meta property="og:image" content="%s">' % OG_DEFAULT,
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="%s">' % title,
        '</head>',
        '<body>',
        '<div class="hubbar"><a class="brand" href="%s">Doviren</a>' % chrome['brand'],
        '<nav class="hubnav">%s</nav>' % chrome['nav'],
        '<details class="lang"><summary>%s ▾</summary><div class="langmenu"><a href="%s" lang="en">English</a><a href="%s" lang="zh-CN">中文</a></div></details></div>' % (
            chrome['lang_label'], en_path, zh_path),
        '<div class="hubcrumb">%s</div>' % chrome['crumb'],
        '<main class="wrap">',
        '<h1>%s</h1>' % name,
        '<div class="module"><p>%s</p></div>' % MODULE[path],
        '</main>',
        '<footer class="hubfoot homecenter"><span>© Doviren · <a href="%s">%s</a></span>' % (
            chrome['brand'], chrome['home_text']),
        '<span>%s</span>' % chrome['foot_links'],
        '<span class="tiny">%s</span></footer>' % chrome['foot_tiny'],
        '</body></html>',
    ]
    return ('\n'.join(lines) + '\n').encode('utf-8')


def shell_path(path):
    return ASSETS / path.strip('/') / 'index.html'


def main():
    check_only = '--check' in sys.argv[1:]
    if any(a.startswith('--') and a != '--check' for a in sys.argv[1:]):
        sys.exit('usage: python3 tools/build_seo.py [--check]')
    data = load_dynamic_seo()
    diffs = []
    written = 0
    for path in sorted(data):
        want = render(path, data[path])
        target = shell_path(path)
        have = target.read_bytes() if target.exists() else None
        if have == want:
            print('OK   %s' % path)
        else:
            diffs.append(str(target.relative_to(ROOT)))
            if check_only:
                print('DIFF %s (%s bytes on disk, %s generated)'
                      % (path, len(have) if have is not None else 'missing',
                         len(want)))
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(want)
                written += 1
                print('WROTE %s (%d bytes)' % (path, len(want)))
    if check_only:
        if diffs:
            print('CHECK FAIL: %d shell(s) differ: %s'
                  % (len(diffs), ', '.join(diffs)))
            sys.exit(1)
        print('CHECK PASS: all 8 shells byte-identical to generated output')
    else:
        print('done: %d shell(s) rewritten, %d unchanged'
              % (written, len(data) - written))


if __name__ == '__main__':
    main()
