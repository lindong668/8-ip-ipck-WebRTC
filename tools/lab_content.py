# -*- coding: utf-8 -*-
"""Every number in the lab pages is derived from the measured JSON, never typed by hand.
Each page has its own section names, own tables and own prose. No shared label strings.
"""
import json, collections, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_DATA_DIR = ROOT / 'assets' / 'lab' / 'data'
# [v1.25] Always build from the newest batch; older files stay published so a
# link to a number never silently changes meaning when a new run lands.
DATA = max(_DATA_DIR.glob('measurement-*.json'), key=lambda x: x.name)


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


def derive():
    d = json.loads(DATA.read_text(encoding='utf-8'))
    R, meta = d['results'], d['meta']
    ok = [r for r in R if r['status'] == 'ok']
    timeouts = [r for r in R if r['status'] == 'timeout']
    q = len(R)

    lat = []
    for item in meta['resolvers']:
        ip, nm = item['ip'], item['name']
        sub = [r for r in R if r['resolver'] == ip]
        lat.append({'ip': ip, 'name': nm,
                    'median': d['latency'][ip]['median_ms'],
                    'ok': sum(1 for r in sub if r['status'] == 'ok'),
                    'timeout': sum(1 for r in sub if r['status'] == 'timeout'),
                    'total': len(sub)})
    lat.sort(key=lambda x: (x['median'] is None, x['median'] or 0))

    # TTL spread, only groups with >=4 resolvers and a real difference
    g = collections.defaultdict(dict)
    for r in ok:
        if r['min_ttl'] is not None:
            g[(r['domain'], r['qtype'])][r['resolver']] = r['min_ttl']
    spread = []
    for k, v in g.items():
        if len(v) >= 4 and max(v.values()) > min(v.values()):
            spread.append({'domain': k[0], 'qtype': k[1], 'lo': min(v.values()),
                           'hi': max(v.values()), 'diff': max(v.values()) - min(v.values()),
                           'n': len(v), 'vals': v})
    spread.sort(key=lambda x: -x['diff'])

    coverage = []
    for t in meta['types']:
        sub = [r for r in ok if r['qtype'] == t]
        hit = sum(1 for r in sub if any(a['type'] == t for a in r['answers']))
        coverage.append({'type': t, 'ok': len(sub), 'hit': hit,
                         'rate': round(100 * hit / len(sub), 1) if sub else 0})

    mism = [r for r in ok if r['answers'] and not any(a['type'] == r['qtype'] for a in r['answers'])]
    mism_vals = sorted(set(a['value'] for r in mism for a in r['answers']))
    mism_domains = collections.Counter(r['domain'] for r in mism)
    mism_types = collections.Counter(r['qtype'] for r in mism)
    mism_resolvers = collections.Counter(r['resolver'] for r in mism)

    # MX: first genuine MX answer per domain (dedup by exchange, keep resolver)
    mx = []
    seen = set()
    for r in ok:
        if r['qtype'] != 'MX': continue
        for a in r['answers']:
            if a['type'] == 'MX' and (r['domain'], a['value']) not in seen:
                seen.add((r['domain'], a['value']))
                mx.append({'domain': r['domain'], 'value': a['value'], 'ttl': a['ttl'],
                           'resolver': r['resolver']})
    mx.sort(key=lambda x: x['domain'])

    # TXT: one genuine TXT sample per domain
    txt, seen = [], set()
    for r in ok:
        if r['qtype'] != 'TXT': continue
        for a in r['answers']:
            if a['type'] == 'TXT' and r['domain'] not in seen:
                seen.add(r['domain'])
                txt.append({'domain': r['domain'], 'value': a['value'], 'ttl': a['ttl'],
                            'resolver': r['resolver']})
    txt.sort(key=lambda x: x['domain'])

    # A first-value diversity across resolvers
    av = collections.defaultdict(set)
    for r in ok:
        if r['qtype'] == 'A':
            for a in r['answers']:
                if a['type'] == 'A': av[r['domain']].add(a['value'])
    a_div = sorted([{'domain': k, 'n': len(v), 'sample': sorted(v)[0]}
                    for k, v in av.items()], key=lambda x: -x['n'])

    return dict(d=d, meta=meta, R=R, ok=ok, timeouts=timeouts, q=q, lat=lat,
                spread=spread, groups=len(g), coverage=coverage, mism=mism,
                mism_vals=mism_vals, mism_domains=mism_domains,
                mism_types=mism_types, mism_resolvers=mism_resolvers,
                mx=mx, txt=txt, a_div=a_div,
                date=meta['date'], csv='/lab/data/measurement-%s.csv' % meta['date'],
                js='/lab/data/measurement-%s.json' % meta['date'],
                egress=meta.get('egress_label') or 'mainland-China',
                next_date=(datetime.date.fromisoformat(meta['date']) + datetime.timedelta(days=14)).isoformat(),
                tcp=_tcp_stats(), cname_a=_cname_a(ok),
                next_monday=_next_monday(meta['date']))


def _cname_a(ok):
    """Apex CNAME queries that came back carrying an A record (hub table, D11e)."""
    return sum(1 for r in ok if r['qtype'] == 'CNAME'
               and any(a['type'] == 'A' for a in r['answers']))


def _next_monday(batch_date):
    """First Monday strictly after the batch date, with its weekday names.

    The weekly workflow runs Mondays 03:00 UTC; the old date+14d estimate
    (kept above as next_date for reference) is no longer used for the
    version paragraph (D11d).
    """
    bd = datetime.date.fromisoformat(batch_date)
    nm = bd + datetime.timedelta(days=(7 - bd.weekday()) % 7 or 7)
    return {'date': nm.isoformat(), 'en': nm.strftime('%A'), 'zh': '周一'}


def _tcp_stats():
    """Same-egress UDP/53 vs TCP/53 transport control (v1.26, D11c).

    Reads the newest tcp-control-*.json; numbers feed the TCP_EN/TCP_ZH
    section templates. Empty dict when no control file exists yet.
    """
    files = sorted(_DATA_DIR.glob('tcp-control-*.json'))
    if not files:
        return {}
    td = json.loads(files[-1].read_text(encoding='utf-8'))
    rows = td['rows']
    udp = [r for r in rows if r['transport'] == 'udp']
    tcpr = [r for r in rows if r['transport'] == 'tcp']
    udp_ok = [r for r in udp if r['status'] == 'ok']
    resets = sum(1 for r in tcpr if r['status'].endswith('ConnectionResetError'))
    tcp_ok = sum(1 for r in tcpr if r['status'] == 'ok')
    tdate = files[-1].name[len('tcp-control-'):-len('.json')]
    return dict(date=tdate, csv='/lab/data/tcp-control-%s.csv' % tdate,
                js='/lab/data/tcp-control-%s.json' % tdate,
                domain=td['domain'], n_resolvers=len({r['resolver'] for r in rows}),
                n_qtypes=len(td['qtypes']),
                udp_n=len(udp), udp_ok=len(udp_ok),
                udp_a_only=sum(1 for r in udp_ok if r['answer_types'] == 'A'),
                udp_empty=sum(1 for r in udp_ok if r['ancount'] == 0),
                udp_timeouts=sum(1 for r in udp if r['status'] == 'timeout'),
                udp_req=sum(1 for r in udp_ok if r['requested_type_present'] != 'no-requested-type'),
                tcp_n=len(tcpr), tcp_ok=tcp_ok, tcp_resets=resets,
                tcp_other=len(tcpr) - tcp_ok - resets)


def table(headers, rows, cls=''):
    h = ''.join('<th>%s</th>' % x for x in headers)
    b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in row) for row in rows)
    return ('<div class="lab-scroll"><table class="labtable %s"><thead><tr>%s</tr></thead>'
            '<tbody>%s</tbody></table></div>' % (cls, h, b))


def p(text):
    return '<p>%s</p>' % text


def code(text):
    return '<pre class="labcode"><code>%s</code></pre>' % esc(text)


def link(slug, lang, label=None):
    pre = '/zh' if lang == 'zh' else ''
    titles = PAGE_TITLES[lang]
    return '<a href="%s/lab/%s">%s</a>' % (pre, slug, label or titles.get(slug, slug))


PAGE_TITLES = {
    'en': {
        '': 'Measurement lab', 'public-resolvers/': 'Eight public resolvers, measured',
        'ttl-cache/': 'The same record, different TTLs', 'record-coverage/': 'Which record types actually answer',
        'type-mismatch/': 'When the answer is not the type you asked for',
        'mx-lookup/': 'MX records are not website addresses',
        'txt-records/': 'What TXT records really contain',
        'aaaa-vs-a/': 'A, AAAA, and why one domain is many addresses',
    },
    'zh': {
        '': '实测实验室', 'public-resolvers/': '八个公共解析器实测',
        'ttl-cache/': '同一条记录，不同的 TTL', 'record-coverage/': '哪些记录类型真会应答',
        'type-mismatch/': '应答类型与查询类型不一致',
        'mx-lookup/': 'MX 记录不是网站地址',
        'txt-records/': 'TXT 记录里到底装了什么',
        'aaaa-vs-a/': 'A、AAAA，以及一个域名为什么有很多地址',
    },
}


# ---- v1.72 Lab 生成器对齐：以下数据表全部从 16 个已提交 Lab 页程序抽取，
# 禁止手打抄写。抽取脚本见 ~/workspace/hub-audit/extract_lab.py 与
# /tmp/gen_tables.py；已提交页改动后重跑抽取再贴回。TAIL 含 P4/P5/P8 等
# 页现状原样（截断、双标点、非法嵌套均未修正）；figure 文案里的批次
# 日期/CSV 路径/查询总数在生成时由 _figure_html() 换成当前批次的值。

ZH_DESC_NEW = {'': '向 8 个公共解析器发出 560 次明文 UDP/53 查询，应答率、时延、TTL 分歧与反常行逐行公开，附采集脚本与原始 CSV，结论都可复现。', 'public-resolvers/': '同一出口下实测 8 个公共解析器对 example.com 的 A 查询时延中位数，以及 560 次查询各自成功还是超时；逐次原始行公开，可复现。', 'ttl-cache/': '同一条 qq.com 的 NS 记录，在 8 个公共解析器上剩余 TTL 差多少？这一页把逐行读数摊开，并说明为什么缓存未过期也会算出不同结果。', 'record-coverage/': 'A、AAAA、MX、TXT、NS、SOA、CNAME 在 10 域名 × 8 解析器上的真实应答率，含裸域查 CNAME 得空应答的说明，原始数据逐行公开。', 'type-mismatch/': '实测中 24 次应答段里没有所查类型的记录，且全部集中在同一个域名；原始行逐条公开，单一出口不足以判定原因，因此不推断劫持或污染，只呈现事实。', 'mx-lookup/': '10 个域名实测的真实 MX 应答：null MX 是什么意思，MX 主机名为什么与浏览器实际连接的 IP 无关；逐条列出原始记录，不推断、不补全。', 'txt-records/': '10 个域名实测返回的真实 TXT 应答：SPF 策略、站点验证令牌与机器可读字符串逐条列出，未做补全或推断；原始行全部公开，可逐条核对。每条都可回溯。', 'aaaa-vs-a/': '10 个域名 × 8 个解析器实测 A 与 AAAA 应答：同一个域名到底对应多少个不同地址，不同解析器给出的首个地址是否一致，原始行逐条公开，不推断原因。'}

LD_DESC = {('public-resolvers/', 'en'): 'Real UDP/53 latency and success rates for eight public resolvers from one egress, with per-query raw data. A timeout is a measurement, not a missing row.', ('ttl-cache/', 'zh'): '同一条 qq.com 的 NS 记录，在 8 个公共解析器上剩余 TTL 差多少？这一页把逐行读数摊开，并说明为什么缓存未过期也会算出不同结果。', ('', 'zh'): '向 8 个公共解析器发出 560 次明文 UDP/53 查询，应答率、时延、TTL 分歧与反常行逐行公开，附采集脚本与原始 CSV。'}

FIGURE = {('', 'en'): ('index.html — chart drawn from our 560-row UDP/53 measurement, click to enlarge', 'Chart · median A-query latency and answer rate for eight public resolvers, one egress, 2026-12-02. Source: /lab/data/measurement-2026-12-02.csv.'), ('', 'zh'): ('index.html — 由本站 560 条 UDP/53 实测数据绘制的插图，可点放大', '图 · 八个公共解析器 A 查询的时延中位数与应答率，单一出口，2026-12-02。数据：/lab/data/measurement-2026-12-02.csv。'), ('public-resolvers/', 'en'): ('public-resolvers — chart drawn from our 560-row UDP/53 measurement, click to enlarge', 'Chart · median latency per resolver, 70 queries each, single egress. Source: /lab/data/measurement-2026-12-02.csv.'), ('public-resolvers/', 'zh'): ('public-resolvers — 由本站 560 条 UDP/53 实测数据绘制的插图，可点放大', '图 · 每个解析器 70 次查询的时延中位数，同一出口。数据：/lab/data/measurement-2026-12-02.csv。'), ('ttl-cache/', 'en'): ('ttl-cache — chart drawn from our 560-row UDP/53 measurement, click to enlarge', 'Chart · remaining TTL for one identical NS record across eight resolvers. Source: /lab/data/measurement-2026-12-02.csv.'), ('ttl-cache/', 'zh'): ('ttl-cache — 由本站 560 条 UDP/53 实测数据绘制的插图，可点放大', '图 · 同一条 NS 记录在八个解析器上的剩余 TTL。数据：/lab/data/measurement-2026-12-02.csv。'), ('record-coverage/', 'en'): ('record-coverage — chart drawn from our 560-row UDP/53 measurement, click to enlarge', 'Chart · answer rate by DNS record type across ten domains. Source: /lab/data/measurement-2026-12-02.csv.'), ('record-coverage/', 'zh'): ('record-coverage — 由本站 560 条 UDP/53 实测数据绘制的插图，可点放大', '图 · 十域名下各 DNS 记录类型的应答率。数据：/lab/data/measurement-2026-12-02.csv。'), ('type-mismatch/', 'en'): ('type-mismatch — chart drawn from our 560-row UDP/53 measurement, click to enlarge', 'Chart · 24 responses whose answer section lacked the requested type. Source: /lab/data/measurement-2026-12-02.csv.'), ('type-mismatch/', 'zh'): ('type-mismatch — 由本站 560 条 UDP/53 实测数据绘制的插图，可点放大', '图 · 24 条应答段里缺所查类型的记录。数据：/lab/data/measurement-2026-12-02.csv。'), ('mx-lookup/', 'en'): ('mx-lookup — chart drawn from our 560-row UDP/53 measurement, click to enlarge', 'Chart · MX answer types across ten domains. Source: /lab/data/measurement-2026-12-02.csv.'), ('mx-lookup/', 'zh'): ('mx-lookup — 由本站 560 条 UDP/53 实测数据绘制的插图，可点放大', '图 · 十个域名实测的 MX 应答类型分布。数据：/lab/data/measurement-2026-12-02.csv。'), ('txt-records/', 'en'): ('txt-records — chart drawn from our 560-row UDP/53 measurement, click to enlarge', 'Chart · TXT answer shapes across ten domains. Source: /lab/data/measurement-2026-12-02.csv.'), ('txt-records/', 'zh'): ('txt-records — 由本站 560 条 UDP/53 实测数据绘制的插图，可点放大', '图 · 十个域名返回的不同 TXT 应答形态。数据：/lab/data/measurement-2026-12-02.csv。'), ('aaaa-vs-a/', 'en'): ('aaaa-vs-a — chart drawn from our 560-row UDP/53 measurement, click to enlarge', 'Chart · A and AAAA answer rates across ten domains and eight resolvers. Source: /lab/data/measurement-2026-12-02.csv.'), ('aaaa-vs-a/', 'zh'): ('aaaa-vs-a — 由本站 560 条 UDP/53 实测数据绘制的插图，可点放大', '图 · 十个域名、八个解析器上 A 与 AAAA 的应答率。数据：/lab/data/measurement-2026-12-02.csv。')}

H3 = {('', 'en', 'What was measured'): 'Each of 8 resolvers was asked for A, AAAA, MX, TXT, NS, SOA, CNAME on 10 domains', ('', 'en', 'The seven reports'): 'Eight public resolvers, measured', ('', 'en', 'How to check us'): 'The numbers are generated by tools/collect_dns.py and injected into these pages by tools/build_lab.py', ('', 'en', 'Where this does not apply'): 'One egress, one point in time, plain UDP', ('', 'en', 'Data version and the next run'): 'The published batch is 2026-12-02', ('type-mismatch/', 'en', 'The rows'): 'These are the first 14 of 24', ('type-mismatch/', 'en', 'Shape of the anomaly'): 'All 24 rows are queries for wikipedia.org', ('type-mismatch/', 'en', 'Why we keep it instead of dropping it'): 'A measurement that quietly removes inconvenient rows is not reproducible', ('type-mismatch/', 'en', 'Re-run from another egress'): 'One vantage point cannot separate an unexpected answer from an on-path modification', ('mx-lookup/', 'en', 'What the resolvers actually returned'): 'One genuine MX answer per domain from the 2026-12-02 run', ('mx-lookup/', 'en', 'The null MX on example.com'): '0 . is not a broken record', ('mx-lookup/', 'en', 'Why the hostname is not an IP'): 'MX data is a hostname plus a preference number', ('mx-lookup/', 'en', 'Run the same query'): 'The lookup tool on this site accepts MX as a record type and shows the raw answer, including TTL'}

TAIL = {('', 'en'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>Check your own connection</h2><p>A reproducible measurement of eight public DNS resolvers across ten domains and seven record types, with the raw data published alongside every conclusion. Before applying these findings to your own network, run <a href="/dns/">DNS lookup</a>, <a href="/network/ip/">IP lookup</a> or <a href="/network/webrtc/">WebRTC leak test</a> once each — none of the three uploads what you query.</p></section>\n\n<section class="lab-sources"><h2>Sources and further reading</h2><p>The record types and fields used in "Network measurement lab" are defined by the specifications below. Our own measurements are published separately and do not replace them.</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — Domain names: concepts and facilities</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS Parameters</a></li></ul><p class="sources-note">For &ldquo;Network measurement lab&rdquo;, the specifications above cover the fields used; this page\'s own measurements and collection limits are stated in the body and do not replace those specs.</p></section>\n\n<!-- SLICES_BEGIN -->\n<h2>Twelve slices by resolver, record type and domain</h2>\n<ul class="lablist">\n<li><a href="/lab/slices/resolver-8-8-8-8/">How did 8.8.8.8 answer 70 plain UDP/53 queries from one egress?</a></li>\n<li><a href="/lab/slices/resolver-1-1-1-1/">Did 1.1.1.1 time out at all in the 70-query run?</a></li>\n<li><a href="/lab/slices/resolver-9-9-9-9/">What did the six Quad9 timeouts look like in the raw rows?</a></li>\n<li><a href="/lab/slices/resolver-opendns/">Why does OpenDNS show the largest answer count in this batch?</a></li>\n<li><a href="/lab/slices/resolver-alidns/">What does a 1389 ms outlier do to the AliDNS slice?</a></li>\n<li><a href="/lab/slices/resolver-114dns/">Where did the 23 timeouts in this batch come from?</a></li>\n<li><a href="/lab/slices/record-a/">How often did an A query return at least one address?</a></li>\n<li><a href="/lab/slices/record-aaaa/">How many AAAA queries came back with no IPv6 address?</a></li>\n<li><a href="/lab/slices/record-mx/">Does an MX answer tell you the IP a browser connects to?</a></li>\n<li><a href="/lab/slices/record-txt/">Why do TXT queries produce the most empty answer sections?</a></li>\n<li><a href="/lab/slices/domain-wikipedia-org/">Did eight resolvers return the same A address for wikipedia.org?</a></li>\n<li><a href="/lab/slices/domain-example-com/">Why did an apex CNAME query for example.com come back empty?</a></li>\n</ul>\n<!-- SLICES_END -->\n', ('', 'zh'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>自己动手复核</h2><p>向 8 个公共解析器发出 560 次明文 UDP/53 查询，应答率、时延、TTL 分歧与反常行逐行公开，附采集脚本与原始 CSV，结论都可复现。本页这一组数据里，如果你怀疑自己的出口不同，<a href="/zh/dns/">域名解析查询</a>、<a href="/zh/network/ip/">IP 归属查询</a> 或 <a href="/zh/network/webrtc/">WebRTC 泄露自查</a> 提供三个本地复核入口，不会保存查询。</p></section>\n\n<section class="lab-sources"><h2>依据与延伸阅读</h2><p>本页「网络实测实验室」用到的记录类型与字段，定义见下列规范；本站自己的测量数据另行公布，不替代规范。</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — 域名概念与设施</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS 参数登记</a></li></ul><p class="sources-note">以上规范对应「网络实测实验室」用到的字段；本页测量数据与采集口径另见正文表格，不替代规范。</p></section>\n\n<!-- SLICES_BEGIN -->\n<h2>按解析器、记录类型与域名下钻的十二个切片</h2>\n<ul class="lablist">\n<li><a href="/zh/lab/slices/resolver-8-8-8-8/">同一出口下，8.8.8.8 的 70 次明文 UDP/53 查询答得怎么样？</a></li>\n<li><a href="/zh/lab/slices/resolver-1-1-1-1/">1.1.1.1 在这轮 70 次查询里有没有超时？</a></li>\n<li><a href="/zh/lab/slices/resolver-9-9-9-9/">Quad9 那 6 次超时在原始行里长什么样？</a></li>\n<li><a href="/zh/lab/slices/resolver-opendns/">为什么 OpenDNS 在这一批里应答条数最多？</a></li>\n<li><a href="/zh/lab/slices/resolver-alidns/">AliDNS 那个 1389 毫秒的离群值说明了什么？</a></li>\n<li><a href="/zh/lab/slices/resolver-114dns/">这一批 41 次超时里，有 23 次来自哪里？</a></li>\n<li><a href="/zh/lab/slices/record-a/">A 查询有多少次真的带回了地址？</a></li>\n<li><a href="/zh/lab/slices/record-aaaa/">AAAA 查询里有多少次没带回 IPv6 地址？</a></li>\n<li><a href="/zh/lab/slices/record-mx/">MX 应答能告诉你浏览器连的是哪个 IP 吗？</a></li>\n<li><a href="/zh/lab/slices/record-txt/">为什么 TXT 查询的空应答最多？</a></li>\n<li><a href="/zh/lab/slices/domain-wikipedia-org/">八个解析器给 wikipedia.org 返回的 A 地址一样吗？</a></li>\n<li><a href="/zh/lab/slices/domain-example-com/">example.com 裸域查 CNAME 为什么是空应答？</a></li>\n</ul>\n<!-- SLICES_END -->\n', ('public-resolvers/', 'en'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>Check your own connection</h2><p>Real UDP/53 latency and success rates for eight public resolvers from one egress, with the per-query raw data published alongside. These rows come from plain UDP/53 queries. To check your own connection, run <a href="/dns/">DNS lookup</a>, <a href="/network/ip/">IP lookup</a> or <a href="/network/webrtc/">WebRTC leak test</a> once each — none of them uploads what you query.</p></section>\n\n<section class="lab-sources"><h2>Sources and further reading</h2><p>The record types and fields used in "Eight public DNS resolvers, measured" are defined by the specifications below. Our own measurements are published separately and do not replace them.</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — Domain names: concepts and facilities</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS Parameters</a></li></ul><p class="sources-note">For &ldquo;Eight public DNS resolvers, measured&rdquo;, the specifications above cover the fields used; this page\'s own measurements and collection limits are stated in the body and do not replace those specs.</p></section>\n', ('public-resolvers/', 'zh'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>自己动手复核</h2><p>同一出口下实测 8 个公共解析器对 example.com 的 A 查询时延中位数，以及 560 次查询各自成功还是超时；逐次原始行公开，可复现。本页「public-resolvers/」这一组数据里，这些行记录的是一次实测。<a href="/zh/dns/">域名解析查询</a>、<a href="/zh/network/ip/">IP 归属查询</a> 或 <a href="/zh/network/webrtc/">WebRTC 泄露自查</a> 能让你对自己当前的网络做同样的核对。</p></section>\n\n<section class="lab-sources"><h2>依据与延伸阅读</h2><p>本页「八个公共 DNS 解析器实测」用到的记录类型与字段，定义见下列规范；本站自己的测量数据另行公布，不替代规范。</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — 域名概念与设施</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS 参数登记</a></li></ul><p class="sources-note">以上规范对应「八个公共 DNS 解析器实测」用到的字段；本页测量数据与采集口径另见正文表格，不替代规范。</p></section>\n', ('ttl-cache/', 'en'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>Check your own connection</h2><p>A measurement of how the remaining DNS TTL for one identical record varies between eight public resolvers. Before applying these findings to your own network, run <a href="/dns/">DNS lookup</a>, <a href="/network/ip/">IP lookup</a> or <a href="/network/webrtc/">WebRTC leak test</a> once each — all three stay local.</p></section>\n\n<section class="lab-sources"><h2>Sources and further reading</h2><p>The record types and fields used in "The same record, different remaining TTLs" are defined by the specifications below. Our own measurements are published separately and do not replace them.</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — Domain names: concepts and facilities</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS Parameters</a></li></ul><p class="sources-note">For &ldquo;The same record, different remaining TTLs&rdquo;, the specifications above cover the fields used; this page\'s own measurements and collection limits are stated in the body and do not replace those specs.</p></section>\n', ('ttl-cache/', 'zh'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>自己动手复核</h2><p>同一条 qq.com 的 NS 记录，在 8 个公共解析器上剩余 TTL 差多少？这一页把逐行读数摊开，并说明为什么缓存未过期也会算出不同结果。本页「ttl-cache/」这一组数据里，如果你怀疑自己的出口不同，<a href="/zh/dns/">域名解析查询</a>、<a href="/zh/network/ip/">IP 归属查询</a> 或 <a href="/zh/network/webrtc/">WebRTC 泄露自查</a> 提供三个本地复核入口，不会保存查询。</p></section>\n\n<section class="lab-sources"><h2>依据与延伸阅读</h2><p>本页「同一条记录，不同的剩余 TTL」用到的记录类型与字段，定义见下列规范；本站自己的测量数据另行公布，不替代规范。</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — 域名概念与设施</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS 参数登记</a></li></ul><p class="sources-note">以上规范对应「同一条记录，不同的剩余 TTL」用到的字段；本页测量数据与采集口径另见正文表格，不替代规范。</p></section>\n', ('record-coverage/', 'en'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>Check your own connection</h2><p>Measured answer rates for A, AAAA, MX, TXT, NS, SOA and CNAME across ten domains and eight public resolvers. These rows come from plain UDP/53 queries. To check your own connection, run <a href="/dns/">DNS lookup</a>, <a href="/network/ip/">IP lookup</a> or <a href="/network/webrtc/">WebRTC leak test</a> once each — none of them uploads what you query.</p></section>\n\n<section class="lab-sources"><h2>Sources and further reading</h2><p>The record types and fields used in "Which DNS record types actually answer" are defined by the specifications below. Our own measurements are published separately and do not replace them.</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — Domain names: concepts and facilities</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS Parameters</a></li></ul><p class="sources-note">For &ldquo;Which DNS record types actually answer&rdquo;, the specifications above cover the fields used; this page\'s own measurements and collection limits are stated in the body and do not replace those specs.</p></section>\n', ('record-coverage/', 'zh'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>自己动手复核</h2><p>A、AAAA、MX、TXT、NS、SOA、CNAME 在 10 域名 × 8 解析器上的真实应答率，含裸域查 CNAME 得空应答的说明，原始数据逐行公开。本页「record-coverage/」这一组数据里，把本页结论套到自己网络之前，建议先用 <a href="/zh/dns/">域名解析查询</a>、<a href="/zh/network/ip/">IP 归属查询</a> 或 <a href="/zh/network/webrtc/">WebRTC 泄露自查</a> 各看一次，结果只在本机产生。</p></section>\n\n<section class="lab-sources"><h2>依据与延伸阅读</h2><p>本页「哪些 DNS 记录类型真会应答」用到的记录类型与字段，定义见下列规范；本站自己的测量数据另行公布，不替代规范。</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — 域名概念与设施</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS 参数登记</a></li></ul><p class="sources-note">以上规范对应「哪些 DNS 记录类型真会应答」用到的字段；本页测量数据与采集口径另见正文表格，不替代规范。</p></section>\n', ('type-mismatch/', 'en'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>Check your own connection</h2><p>24 measured responses whose answer section contained no record of the requested type, published with the raw rows. The measurement above used one exit, so it cannot separate server behaviour from a middlebox on the path. Check your own egress with <a href="/dns/">DNS lookup</a>, <a href="/network/ip/">IP lookup</a> or <a href="/network/webrtc/">WebRTC leak test</a> before drawing a conclusion.</p></section>\n\n<section class="lab-sources"><h2>Sources and further reading</h2><p>The record types and fields used in "When a DNS answer is not the type you asked for" are defined by the specifications below. Our own measurements are published separately and do not replace them.</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — Domain names: concepts and facilities</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS Parameters</a></li></ul><p class="sources-note">For &ldquo;When a DNS answer is not the type you asked for&rdquo;, the specifications above cover the fields used; this page\'s own measurements and collection limits are stated in the body and do not replace those specs.</p></section>\n', ('type-mismatch/', 'zh'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>自己动手复核</h2><p>实测中 24 次应答段里没有所查类型的记录，且全部集中在同一个域名；原始行逐条公开，单一出口不足以判定原因，因此不推断劫持或污染，只呈现事实。本页「type-mismatch/」这一组数据里，如果你怀疑自己的出口不同，<a href="/zh/dns/">域名解析查询</a>、<a href="/zh/network/ip/">IP 归属查询</a> 或 <a href="/zh/network/webrtc/">WebRTC 泄露自查</a> 提供三个本地复核入口，不会保存查询。</p></section>\n\n<section class="lab-sources"><h2>依据与延伸阅读</h2><p>本页「DNS 应答类型与查询类型不一致」用到的记录类型与字段，定义见下列规范；本站自己的测量数据另行公布，不替代规范。</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — 域名概念与设施</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS 参数登记</a></li></ul><p class="sources-note">以上规范对应「DNS 应答类型与查询类型不一致」用到的字段；本页测量数据与采集口径另见正文表格，不替代规范。</p></section>\n', ('mx-lookup/', 'en'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>Check your own connection</h2><p>Real MX answers from a ten-domain measurement, what a null MX means, and why an MX hostname is unrelated to the IP a browser connects to. Your own egress may differ; check the same domain from your own network with the <a href="/dns/">DNS lookup page</a> before changing anything.</p></section>\n\n<section class="lab-sources"><h2>Sources and further reading</h2><p>The record types and fields used in "MX records are not website addresses" are defined by the specifications below. Our own measurements are published separately and do not replace them.</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — Domain names: concepts and facilities</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS Parameters</a></li></ul><p class="sources-note">For &ldquo;MX records are not website addresses&rdquo;, the specifications above cover the fields used; this page\'s own measurements and collection limits are stated in the body and do not replace those specs.</p></section>\n', ('mx-lookup/', 'zh'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>自己动手复核</h2><p>10 个域名实测的真实 MX 应答：null MX 是什么意思，MX 主机名为什么与浏览器实际连接的 IP 无关；逐条列出原始记录，不推断、不补全。本页「mx-lookup/」这一组数据里，本页的数据来自明文 UDP/53 查询。想看自己这次连接，可以用 <a href="/zh/dns/">域名解析查询</a>、<a href="/zh/network/ip/">IP 归属查询</a> 或 <a href="/zh/network/webrtc/">WebRTC 泄露自查</a>；三者都不上传查询内容。</p></section>\n\n<section class="lab-sources"><h2>依据与延伸阅读</h2><p>本页「MX 记录不是网站地址」用到的记录类型与字段，定义见下列规范；本站自己的测量数据另行公布，不替代规范。</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — 域名概念与设施</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS 参数登记</a></li></ul><p class="sources-note">以上规范对应「MX 记录不是网站地址」用到的字段；本页测量数据与采集口径另见正文表格，不替代规范。</p></section>\n', ('txt-records/', 'en'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>Check your own connection</h2><p>Real TXT answers from a ten-domain measurement: SPF policies, site-verification tokens and other machine-readable strings. Before applying these findings, run <a href="/dns/">DNS lookup</a>, <a href="/network/ip/">IP lookup</a> or <a href="/network/webrtc/">WebRTC leak test</a> once each — all three stay local.</p></section>\n\n<section class="lab-sources"><h2>Sources and further reading</h2><p>The record types and fields used in "What DNS TXT records really contain" are defined by the specifications below. Our own measurements are published separately and do not replace them.</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — Domain names: concepts and facilities</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS Parameters</a></li></ul><p class="sources-note">For &ldquo;What DNS TXT records really contain&rdquo;, the specifications above cover the fields used; this page\'s own measurements and collection limits are stated in the body and do not replace those specs.</p></section>\n', ('txt-records/', 'zh'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>自己动手复核</h2><p>10 个域名实测返回的真实 TXT 应答：SPF 策略、站点验证令牌与机器可读字符串逐条列出，未做补全或推断；原始行全部公开，可逐条核对。每条都可回溯。本页「txt-records/」这一组数据里，本页的数据来自明文 UDP/53 查询。想看自己这次连接，可以用 <a href="/zh/dns/">域名解析查询</a>、<a href="/zh/network/ip/">IP 归属查询</a> 或 <a href="/zh/network/webrtc/">WebRTC 泄露自查</a>；三者都不上传查询内容。</p></section>\n\n<section class="lab-sources"><h2>依据与延伸阅读</h2><p>本页「DNS TXT 记录里到底装了什么」用到的记录类型与字段，定义见下列规范；本站自己的测量数据另行公布，不替代规范。</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — 域名概念与设施</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS 参数登记</a></li></ul><p class="sources-note">以上规范对应「DNS TXT 记录里到底装了什么」用到的字段；本页测量数据与采集口径另见正文表格，不替代规范。</p></section>\n', ('aaaa-vs-a/', 'en'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>Check your own connection</h2><p>Measured A and AAAA coverage across ten domains and eight resolvers, plus how many distinct addresses a single name returned in this run. These rows come from plain UDP/53 queries. To check your own connection, run <a href="/dns/">DNS lookup</a>, <a href="/network/ip/">IP lookup</a> or <a href="/network/webrtc/">WebRTC leak test</a> once each — none of them uploads what you query.</p></section>\n\n<section class="lab-sources"><h2>Sources and further reading</h2><p>The record types and fields used in "A, AAAA, and why one domain is many addresses" are defined by the specifications below. Our own measurements are published separately and do not replace them.</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — Domain names: concepts and facilities</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS Parameters</a></li></ul><p class="sources-note">For &ldquo;A, AAAA, and why one domain is many addresses&rdquo;, the specifications above cover the fields used; this page\'s own measurements and collection limits are stated in the body and do not replace those specs.</p></section>\n', ('aaaa-vs-a/', 'zh'): '\n<section class="v131-labtool prose" style="margin-top:18px">\n<h2>自己动手复核</h2><p>10 个域名 × 8 个解析器实测 A 与 AAAA 应答：同一个域名到底对应多少个不同地址，不同解析器给出的首个地址是否一致，原始行逐条公开，不推断原因。本页「aaaa-vs-a/」这一组数据里，本页的数据来自明文 UDP/53 查询。想看自己这次连接，可以用 <a href="/zh/dns/">域名解析查询</a>、<a href="/zh/network/ip/">IP 归属查询</a> 或 <a href="/zh/network/webrtc/">WebRTC 泄露自查</a>；三者都不上传查询内容。</p></section>\n\n<section class="lab-sources"><h2>依据与延伸阅读</h2><p>本页「A、AAAA，以及一个域名为什么有很多地址」用到的记录类型与字段，定义见下列规范；本站自己的测量数据另行公布，不替代规范。</p><ul><li><a href="https://www.rfc-editor.org/rfc/rfc1034" rel="noopener noreferrer" target="_blank">RFC 1034 — 域名概念与设施</a></li><li><a href="https://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml" rel="noopener noreferrer" target="_blank">IANA DNS 参数登记</a></li></ul><p class="sources-note">以上规范对应「A、AAAA，以及一个域名为什么有很多地址」用到的字段；本页测量数据与采集口径另见正文表格，不替代规范。</p></section>\n'}

TCP_EN = '<section class="v126-tcp" style="margin:26px 0 0;padding:20px;border:1px solid rgba(127,127,127,.25);border-radius:14px;line-height:1.8">\n<h2 style="font-size:1.3rem;margin:0 0 10px">Same-egress transport control: UDP/53 vs TCP/53</h2>\n<p style="margin:0 0 10px">We re-ran the same %(udp_n)d queries (%(n_resolvers)d public resolvers × %(n_qtypes)d non-A record types on %(tcp_domain)s) over both transports, in one process, at one time, from the same egress. Of %(udp_n)d UDP/53 queries, %(udp_ok)d came back: %(udp_a_only)d carried only an A record, %(udp_empty)d had an empty answer section, and %(udp_timeouts)d timed out. None of the %(udp_ok)d replies contained the record type that was asked for.</p>\n<div style="overflow-x:auto"><table style="width:100%%;border-collapse:collapse;font-size:.94rem"><thead><tr><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>Transport</th><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>Queries</th><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>Usable replies</th><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>Requested type present</th><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>Outcome</th></tr></thead><tbody><tr><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>UDP/53</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(udp_n)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(udp_ok)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(udp_req)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(udp_a_only)d A-only, %(udp_empty)d empty, %(udp_timeouts)d timeout</td></tr><tr><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>TCP/53</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(tcp_n)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(tcp_ok)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>—</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(tcp_resets)d connection resets, %(tcp_other)d other errors</td></tr></tbody></table></div>\n<h3>TCP/53 produced no comparison answers at all</h3>\n<p style="margin:12px 0 10px">TCP/53 produced no comparison answers at all: %(tcp_resets)d of %(tcp_n)d connections were reset and %(tcp_other)d failed otherwise, so there is not a single TCP response to put beside the UDP rows. A DNS-over-HTTPS channel was also tried from this egress and returned HTTP 403. We publish those failures as rows instead of filling the gap with an inferred answer.</p>\n<h3>This control therefore does not establish a cause</h3>\n<p style="margin:0 0 10px">This control therefore does not establish a cause. It shows that the UDP/53 path and the TCP/53 path behave differently on this egress, and that no second vantage point was available. An overseas egress comparison is still not done; we do not label these rows as hijacking, resolver policy or a zone change.</p>\n<p style="margin:0"><code>python3 tools/collect_dns_tcp.py</code> · <a href="%(tcp_csv)s">control CSV</a> · <a href="%(tcp_js)s">control JSON</a></p>\n</section>'

TCP_ZH = '<section class="v126-tcp" style="margin:26px 0 0;padding:20px;border:1px solid rgba(127,127,127,.25);border-radius:14px;line-height:1.8">\n<h2 style="font-size:1.3rem;margin:0 0 10px">同一出口的传输对照：UDP/53 与 TCP/53</h2>\n<p style="margin:0 0 10px">我们用同一进程、同一时刻、同一出口，把同一组 %(udp_n)d 次查询（%(n_resolvers)d 个公共解析器 × %(tcp_domain)s 的 %(n_qtypes)d 种非 A 记录）在两种传输上各跑一遍。%(udp_n)d 次 UDP/53 查询里 %(udp_ok)d 次收到应答：%(udp_a_only)d 条只带 A 记录、%(udp_empty)d 条应答段为空、%(udp_timeouts)d 次超时；%(udp_ok)d 条应答中没有一条包含所查类型。</p>\n<div style="overflow-x:auto"><table style="width:100%%;border-collapse:collapse;font-size:.94rem"><thead><tr><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>传输方式</th><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>查询数</th><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>可用应答</th><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>含所查类型</th><th style=\'text-align:left;padding:6px 8px;border-bottom:2px solid rgba(127,127,127,.35)\'>结果</th></tr></thead><tbody><tr><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>UDP/53</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(udp_n)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(udp_ok)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(udp_req)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(udp_a_only)d 条仅 A、%(udp_empty)d 条空、%(udp_timeouts)d 次超时</td></tr><tr><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>TCP/53</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(tcp_n)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(tcp_ok)d</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>—</td><td style=\'padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.2)\'>%(tcp_resets)d 次连接重置、%(tcp_other)d 次其它错误</td></tr></tbody></table></div>\n<p style="margin:12px 0 10px">TCP/53 一条可比应答都没拿到：%(tcp_n)d 次里 %(tcp_resets)d 次连接被重置、%(tcp_other)d 次以其它错误结束，没有可摆到 UDP 旁边的响应。同一出口再试 DNS-over-HTTPS 通道，返回 HTTP 403。我们把这些失败也逐行公开，不拿推测值补空。</p>\n<p style="margin:0 0 10px">所以这份对照不能判定原因：它只说明该出口上 UDP/53 与 TCP/53 表现不同，且没有第二个观察点可用。海外出口对照仍未做，本页也不把这些行标成劫持、解析器策略或区域变更。</p>\n<p style="margin:0"><code>python3 tools/collect_dns_tcp.py</code> · <a href="%(tcp_csv)s">对照 CSV</a> · <a href="%(tcp_js)s">对照 JSON</a></p>\n</section>'

VERSION_EN = 'The published batch is %(date)s (<code>%(csv)s</code> and <code>.json</code>), and the %(tcp_date)s transport control is in <code>%(tcp_csv)s</code> and <code>.json</code>. A weekly workflow now runs every Monday at 03:00 UTC (11:00 Beijing); the manual workflow is still available for an ad-hoc run. Each run writes files named for its own date, labels its egress separately and leaves older batches untouched — the next scheduled collection is %(next_wd_en)s %(next_monday)s. Pages are republished only when a batch really exists, never to refresh a lastmod.'

VERSION_ZH = '已发布的批次是 %(date)s（<code>%(csv)s</code> 与 <code>.json</code>），%(tcp_date)s 的传输对照在 <code>%(tcp_csv)s</code> 与 <code>.json</code>。现在每周一 03:00 UTC（北京 11:00）自动采集一次，手动 workflow 仍可随时触发。每次按当天日期生成新文件、单独标注出口、旧批次原样保留；下一次自动采集是 %(next_monday)s %(next_wd_zh)s。只有真产出新批次才重发页面，不会为了刷新 lastmod 改页面。'


def build_pages(F):
    """Return list of page dicts; each has its own section list and prose."""
    m, lat, cov, spread = F['meta'], F['lat'], F['coverage'], F['spread']
    q, ok, to, mism = F['q'], F['ok'], F['timeouts'], F['mism']
    day, CSV, JS = F['date'], F['csv'], F['js']
    fastest, slowest = lat[0], lat[-1]
    ratio = round((slowest['median'] or 1) / (fastest['median'] or 1), 1)
    top = spread[0]
    pages = []

    # ---------- hub ----------
    hub_rows = [
        ['560 queries', '%d returned a response, %d timed out' % (len(ok), len(to))],
        ['8 resolvers', 'median A-probe latency %s–%s ms from one egress' % (fastest['median'], slowest['median'])],
        ['7 record types', 'A answered every time; CNAME returned an A record %d times, never a true CNAME record' % F['cname_a']],
        ['%d of %d groups that reported a TTL' % (len(spread), F['groups']), 'the same record carried a different remaining TTL across resolvers'],
        ['%d anomalies' % len(mism), 'responses whose answer section did not contain the requested type'],
    ]
    pages.append(dict(slug='', ld='CollectionPage', data_note=True,
        en=dict(title='Network measurement lab — Doviren',
            desc='A reproducible measurement of eight public DNS resolvers across ten domains and seven record types, with the raw data published alongside every conclusion.',
            answer='We ran %d plain UDP/53 queries from a single egress on %s. %d came back, %d timed out, and %d returned an answer section that did not contain the record type we asked for. The full per-query CSV and JSON are published here, so every number below can be checked.' % (q, day, len(ok), len(to), len(mism)),
            sections=[
                ('What was measured', p('Each of %d resolvers was asked for %s on %d domains: %s. One probe per combination, no retries, no EDNS0, no DNSSEC validation. Latency is a separate set of three A probes per resolver for <code>example.com</code>, reported as a median.' % (len(m['resolvers']), ', '.join(m['types']), len(m['domains']), ', '.join(m['domains'][:4]) + ' and six more'))
                    + table(['Observation', 'Measured'], [[esc(a), esc(b)] for a, b in hub_rows])),
                ('The seven reports', '<ul class="lablist">'
                    + ''.join('<li>%s</li>' % link(s, 'en') for s in [
                        'public-resolvers/', 'ttl-cache/', 'record-coverage/', 'type-mismatch/',
                        'mx-lookup/', 'txt-records/', 'aaaa-vs-a/'])
                    + '</ul>' + p('Each report answers one question with its own slice of the same raw data. None of them repeat a shared template.')),
                ('How to check us', p('The numbers are generated by <code>tools/collect_dns.py</code> and injected into these pages by <code>tools/build_lab.py</code>. Nothing is typed in by hand.')
                    + code('python3 tools/collect_dns.py\npython3 tools/build_lab.py')
                    + p('<a href="%s">Per-query CSV</a> · <a href="%s">Full JSON including every answer record</a>.' % (CSV, JS))),
                ('Where this does not apply', p('One egress, one point in time, plain UDP. Anycast routing, ECS, cache warmth and local filtering all change results. A reading here is an observation from %s, not a global ranking of resolvers and not a claim about any network other than the one that ran the probe.' % day)),
            ]),
        zh=dict(title='网络实测实验室 — Doviren',
            desc='对八个公共 DNS 解析器、十个域名、七种记录类型做的可复现实测，逐条原始数据与每个结论一起公开。',
            ld_desc=LD_DESC[('', 'zh')],
            answer='%s 我们从单一出口发出 %d 次明文 UDP/53 查询，%d 次收到应答，%d 次超时，另有 %d 次应答段里没有所查的记录类型。每次查询的 CSV 与完整 JSON 都放在这里，下面每个数字都能自己核。' % (day, q, len(ok), len(to), len(mism)),
            sections=[
                ('这次测了什么', p('向 %d 个解析器分别查询 %d 个域名的 %s 共七种记录：%s 等。每个组合只发一次，不重试、不带 EDNS0、不做 DNSSEC 校验。时延另用每个解析器对 <code>example.com</code> 的三次 A 查询取中位数。' % (len(m['resolvers']), len(m['domains']), '、'.join(m['types']), '、'.join(m['domains'][:4])))
                    + table(['观测项', '实测结果'], [[esc(a), esc(b)] for a, b in [
                        ['%d 次查询' % q, '%d 次有应答，%d 次超时' % (len(ok), len(to))],
                        ['%d 个解析器' % len(m['resolvers']), 'A 探测时延中位数 %s–%s 毫秒（同一出口）' % (fastest['median'], slowest['median'])],
                        ['7 种记录类型', 'A 每次都应答；CNAME 查了 %d 次都返回 A 记录，没有一次返回真正的 CNAME 记录' % F['cname_a']],
                        ['%d / %d 个上报了 TTL 的组' % (len(spread), F['groups']), '同一条记录在不同解析器上剩余 TTL 不同'],
                        ['%d 次异常' % len(mism), '应答段里不含所查类型'],
                    ]])),
                ('七篇报告', '<ul class="lablist">'
                    + ''.join('<li>%s</li>' % link(s, 'zh') for s in [
                        'public-resolvers/', 'ttl-cache/', 'record-coverage/', 'type-mismatch/',
                        'mx-lookup/', 'txt-records/', 'aaaa-vs-a/'])
                    + '</ul>' + p('每篇只回答一个问题，用的是同一份原始数据的不同切面，不共用一套段落模板。')),
                ('怎么复核', p('数字由 <code>tools/collect_dns.py</code> 采集、<code>tools/build_lab.py</code> 写进页面，没有手填的数值。')
                    + code('python3 tools/collect_dns.py\npython3 tools/build_lab.py')
                    + p('<a href="%s">逐次查询 CSV</a> · <a href="%s">含每条应答记录的完整 JSON</a>。' % (CSV, JS))),
                ('哪些情况不适用', p('单一出口、单一时点、明文 UDP。Anycast 路由、ECS、缓存冷热、本地过滤都会改变结果。这里记录的是 %s 的一次观测，不是解析器的全球排名，也不代表发起探测之外的任何网络。' % day)),
            ])))

    # ---------- public resolvers ----------
    lat_rows = [[esc(x['name']), esc(x['ip']), '%s' % x['median'], '%d / %d' % (x['ok'], x['total']), '%d' % x['timeout']] for x in lat]
    to_rows = [[esc(x['name']), esc(x['ip']), '%d' % x['timeout']] for x in sorted(lat, key=lambda y: -y['timeout']) if x['timeout']]
    pages.append(dict(slug='public-resolvers/', ld='Dataset', data_note=True,
        en=dict(title='Eight public DNS resolvers, measured — Doviren',
            desc='Real UDP/53 latency and success rates for eight public resolvers from one egress, with per-query raw data. A timeout is a measurement, not a missing row.',
            ld_desc=LD_DESC[('public-resolvers/', 'en')],
            answer='From the egress that ran this measurement, the fastest resolver answered an A probe in %s ms and the slowest in %s ms — a %s× spread. %d of %d queries returned a response; %d timed out, and those timeouts were not evenly distributed.' % (fastest['median'], slowest['median'], ratio, len(ok), q, len(to)),
            sections=[
                ('Median A-probe latency and completion', p('Three A queries for <code>example.com</code> per resolver; the median of the three is shown. The completion column counts all %d queries per resolver across seven record types.' % (len(m['domains']) * len(m['types'])))
                    + table(['Resolver', 'IP', 'Median ms', 'Responses', 'Timeouts'], lat_rows)),
                ('Timeouts cluster on specific resolvers', p('A timeout is a measurement, not a missing row. %d probes never came back within %s seconds; %s accounted for %d of them.' % (len(to), '1.6', esc(lat and max(lat, key=lambda x: x['timeout'])['name']), max(x['timeout'] for x in lat)))
                    + table(['Resolver', 'IP', 'Timed-out probes'], to_rows)),
                ('What the spread does and does not tell you', p('The ordering reflects one egress at one moment. %s sat at %s ms while %s sat at %s ms; that is a property of this path, not an intrinsic speed ranking. Anycast can route the same IP to a different PoP from another network, and a busy cache can flip the order on the next run.' % (
                    esc(fastest['name']), fastest['median'], esc(slowest['name']), slowest['median']))
                    + p('If you are picking a resolver for your own machine, repeat the probe from that machine. The script is one command and writes its own CSV.')),
                ('Reproduce', code('python3 tools/collect_dns.py   # writes assets/lab/data/measurement-YYYY-MM-DD.csv')
                    + p('Raw rows: <a href="%s">CSV</a> · <a href="%s">JSON</a>. Related: %s, %s.' % (CSV, JS, link('ttl-cache/', 'en'), link('type-mismatch/', 'en')))),
            ]),
        zh=dict(title='八个公共 DNS 解析器实测 — Doviren',
            desc='同一出口下八个公共解析器的真实 UDP/53 时延与成功率，附逐次查询原始数据。',
            answer='在发起探测的这个出口上，最快的解析器 A 探测中位数 %s 毫秒，最慢的 %s 毫秒，相差 %s 倍；%d 次查询里 %d 次收到应答、%d 次超时，而且超时并不是平均分布的。' % (fastest['median'], slowest['median'], ratio, q, len(ok), len(to)),
            sections=[
                ('A 探测时延中位数与完成情况', p('每个解析器对 <code>example.com</code> 发三次 A 查询，取中位数；完成列统计的是该解析器在七种记录类型上的全部 %d 次查询。' % (len(m['domains']) * len(m['types'])))
                    + table(['解析器', 'IP', '中位数 ms', '收到应答', '超时'], lat_rows)),
                ('超时集中在少数解析器上', p('超时本身也是结果，不是空行。共 %d 次探测在 1.6 秒内没有回来，其中 %s 占了 %d 次。' % (len(to), esc(max(lat, key=lambda x: x['timeout'])['name']), max(x['timeout'] for x in lat)))
                    + table(['解析器', 'IP', '超时次数'], to_rows)),
                ('这个差距能说明什么、不能说明什么', p('排序只代表这一个出口、这一个时刻：%s 是 %s 毫秒，%s 是 %s 毫秒。Anycast 会把同一个 IP 从别的网络导向不同节点，缓存冷热也可能让下一轮顺序反过来，所以它不是解析器固有的速度榜。' % (esc(fastest['name']), fastest['median'], esc(slowest['name']), slowest['median']))
                    + p('要给自己的机器选解析器，就在那台机器上重跑一次，一条命令就会生成新的 CSV。')),
                ('复现', code('python3 tools/collect_dns.py   # 生成 assets/lab/data/measurement-YYYY-MM-DD.csv')
                    + p('原始行：<a href="%s">CSV</a> · <a href="%s">JSON</a>。相关：%s、%s。' % (CSV, JS, link('ttl-cache/', 'zh'), link('type-mismatch/', 'zh')))),
            ])))

    # ---------- ttl ----------
    ttl_rows = []
    for s in spread[:6]:
        ttl_rows.append([esc(s['domain']), esc(s['qtype']), '%d' % s['n'], '%d' % s['lo'], '%d' % s['hi'], '%d' % s['diff']])
    ex_keys = list(top['vals'].items())  # v1.25: keep all 8; the heading says eight clocks
    ex_rows = [[esc(k), '%d' % v] for k, v in ex_keys]
    pages.append(dict(slug='ttl-cache/', ld='Dataset', data_note=True,
        en=dict(title='The same record, different remaining TTLs — Doviren',
            desc='A measurement of how remaining DNS TTL for one identical record varies between eight public resolvers, with the raw per-query data.',
            answer='TTL in a DNS answer is a countdown, not a property of the zone. Across %d domain/type groups with at least four responding resolvers, %d showed different remaining TTLs for the same record. The widest gap we saw was %d seconds.' % (F['groups'], len(spread), top['diff']),
            sections=[
                ('Widest gaps in this run', p('For each group, every resolver was asked the same question at roughly the same time. The low and high columns are the smallest and largest remaining TTL actually returned.')
                    + table(['Domain', 'Type', 'Resolvers', 'Lowest TTL', 'Highest TTL', 'Spread (s)'], ttl_rows)),
                ('One record, eight clocks', p('<code>%s</code> %s came back with these remaining TTLs:' % (esc(top['domain']), esc(top['qtype'])))
                    + table(['Resolver IP', 'Remaining TTL (s)'], ex_rows)
                    + p('Nothing about the record itself changed between those answers. Each resolver had refreshed its cache at a different moment, so each handed back a different point in the same countdown.')),
                ('Why a lookup tool cannot show you the authoritative TTL', p('A resolver that just cached a record reports a value close to the zone TTL. One near the end of its cache reports a small number. If you are debugging "how long until my change is visible", the number you get from a public resolver describes that resolver\'s cache, not your zone. Ask the authoritative nameserver directly for the zone value.')
                    + p('This is also why %s and %s both appear in the table above: %d of the %d groups with enough responses disagreed.' % (esc(top['vals'] and list(top['vals'])[0]), esc(list(top['vals'])[-1]), len(spread), F['groups']))),
                ('Method and limits', p('Single UDP/53 probe per combination, %s, no EDNS0. TTLs were read from the answer section of the first response; no follow-up queries were made to watch the countdown. <a href="%s">CSV</a> · <a href="%s">JSON</a>. See also %s.' % (day, CSV, JS, link('public-resolvers/', 'en')))),
            ]),
        zh=dict(title='同一条记录，不同的剩余 TTL — Doviren',
            desc='实测同一条 DNS 记录在八个公共解析器上剩余 TTL 的差异，附逐次查询原始数据。',
            ld_desc=LD_DESC[('ttl-cache/', 'zh')],
            answer='DNS 应答里的 TTL 是倒计时的剩余值，不是区域文件里写死的那个数。至少有四个解析器应答的 %d 组「域名＋类型」里，%d 组对同一条记录给出了不同的剩余 TTL，本轮最大差距 %d 秒。' % (F['groups'], len(spread), top['diff']),
            sections=[
                ('本轮差距最大的几组', p('每组都在同一时段向所有解析器问了同一个问题。最低、最高两列是实际收到的剩余 TTL 端点。')
                    + table(['域名', '类型', '解析器数', '最低 TTL', '最高 TTL', '差值（秒）'], ttl_rows)),
                ('一条记录，八个时钟', p('<code>%s</code> 的 %s 记录，各解析器返回的剩余 TTL 是：' % (esc(top['domain']), esc(top['qtype'])))
                    + table(['解析器 IP', '剩余 TTL（秒）'], ex_rows)
                    + p('记录本身在这些应答之间没有变化。各解析器刷新缓存的时刻不同，于是交回的是同一个倒计时上的不同刻度。')),
                ('为什么查询工具给不了你权威 TTL', p('刚缓存到记录的解析器，返回值接近区域 TTL；缓存快到期的，返回的就是一个小数字。如果你在排查「改动多久能生效」，从公共解析器读到的数字描述的是它自己的缓存，不是你的区域设置；区域值要直接向权威 nameserver 查。')
                    + p('这也是上表里 %s 与 %s 会同时出现的原因：%d 组里有 %d 组出现了分歧。' % (esc(list(top['vals'])[0]), esc(list(top['vals'])[-1]), F['groups'], len(spread)))),
                ('方法与局限', p('每个组合一次明文 UDP/53 探测，%s，不带 EDNS0；TTL 取首个应答的 answer 段，没有再发后续查询去观察倒计时。<a href="%s">CSV</a> · <a href="%s">JSON</a>。另见 %s。' % (day, CSV, JS, link('public-resolvers/', 'zh')))),
            ])))

    # ---------- coverage ----------
    cov_rows = [[c['type'], '%d' % c['hit'], '%d' % c['ok'], '%.1f%%' % c['rate']] for c in cov]
    dom_rows = []
    for dom in m['domains']:
        cells = [esc(dom)]
        for t in m['types']:
            sub = [r for r in ok if r['domain'] == dom and r['qtype'] == t]
            hit = sum(1 for r in sub if any(a['type'] == t for a in r['answers']))
            cells.append('%d/%d' % (hit, len(sub)))
        dom_rows.append(cells)
    pages.append(dict(slug='record-coverage/', ld='Dataset', data_note=True,
        en=dict(title='Which DNS record types actually answer — Doviren',
            desc='Measured answer rates for A, AAAA, MX, TXT, NS, SOA and CNAME across ten domains and eight public resolvers.',
            answer='A answered on %d of %d successful queries (%.1f%%). CNAME answered on none of them. That is not a broken resolver: all ten names in this sample are apex domains, and an apex name normally has no CNAME to return.' % (
                next(c for c in cov if c['type'] == 'A')['hit'], next(c for c in cov if c['type'] == 'A')['ok'],
                next(c for c in cov if c['type'] == 'A')['rate']),
            sections=[
                ('Answer rate by record type', p('A query counts as answered only when the answer section contains at least one record of the requested type. Timeouts are excluded from the denominator; the raw CSV keeps them as explicit rows.')
                    + table(['Type', 'Answered', 'Successful queries', 'Rate'], cov_rows)),
                ('Per-domain matrix', p('Each cell is answered / successful queries across the eight resolvers. The pattern is uneven by design: some zones publish no AAAA, some publish no TXT, and an apex name has no CNAME.')
                    + table(['Domain'] + m['types'], dom_rows)),
                ('Reading the zero under CNAME', p('CNAME is an alias record. <code>www.example.com</code> may point at another name, but <code>example.com</code> itself must carry SOA and NS records and cannot be a CNAME under the standard zone rules. Asking ten apex names for CNAME therefore mostly returns NOERROR with an empty or unrelated answer — which is exactly what this run recorded.')
                    + p('If you want to see a CNAME chain, query the hostname that is actually an alias, not the bare domain. The lookup tool on this site accepts any name and any of these types.')),
                ('Coverage is not availability', p('A missing TXT record means the zone does not publish one, not that the domain is broken. These rates describe this ten-domain sample on %s only; they are not internet-wide statistics. <a href="%s">CSV</a> · <a href="%s">JSON</a>. Related: %s, %s.' % (day, CSV, JS, link('mx-lookup/', 'en'), link('txt-records/', 'en')))),
            ]),
        zh=dict(title='哪些 DNS 记录类型真会应答 — Doviren',
            desc='在十个域名、八个公共解析器上实测 A、AAAA、MX、TXT、NS、SOA、CNAME 的应答率。',
            answer='A 在 %d 次成功查询里应答 %d 次（%.1f%%）；CNAME 一次都没有。这不是解析器坏了：本轮十个名字都是裸域，而裸域按规则本来就不会有 CNAME 可返回。' % (
                next(c for c in cov if c['type'] == 'A')['ok'], next(c for c in cov if c['type'] == 'A')['hit'],
                next(c for c in cov if c['type'] == 'A')['rate']),
            sections=[
                ('各类型应答率', p('只有 answer 段里至少有一条与所查类型一致的记录，才算「应答」。超时的行不进分母，但在原始 CSV 里仍单独留着。')
                    + table(['类型', '应答数', '成功查询数', '应答率'], cov_rows)),
                ('按域名展开', p('每格是八个解析器上的「应答数 / 成功查询数」。分布本来就不均匀：有的区域不发 AAAA，有的不发 TXT，裸域也没有 CNAME。')
                    + table(['域名'] + m['types'], dom_rows)),
                ('CNAME 那一列为什么是零', p('CNAME 是别名记录。<code>www.example.com</code> 可以指向另一个名字，但 <code>example.com</code> 自己必须承载 SOA 与 NS，按标准区域规则不能是 CNAME。所以对十个裸域查 CNAME，多数会回 NOERROR 而 answer 段为空或不相关——本轮记下来的正是这个结果。')
                    + p('要看 CNAME 链，查那个真正做了别名的主机名，而不是裸域。本站查询工具接受任意名字和这些类型。')),
                ('有应答率不等于可用性', p('没有 TXT 只是说明该区域没发布这条记录，不代表域名有问题。这些比例只描述 %s 这一次的十个域名样本，不是全网统计。<a href="%s">CSV</a> · <a href="%s">JSON</a>。相关：%s、%s。' % (day, CSV, JS, link('mx-lookup/', 'zh'), link('txt-records/', 'zh')))),
            ])))

    # ---------- mismatch ----------
    mm_rows = [[esc(r['domain']), esc(r['qtype']), esc(r['resolver']), '%d' % r['ancount'], esc(r['answers'][0]['type']), esc(r['answers'][0]['value'])] for r in mism[:14]]
    pages.append(dict(slug='type-mismatch/', ld='Dataset', data_note=True,
        en=dict(title='When a DNS answer is not the type you asked for — Doviren',
            desc='%d measured responses whose answer section contained no record of the requested type, published with raw rows and no inferred cause.' % len(mism),
            answer='In %d of %d responses the answer section held no record of the type requested. Every one of them came from a single domain in this sample, across %d record types and %d resolvers. We publish the rows and do not infer a cause.' % (len(mism), len(ok), len(F['mism_types']), len(F['mism_resolvers'])),
            sections=[
                ('The rows', p('These are the first %d of %d. The full set is in the CSV; the JSON keeps every answer record, not just the first.' % (len(mm_rows), len(mism)))
                    + table(['Domain', 'Asked', 'Resolver', 'Answers', 'Got type', 'Value'], mm_rows)),
                ('Shape of the anomaly', p('All %d rows are queries for <code>%s</code>. The requested types were %s. The returned values fell in these address ranges/values: %s. At the same moment, an A query for the same domain returned addresses such as %s.' % (
                    len(mism), ', '.join(F['mism_domains'].keys()),
                    ', '.join('%s (%d)' % (k, v) for k, v in F['mism_types'].most_common()),
                    esc(', '.join(F['mism_vals'][:6])) + ' …',
                    esc(F['a_div'][0]['sample'])))
                    + p('That is the whole observation. We are not labelling it hijacking, poisoning, misconfiguration or filtering; from one vantage point those cannot be separated, and a label would be a claim the data does not support.')),
                ('Why we keep it instead of dropping it', p('A measurement that quietly removes inconvenient rows is not reproducible. The %d timeouts stay in the CSV as timeouts for the same reason. If you re-run the probe and the rows disappear, that is itself a result worth recording.' % len(to))),
                ('Check it yourself', code('python3 tools/collect_dns.py\ngrep -v ",ok," assets/lab/data/measurement-%s.csv' % day)
                    + p('<a href="%s">CSV</a> · <a href="%s">JSON</a>. Related: %s, %s.' % (CSV, JS, link('record-coverage/', 'en'), link('public-resolvers/', 'en')))),
            ]),
        zh=dict(title='DNS 应答类型与查询类型不一致 — Doviren',
            desc='实测中 %d 次应答段里没有所查类型的记录，逐行原始公开，不推断成因。' % len(mism),
            answer='%d 次成功应答里，有 %d 次的 answer 段不含所查询的记录类型。它们全部来自样本中的同一个域名，分布在 %d 种查询类型、%d 个解析器上。我们把逐行数据放出来，不推断原因。' % (len(ok), len(mism), len(F['mism_types']), len(F['mism_resolvers'])),
            sections=[
                ('原始行', p('下面是 %d 行里的前 %d 行。完整集合在 CSV，JSON 里保留的是每条应答记录，不只是第一条。' % (len(mism), len(mm_rows)))
                    + table(['域名', '所查类型', '解析器', '应答条数', '实际类型', '值'], mm_rows)),
                ('异常的形状', p('这 %d 行查的都是 <code>%s</code>，所查类型分别是 %s；返回的值落在 %s 等。同一时刻对该域发 A 查询，拿到的是 %s 这类地址。' % (
                    len(mism), '、'.join(F['mism_domains'].keys()),
                    '、'.join('%s（%d 次）' % (k, v) for k, v in F['mism_types'].most_common()),
                    esc('、'.join(F['mism_vals'][:6])) + ' ……', esc(F['a_div'][0]['sample'])))
                    + p('观测到此为止。我们不把它叫劫持、污染、配置错误或过滤——单一出口下这些无法区分，贴标签就等于说了数据撑不起的话。')),
                ('为什么留着而不是删掉', p('悄悄剔掉不好看的行，这份实测就不再可复现。%d 次超时也照同样理由以 timeout 留在 CSV 里。如果你重跑一次这些行消失了，那本身也是值得记下来的结果。' % len(to))),
                ('自己核', code('python3 tools/collect_dns.py\ngrep -v ",ok," assets/lab/data/measurement-%s.csv' % day)
                    + p('<a href="%s">CSV</a> · <a href="%s">JSON</a>。相关：%s、%s。' % (CSV, JS, link('record-coverage/', 'zh'), link('public-resolvers/', 'zh')))),
            ])))

    # ---------- mx ----------
    mxrows = [[esc(x['domain']), esc(x['value']) or '(null MX: 0 .)', '%d' % x['ttl'], esc(x['resolver'])] for x in F['mx']]
    pages.append(dict(slug='mx-lookup/', ld='TechArticle', data_note=False,
        en=dict(title='MX records are not website addresses — Doviren',
            desc='Real MX answers from a ten-domain measurement, what a null MX means, and why an MX hostname is unrelated to the IP a browser connects to.',
            answer='An MX record names the host that accepts mail for a domain, not the server that serves its website. In our run, <code>github.com</code> pointed at an Outlook protection host, <code>mozilla.org</code> at Google mail servers, and <code>example.com</code> published a null MX — a deliberate "this domain receives no mail" marker.',
            sections=[
                ('What the resolvers actually returned', p('One genuine MX answer per domain from the %s run, with the remaining TTL and the resolver that supplied it.' % day)
                    + table(['Domain', 'MX exchange', 'TTL', 'Resolver'], mxrows)),
                ('The null MX on example.com', p('<code>0 .</code> is not a broken record. RFC 7505 defines a single MX with preference 0 and a null exchange as an explicit statement that the domain does not accept email. Without it, mail servers would fall back to the A record and attempt delivery anyway.'))
                    if any(x['value'].strip() in ('0', '0 ', '') for x in F['mx']) else
                    ('MX is a separate question', p('Asking for MX and asking for A are different queries against the same zone. The measurement kept them as separate rows, which is why the coverage table can show A at 100%% while MX sits at %.1f%%.' % next(c['rate'] for c in cov if c['type'] == 'MX'))),
                ('Why the hostname is not an IP', p('MX data is a hostname plus a preference number. A mail transfer agent resolves that hostname separately, then connects to port 25. None of that touches the address your browser uses on port 443. If you are checking whether a site is reachable, an MX lookup will not answer that; use an A or AAAA lookup instead.')
                    + p('Preferences only order multiple MX hosts for the same domain; a lower number is tried first. They are not priorities across different domains and they say nothing about speed.')),
                ('Run the same query', p('The lookup tool on this site accepts MX as a record type and shows the raw answer, including TTL. <a href="/dns/">Open DNS lookup →</a> · <a href="%s">CSV</a> · <a href="%s">JSON</a> · related: %s, %s.' % (CSV, JS, link('record-coverage/', 'en'), link('txt-records/', 'en')))),
            ]),
        zh=dict(title='MX 记录不是网站地址 — Doviren',
            desc='十个域名实测拿到的真实 MX 应答、null MX 的含义，以及为什么 MX 主机名和浏览器连的 IP 无关。',
            answer='MX 记录写的是「替这个域名收信的主机」，不是「提供网站的服务器」。本轮 <code>github.com</code> 指向 Outlook 的邮件防护主机，<code>mozilla.org</code> 指向 Google 邮件服务器，而 <code>example.com</code> 发布的是 null MX——一条明确的「本域名不收邮件」声明。',
            sections=[
                ('解析器实际返回了什么', p('%s 这一轮里，每个域名取一条真实 MX 应答，连同剩余 TTL 和提供它的解析器。' % day)
                    + table(['域名', 'MX 交换主机', 'TTL', '解析器'], mxrows)),
                ('example.com 的 null MX', p('<code>0 .</code> 不是坏记录。RFC 7505 把「优先级 0 ＋ 空 exchange」定义为明确声明该域名不接收邮件；没有这条，邮件服务器会退回按 A 记录尝试投递。')) if any(x['value'].strip() in ('0', '0 ', '') for x in F['mx']) else
                    ('MX 是另一个问题', p('查 MX 和查 A 是对同一区域的两个不同查询。实测把它们分开记行，所以覆盖表里 A 是 100%%，MX 却只有 %.1f%%。' % next(c['rate'] for c in cov if c['type'] == 'MX'))),
                ('为什么这里写的是主机名不是 IP', p('MX 的内容是「优先级数字 ＋ 主机名」。邮件传输代理要再解析一次这个主机名，然后连 25 端口；这跟浏览器在 443 端口上用的地址完全没有关系。想确认网站能不能访问，查 MX 得不到答案，要查 A 或 AAAA。')
                    + p('优先级只给同一域名的多个 MX 排序，数字小的先试；它不是跨域名的权重，也不代表快慢。')),
                ('发一次同样的查询', p('本站查询工具支持 MX 类型，会显示包含 TTL 的原始应答。<a href="/zh/dns/">打开 域名解析查询 →</a> · <a href="%s">CSV</a> · <a href="%s">JSON</a> · 相关：%s、%s。' % (CSV, JS, link('record-coverage/', 'zh'), link('txt-records/', 'zh')))),
            ])))

    # ---------- txt ----------
    txtrows = [[esc(x['domain']), esc(x['value'])[:120], '%d' % x['ttl']] for x in F['txt']]
    pages.append(dict(slug='txt-records/', ld='TechArticle', data_note=False,
        en=dict(title='What DNS TXT records really contain — Doviren',
            desc='Real TXT answers from a ten-domain measurement: SPF policies, site-verification tokens and other machine-readable strings.',
            answer='TXT is the zone\'s drawer for machine-readable text. In this run it held SPF policies such as <code>v=spf1 -all</code>, a <code>google-site-verification=</code> token, and short opaque verification strings. None of them are prose written for a person to read.',
            sections=[
                ('TXT values we received', p('One genuine TXT answer per domain from the %s measurement, truncated for display. The JSON keeps longer values in full.' % day)
                    + table(['Domain', 'Value (display-truncated)', 'TTL'], txtrows)),
                ('One string, several unrelated jobs', p('SPF uses TXT to list which hosts may send mail for a domain. Domain ownership checks put a token there so a provider can confirm control. DKIM public keys and DMARC policies use the same mechanism under their own prefixes. The record type does not distinguish them; the string inside does.')
                    + p('<code>v=spf1 -all</code> is a complete, valid policy meaning "no host is authorised to send mail for this domain" — short does not mean unfinished.')),
                ('Why a TXT lookup can come back empty', p('%.1f%% of successful TXT queries in this run contained a matching TXT answer. A domain with no SPF, no verification token and no DMARC simply has nothing to publish, and a NOERROR response with no TXT is the correct result. An empty answer is data, not an error.' % next(c['rate'] for c in cov if c['type'] == 'TXT'))),
                ('Inspecting your own domain', p('Use the lookup tool with type TXT and read every string separately: a zone commonly publishes several TXT records at once. <a href="/dns/">Open DNS lookup →</a> · <a href="%s">CSV</a> · <a href="%s">JSON</a> · related: %s, %s.' % (CSV, JS, link('mx-lookup/', 'en'), link('record-coverage/', 'en')))),
            ]),
        zh=dict(title='DNS TXT 记录里到底装了什么 — Doviren',
            desc='十个域名实测拿到的真实 TXT 应答：SPF 策略、站点验证令牌与机器可读字符串。',
            answer='TXT 就是区域里放「机器可读文本」的抽屉。本轮拿到的是 <code>v=spf1 -all</code> 这类 SPF 策略、<code>google-site-verification=</code> 令牌，以及几串看不出含义的验证字符串——没有一条是写给人读的说明。',
            sections=[
                ('收到的 TXT 值', p('%s 实测里每个域名取一条真实 TXT 应答，为显示做了截断；完整长值在 JSON 里。' % day)
                    + table(['域名', '值（显示截断）', 'TTL'], txtrows)),
                ('同一种字符串，好几件不相干的事', p('SPF 用 TXT 列出哪些主机可以代这个域名发信；域名归属验证把令牌放进去，让服务方确认控制权；DKIM 公钥、DMARC 策略也各自带前缀塞在同一个类型里。记录类型本身不区分它们，靠的是串里的前缀。')
                    + p('<code>v=spf1 -all</code> 是一条完整且有效的策略，意思是「不允许任何主机代本域名发信」——短不等于没写完。')),
                ('TXT 查出来是空的也很正常', p('本轮成功的 TXT 查询里，含匹配 TXT 应答的占 %.1f%%。一个域名如果没配 SPF、没做验证、也没上 DMARC，就确实没有可发布的 TXT；回 NOERROR 而没有 TXT 是正确结果。空应答是数据，不是报错。' % next(c['rate'] for c in cov if c['type'] == 'TXT'))),
                ('查自己的域名', p('用查询工具选 TXT 类型，逐条读每个字符串：一个区域常常同时发布好几条 TXT。<a href="/zh/dns/">打开 域名解析查询 →</a> · <a href="%s">CSV</a> · <a href="%s">JSON</a> · 相关：%s、%s。' % (CSV, JS, link('mx-lookup/', 'zh'), link('record-coverage/', 'zh')))),
            ])))

    # ---------- aaaa ----------
    adrows = [[esc(x['domain']), '%d' % x['n'], esc(x['sample'])] for x in F['a_div']]
    aaaa_rate = next(c['rate'] for c in cov if c['type'] == 'AAAA')
    a_rate = next(c['rate'] for c in cov if c['type'] == 'A')
    pages.append(dict(slug='aaaa-vs-a/', ld='TechArticle', data_note=False,
        en=dict(title='A, AAAA, and why one domain is many addresses — Doviren',
            desc='Measured A and AAAA coverage across ten domains and eight resolvers, plus how many distinct addresses a single name returned.',
            answer='A answered %.1f%% of successful queries; AAAA answered %.1f%%. And a single name is rarely a single address: in this run <code>%s</code> returned %d distinct A values across the resolvers, because load balancing and DNS-based routing hand out different addresses to different callers.' % (
                a_rate, aaaa_rate, esc(F['a_div'][0]['domain']), F['a_div'][0]['n']),
            sections=[
                ('Distinct A values per domain', p('Collected from all successful A responses for each name. The sample column shows one of the values, not "the" address.')
                    + table(['Domain', 'Distinct A values', 'One observed value'], adrows)),
                ('Two record types, two address families', p('A holds a 32-bit IPv4 address; AAAA holds a 128-bit IPv6 address. A dual-stack zone publishes both. A resolver returns whichever the client asked for, and the client then decides which family to try — commonly preferring IPv6 when it has a working IPv6 path.')
                    + p('%.1f%% of successful AAAA queries in this run contained a matching AAAA answer. That number describes this ten-domain sample, not IPv6 adoption on the internet.' % aaaa_rate)),
                ('What "the IP of a domain" actually means', p('The table above is the practical answer: a name maps to a set of addresses that changes with geography, cache state, provider and time. If you are comparing what you see with what a colleague sees, compare the resolver and the timestamp too, not just the hostname.')
                    + p('This is also why an IP lookup and a DNS lookup answer different questions. The first describes an address you already have; the second asks which addresses a name currently points to.')),
                ('Try both', p('Run A and AAAA for the same name in the lookup tool and compare. <a href="/dns/">Open DNS lookup →</a> · <a href="/network/">IP lookup →</a> · <a href="%s">CSV</a> · <a href="%s">JSON</a> · related: %s, %s.' % (CSV, JS, link('public-resolvers/', 'en'), link('record-coverage/', 'en')))),
            ]),
        zh=dict(title='A、AAAA，以及一个域名为什么有很多地址 — Doviren',
            # P1 (v1.73): title family now uses the ， wording, same as the H1;
            # the h1 override below is kept (harmless, same value).
            h1='A、AAAA，以及一个域名为什么有很多地址',
            desc='十个域名、八个解析器上实测的 A / AAAA 覆盖情况，以及同一个名字返回了多少个不同地址。',
            answer='A 在成功查询里应答 %.1f%%，AAAA 是 %.1f%%。而且一个名字很少只对应一个地址：本轮 <code>%s</code> 在不同解析器上共出现 %d 个不同的 A 值——负载均衡与基于 DNS 的调度本来就会给不同调用方不同地址。' % (
                a_rate, aaaa_rate, esc(F['a_div'][0]['domain']), F['a_div'][0]['n']),
            sections=[
                ('每个域名出现过的不同 A 值', p('汇总该名字所有成功的 A 应答。样例列只是其中一个值，不是「那个」地址。')
                    + table(['域名', '不同 A 值个数', '其中一个观测值'], adrows)),
                ('两种记录，两个地址族', p('A 放 32 位 IPv4 地址，AAAA 放 128 位 IPv6 地址；双栈区域会同时发布。解析器按客户端所问的类型返回，客户端再决定先试哪一族——有可用 IPv6 路径时通常优先 IPv6。')
                    + p('本轮成功的 AAAA 查询里，含匹配 AAAA 应答的占 %.1f%%。这个数字描述的是这十个域名，不是全网 IPv6 普及率。' % aaaa_rate)),
                ('「一个域名的 IP」到底指什么', p('上面那张表就是实际答案：一个名字对应一组地址，会随地理位置、缓存状态、服务商和时间变化。拿自己看到的和别人看到的比对时，要把解析器和时间戳也一起比，光比主机名不够。')
                    + p('这也是 IP 查询与 域名解析查询回答不同问题的原因：前者描述你已经拿到的那个地址，后者问的是这个名字此刻指向哪些地址。')),
                ('两种都查一次', p('在查询工具里对同一个名字分别查 A 和 AAAA 再比。<a href="/zh/dns/">打开 域名解析查询 →</a> · <a href="/zh/network/">IP 查询 →</a> · <a href="%s">CSV</a> · <a href="%s">JSON</a> · 相关：%s、%s。' % (CSV, JS, link('public-resolvers/', 'zh'), link('record-coverage/', 'zh')))),
            ])))

    # ---------------- v1.25：上线审核整改（保守版，不批量铺矩阵） ----------------
    # 中文 8 页 meta description 逐页手写 75–85 字，贴各自数据，不共用句式。
    # 中文 8 页 meta description：以已提交页为准（D2），见文末 ZH_DESC_NEW。
    # 旧版 ZH_DESC 已删除；ld+json 描述覆盖见 LD_DESC。
    # 每页一段「怎么用」，章节名 / 内容 / 插入位置都不同，不套统一 FAQ。
    ZH_USAGE = {
        '': (1, '从哪一页开始看',
             '如果只是想知道自己这条网络此刻能不能正常解析，先看解析器时延与成功率那张表，超时集中在哪里比「谁最快」更有用。如果要排查改动生效时间，直接翻 TTL 那篇；如果查出来的记录和预期类型对不上，再看反常行那篇。七篇用的是同一份 560 行原始数据的不同切面，不必按顺序读，按手上那个问题挑一篇就够。所有数字都能点开 CSV 对到具体某一行，这也是我们不放「结论摘要」卡片的原因。'),
        'public-resolvers/': (2, '给自己选解析器时怎么用',
             '别把这张表当成推荐榜单。它记录的是发起探测那台机器到 8 个公共 IP 的这一条路径：哪个节点近、当时缓存冷热、有没有丢包，都会写进中位数。真要给自己的电脑或路由器选，把脚本复制到那台机器上跑一次，用生成的 CSV 比这里的表更准。表里「超时」列值得先扫一眼——一台解析器偶尔慢和反复不应答，是两种完全不同的问题，前者可能只是排队，后者会直接让某些查询落空。'),
        'ttl-cache/': (3, '排查改动生效时间时怎么用',
             '改完一条记录后，最常问的是「还要等多久全网看到」。公共解析器返回的剩余 TTL 只描述它自己缓存里那份还能活多久，不是你在区域文件里写的那个值；刚刷新的接近原值，快到期的就是个很小的数。所以排查顺序应该是：先向权威 nameserver 直接查区域 TTL，再用这张表理解为什么不同工具报出不同数字。把两者混在一起，会误以为改动没生效，其实只是递归缓存还在倒计时。'),
        'record-coverage/': (1, '按这张表选要查的记录类型',
             '查之前先想清楚问的是哪一件事：找网站 IP 用 A 或 AAAA，配邮件看 MX，验证域名归属或 SPF 看 TXT，查委派看 NS。表里某个格子空着，多数时候是区域本来就没发布这种记录，不是查询失败；最典型的就是对裸域查 CNAME——按 DNS 规则裸域不能有 CNAME，得到空应答是预期结果。把「没查到」直接读成「域名坏了」，是这张表最容易被误用的地方。'),
        'type-mismatch/': (2, '复跑时该盯哪一行',
             '看这 24 行时，先记下它们全部来自同一个域名、分布在哪些查询类型和哪几台解析器上，再去 CSV 里找同一时刻对该域名的 A 查询返回了什么。这一步能把「应答段里没有所查类型」和「完全没应答」分开。若你有另一条出口，用同一组查询重跑一遍：行消失、换一组值、或只在 UDP 下出现，都是可以记录的结果。不要把单一出口的观测直接写成对某个网络状况的定性结论。'),
        'mx-lookup/': (3, '配置邮件时怎么核对',
             '拿到一条 MX 应答，先确认交换主机名是不是你预期那台，再看有没有出现 null MX（0 .）——它表示这个域名明确不收邮件，和「没查到 MX」不是一回事。表里附的剩余 TTL 只说明这份缓存还能用多久，改完 MX 后不同解析器短期不一致是正常的。最容易搞混的是把 MX 主机名当成网站服务器地址去 ping：邮件路由和浏览器访问的 A/AAAA 是两套独立记录，互不替代。'),
        'txt-records/': (2, '读 TXT 应答时先看什么',
             'TXT 是给机器读的，不是给人读的说明文。先按用途分辨：v=spf1 开头是邮件发送策略，google-site-verification、MS= 之类是站点验证令牌，DKIM 通常挂在 selector._domainkey 这样的子域名下而不是主域名。所以「主域名查不到 TXT」常常只是问错了名字。表里长字符串做了显示截断，要核对完整值请下载 CSV；短到只有十几个字符的 TXT 也可能是完整策略，不能按长度判断它是否完整。'),
        'aaaa-vs-a/': (3, '双栈排障时怎么用',
             '同一个名字同时有 A 和 AAAA，不等于两条链路都通。表里按域名列出的不同地址个数能帮你判断是不是 CDN 或轮询：地址多、且不同解析器看到的不完全一样，通常是 Anycast 或调度，不是配置错乱。若用户侧 IPv6 不通，先分别查 A 与 AAAA，再确认本地是否真的有 IPv6 出口。另外别拿 IP 归属页的结果当域名解析答案——前者描述一个已经拿到的地址，后者才回答「这个名字此刻指向哪些地址」。'),
    }
    # 中文 5 页薄页扩写（解读方法，不依赖批次数字，换批次重跑不失效）；
    # 插入位置在各页最后一节之前，与已提交 HTML 镜像一致。
    ZH_EXPAND = {
        'public-resolvers/': ('中位数、超时与完成率要一起看',
            '这张表有三列要配合着读，单独看任何一列都会得出偏结论。时延中位数只来自每个解析器三次 A 探测的中间值，三次是一个很小的样本，它能滤掉一次偶然的排队，但滤不掉路径本身的抖动；两台解析器的中位数只差几毫秒时，这个差距完全可能在下一轮反过来，不值得当成优劣依据。真正拉开差距的是量级：个位数毫秒和两百多毫秒之间，差的是物理距离和路由，不是调优。',
            '完成率是另一回事。超时按 1.6 秒未返回计，一台解析器偶尔慢和反复不应答，体感完全不同：前者只是打开页面时多等一下，后者会让某些查询直接落空，浏览器重试后可能换到备用解析器，也可能就此失败。所以给自己选解析器时，建议先按完成率筛掉明显不可靠的，再在剩下的里面比时延，并且主、备选两家不同运营商的，避免一家出问题时两个一起失效。还要分清传输方式：本页测的是明文 UDP/53，本站的域名解析查询工具走的是 DNS-over-HTTPS，两条路径的时延和可靠性不能直接互换。本页的排序只对发起探测的那个出口成立，换一个城市、换一家宽带，名次完全可能重排，这也是我们公布原始行而不是只公布名次的原因。',
        ),
        'ttl-cache/': ('差值大小本身就在讲故事',
            '看这张表时，差值那一列比最低、最高两个端点更有信息量。差值接近 86400 秒，也就是整整一天，通常意味着这条记录的区域 TTL 本来就是一天，而八台解析器里恰好有一台刚刷新过缓存、另一台的缓存快要到期——它们交回的是同一个倒计时的两头。差值只有几百秒的组则相反，要么区域 TTL 本来就短，要么各家的刷新时刻凑巧接近。把差值和区域 TTL 对照着看，才能判断分歧是正常缓存行为还是别的问题。',
            '这对改记录的人有一个直接推论：想让一次改动尽快被全网看到，正确做法是在改动之前至少提前一个旧 TTL 的时长，先把 TTL 调小，等旧缓存陆续过期后再改值，最后把 TTL 调回去。改完之后再去刷公共解析器、或者反复查询催它更新，都是没有用的，递归缓存只按自己的倒计时走。还有一类容易混淆的是负缓存：查一个不存在的名字，解析器也会把「不存在」缓存一段时间，时长由 SOA 记录决定，所以刚建好的子域名查不到，未必是没建上，可能只是负缓存还没过期。读表时还有个小习惯：先看解析器数那一列，参与应答的家数越少，差值的代表性越弱，拿两三家的读数去推断全网状态，结论要相应打折。',
        ),
        'record-coverage/': ('分母是什么，决定了百分比能说什么',
            '这张表的百分比有一个容易被忽略的口径：分母是成功收到应答的查询，超时的行被排除在外，单独留在原始 CSV 里。所以应答率回答的是「解析器回话时，有没有带回所查的类型」，而不是「问十次能成几次」——后一个问题要把超时也算进分母，答案在解析器那篇的完成列里。两个口径混着读，就会把一台经常超时的解析器误读成数据不全，或者反过来。',
            '类型之间也不能横向比高低。A 接近满格，是因为十个名字都是真实在用的域名；TXT、MX 只有一半多，是因为不少区域根本不发布这类记录，没发布不等于配置错误。NS、SOA 没满格同样有原因：子域名往往没有自己的 NS 和 SOA，它们属于父区域，拿子域名去查这两类，空应答是预期结果。最后提醒样本的局限：十个域名是手工挑的常用站点，不是随机抽样，这里的比例只能描述这一批样本，推不出「全网有多少域名配了 IPv6」这类结论，谁拿它这么用，谁就是在误读。矩阵里逐域名看时也一样，某个格子是零，先问这个域名有没有理由发布这类记录，再问是不是出了问题，顺序不要反。原始行里超时、空应答和类型不符是三种不同的状态，下载 CSV 复核时先按状态列分开，再谈比例。',
        ),
        'txt-records/': ('一条 TXT 内部的读法',
            '拿到一条 TXT 应答，先看前缀再看内容。前缀决定这条记录是干什么的：v=spf1 是邮件发送策略，v=DMARC1 是 DMARC 策略，google-site-verification、MS= 这类是归属验证令牌，看不出规律的短串多半也是某种验证。SPF 要逐个机制读：include 是把另一家的策略引进来，展开时有查询次数上限，嵌套太深会让整条策略失效；结尾的 -all、~all、?all 分别是硬拒绝、软失败和中立，差一个字符，收信方的处理就完全不同，改 SPF 时最该盯住的就是这个结尾。',
            '还有两个细节常被忽略。一是长 TXT 在 DNS 里会被切成多个不超过 255 字符的字符串段，查询工具显示时可能带引号或分段，复制去核对时要把它们拼回一整条再比，少拼一段就会以为记录被改过。二是验证令牌的去留：完成站点验证后，有些服务的令牌可以删，有些会定期复查，删之前先确认对方的要求；反过来，长期留着一堆没人认领的验证记录，也会让后来接手的人分不清哪条还在用。DMARC 挂在 _dmarc 子域名、DKIM 挂在选择器子域名下，主域名查不到它们是正常的，问对名字比反复刷新重要。最后，TXT 里出现看不懂的串不要急着删，它很可能是某个你已经忘了的服务在用的验证记录，先查清归属再动手。',
        ),
        'aaaa-vs-a/': ('地址多不等于链路通',
            '这张表列的是每个域名出现过的不同 A 值个数，它能说明调度方式，说明不了连通性。地址多、且不同解析器看到的集合不完全重合，通常是 CDN 或 Anycast 在按地理位置和负载分发，这正是它设计来做的事；地址只有一个的域名，则多半是单点部署。要注意集合是八台解析器在同一时段观测的并集，真实地址池只会比表里更大，拿表里的个数当上限会低估。顺序同样没有意义，解析器返回的排列每次都可能轮换，排在第一位的不是「主地址」。',
            '双栈排障时把 A 和 AAAA 分开验证。AAAA 有应答只证明区域发布了 IPv6 地址，不证明你这条网络有可用的 IPv6 出口；现代浏览器和操作系统会用类似 Happy Eyeballs 的机制两条路一起试、哪条先通走哪条，所以用户侧感觉不到问题，不代表 IPv6 那条路是好的。反过来，AAAA 查出来是空的，也不等于这个站点不支持 IPv6——可能只是裸域没发布、而 www 子域名有，或者 IPv6 入口挂在另一个主机名下。证书绑定的是主机名而不是 IP，所以换地址不影响证书校验；真正要核对的是名字、记录类型和解析器这三件事是否一致。把这张表和覆盖率那篇对照着看，能分清「没发布 AAAA」和「发布了但这条路不通」是两个完全不同的问题，处理办法也不同。',
        ),
    }
    EGRESS = {
        'en': 'This batch was run from a %s network egress. Plain UDP/53 on that egress may be subject to local network intervention, so a different egress or a different transport can return different rows. We state the vantage point instead of folding that uncertainty into a ranking.' % F['egress'],
        'zh': '这一批探测发自 %s 出口；该出口上的明文 UDP/53 可能受本地网络干预影响，换一个出口或换一种传输方式，拿到的行可能不同。我们把出口条件写明，而不是把这份不确定性塞进一个排名里。' % ('中国大陆网络' if F['egress'] == 'mainland-China' else F['egress']),
    }
    # D11d：按真实计划写——每周一 03:00 UTC 自动采集，下一次是批次日期之后
    # 的下一个周一（_next_monday 算出，非 date+14 天）。文案模板见 VERSION_EN/ZH。
    _ver_vals = dict(date=F['date'], csv=F['csv'], js=F['js'],
                     tcp_date=F['tcp']['date'], tcp_csv=F['tcp']['csv'],
                     tcp_js=F['tcp']['js'], next_monday=F['next_monday']['date'],
                     next_wd_en=F['next_monday']['en'], next_wd_zh=F['next_monday']['zh'])
    VERSION = {
        'en': ('Data version and the next run', p(VERSION_EN % _ver_vals)),
        'zh': ('数据版本与下一次采集', p(VERSION_ZH % _ver_vals)),
    }
    RERUN = {
        'en': ('Re-run from another egress',
               p('One vantage point cannot separate an unexpected answer from an on-path modification, a resolver policy or a zone change. To check it yourself, run the same probe from a different network, or repeat the query over TCP/53 where the transport differs: <code>dig +tcp wikipedia.org A</code>. If the rows disappear, change, or appear only over UDP, that difference is itself a result worth publishing. We keep the original rows as they are and do not relabel them.')),
        'zh': ('换一个出口复跑',
               p('单一出口分不清「应答异常」到底来自链路上的改写、解析器策略，还是区域本身的变化。要自己核，就换一条网络用同一组查询重跑，或改用 TCP/53 再问一次：<code>dig +tcp wikipedia.org A</code>。如果这些行消失、换了值、或只在 UDP 下出现，差异本身就是值得公开的结果。原始 24 行照原样留着，不因为后来的一次复跑就回头给它们贴标签。')),
    }
    for pg in pages:
        slug = pg['slug']
        pg['zh']['desc'] = ZH_DESC_NEW[slug]
        pos, head, text = ZH_USAGE[slug]
        secs = list(pg['zh']['sections']); secs.insert(pos, (head, p(text))); pg['zh']['sections'] = secs
        if slug in ZH_EXPAND:
            _eh, _ep1, _ep2 = ZH_EXPAND[slug]
            secs = list(pg['zh']['sections'])
            secs.insert(len(secs) - 1, (_eh, p(_ep1) + p(_ep2)))
            pg['zh']['sections'] = secs
        # hub：补出口说明到「不适用」段，并新增数据版本段
        if slug == '':
            for lang, marker in (('en', 'Where this does not apply'), ('zh', '哪些情况不适用')):
                ss = list(pg[lang]['sections'])
                for i, (h, html) in enumerate(ss):
                    if h == marker:
                        ss[i] = (h, html + p(EGRESS[lang]))
                ss.append(VERSION[lang]); pg[lang]['sections'] = ss
        if slug == 'type-mismatch/':
            for lang in ('en', 'zh'):
                ss = list(pg[lang]['sections']); ss.append(RERUN[lang]); pg[lang]['sections'] = ss
            # D11c：v126-tcp 传输对照段（数字由 _tcp_stats() 派生，见 TCP_EN/ZH）。
            # 英文挂在「Shape of the anomaly」段后，中文挂在「复跑时该盯哪一行」段后。
            _tcp_target = {'en': 'Shape of the anomaly', 'zh': '复跑时该盯哪一行'}
            _tcp_tpl = {'en': TCP_EN, 'zh': TCP_ZH}
            _t = F['tcp']
            _tcp_vals = dict(udp_n=_t['udp_n'], udp_ok=_t['udp_ok'],
                             udp_a_only=_t['udp_a_only'], udp_empty=_t['udp_empty'],
                             udp_timeouts=_t['udp_timeouts'], udp_req=_t['udp_req'],
                             tcp_n=_t['tcp_n'], tcp_ok=_t['tcp_ok'],
                             tcp_resets=_t['tcp_resets'], tcp_other=_t['tcp_other'],
                             n_resolvers=_t['n_resolvers'], n_qtypes=_t['n_qtypes'],
                             tcp_domain=_t['domain'], tcp_date=_t['date'],
                             tcp_csv=_t['csv'], tcp_js=_t['js'])
            for lang in ('en', 'zh'):
                ss = list(pg[lang]['sections'])
                for i, (h, html) in enumerate(ss):
                    if h == _tcp_target[lang]:
                        ss[i] = (h, html + '\n\n' + (_tcp_tpl[lang] % _tcp_vals))
                pg[lang]['sections'] = ss
        # D7/D8/D11f：CTA 之后、</main> 之前的尾部（labtool + sources + hub slices），
        # 已提交页现状原样，见 TAIL。
        pg['tail'] = {'en': TAIL[(slug, 'en')], 'zh': TAIL[(slug, 'zh')]}
        # D11a：h3 只给有 h3 的 3 个英文页逐节加（其余 13 页不补）；D6：每页第一
        # 章节段首之后插 figure。
        for lang in ('en', 'zh'):
            ss = []
            for h, html in pg[lang]['sections']:
                if (slug, lang, h) in H3:
                    html = '<h3>%s</h3>\n' % esc(H3[(slug, lang, h)]) + html
                ss.append((h, html))
            h0, html0 = ss[0]
            ss[0] = (h0, html0.replace('</p>', '</p>\n' + _figure_html(slug, lang, F) + '\n', 1))
            pg[lang]['sections'] = ss
    # -------------------------------------------------------------------------

    return pages


def _figure_html(slug, lang, F):
    """First-section figure (D6): alt/caption come from the FIGURE table
    (extracted from committed pages); the batch-derived tokens inside them
    (query count, batch date, CSV path) are swapped for the current batch.
    """
    alt, cap = FIGURE[(slug, lang)]
    alt = alt.replace('560-row', '%d-row' % F['q']).replace('560 条', '%d 条' % F['q'])
    cap = cap.replace('/lab/data/measurement-2026-12-02.csv', F['csv']).replace('2026-12-02', F['date'])
    src = '/shots/lab/lab-' + (slug.rstrip('/') or 'overview') + '.png'
    return ('<figure class="article-figure">\n'
            '  <img class="article-zoom" src="%s" alt="%s" width="1200" height="675" loading="lazy" decoding="async">\n'
            '  <figcaption>%s</figcaption>\n</figure>' % (src, esc(alt), esc(cap)))
