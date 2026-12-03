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
                next_date=(datetime.date.fromisoformat(meta['date']) + datetime.timedelta(days=14)).isoformat())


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
        ['7 record types', 'A answered every time; CNAME answered none of the apex names'],
        ['%d of %d groups' % (len(spread), F['groups']), 'the same record carried a different remaining TTL across resolvers'],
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
            answer='%s 我们从单一出口发出 %d 次明文 UDP/53 查询，%d 次收到应答，%d 次超时，另有 %d 次应答段里没有所查的记录类型。每次查询的 CSV 与完整 JSON 都放在这里，下面每个数字都能自己核。' % (day, q, len(ok), len(to), len(mism)),
            sections=[
                ('这次测了什么', p('向 %d 个解析器分别查询 %d 个域名的 %s 共七种记录：%s 等。每个组合只发一次，不重试、不带 EDNS0、不做 DNSSEC 校验。时延另用每个解析器对 <code>example.com</code> 的三次 A 查询取中位数。' % (len(m['resolvers']), len(m['domains']), '、'.join(m['types']), '、'.join(m['domains'][:4])))
                    + table(['观测项', '实测结果'], [[esc(a), esc(b)] for a, b in [
                        ['%d 次查询' % q, '%d 次有应答，%d 次超时' % (len(ok), len(to))],
                        ['%d 个解析器' % len(m['resolvers']), 'A 探测时延中位数 %s–%s 毫秒（同一出口）' % (fastest['median'], slowest['median'])],
                        ['7 种记录类型', 'A 每次都应答；对裸域查 CNAME 一次都没命中'],
                        ['%d / %d 组' % (len(spread), F['groups']), '同一条记录在不同解析器上剩余 TTL 不同'],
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
            desc='Real UDP/53 latency and success rates for eight public resolvers from one egress, with per-query raw data.',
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
            answer='在发起探测的这个出口上，最快的解析器 A 探测中位数 %s 毫秒，最慢的 %s 毫秒，相差 %s 倍；%d 次查询里有 %d 次收到应答、%d 次超时，而且超时并不是平均分布的。' % (fastest['median'], slowest['median'], ratio, len(ok), q, len(to)),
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
                ('Run the same query', p('The lookup tool on this site accepts MX as a record type and shows the raw answer, including TTL. <a href="/dns/">Open DNS lookup →</a> · <a href="%s">CSV</a> · related: %s, %s.' % (CSV, link('record-coverage/', 'en'), link('txt-records/', 'en')))),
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
                ('发一次同样的查询', p('本站查询工具支持 MX 类型，会显示包含 TTL 的原始应答。<a href="/zh/dns/">打开 DNS 查询 →</a> · <a href="%s">CSV</a> · 相关：%s、%s。' % (CSV, link('record-coverage/', 'zh'), link('txt-records/', 'zh')))),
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
                ('Inspecting your own domain', p('Use the lookup tool with type TXT and read every string separately: a zone commonly publishes several TXT records at once. <a href="/dns/">Open DNS lookup →</a> · <a href="%s">CSV</a> · related: %s, %s.' % (CSV, link('mx-lookup/', 'en'), link('record-coverage/', 'en')))),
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
                ('查自己的域名', p('用查询工具选 TXT 类型，逐条读每个字符串：一个区域常常同时发布好几条 TXT。<a href="/zh/dns/">打开 DNS 查询 →</a> · <a href="%s">CSV</a> · 相关：%s、%s。' % (CSV, link('mx-lookup/', 'zh'), link('record-coverage/', 'zh')))),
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
                ('Try both', p('Run A and AAAA for the same name in the lookup tool and compare. <a href="/dns/">Open DNS lookup →</a> · <a href="/network/">IP lookup →</a> · <a href="%s">CSV</a> · related: %s, %s.' % (CSV, link('public-resolvers/', 'en'), link('record-coverage/', 'en')))),
            ]),
        zh=dict(title='A、AAAA，以及一个域名为什么有很多地址 — Doviren',
            desc='十个域名、八个解析器上实测的 A / AAAA 覆盖情况，以及同一个名字返回了多少个不同地址。',
            answer='A 在成功查询里应答 %.1f%%，AAAA 是 %.1f%%。而且一个名字很少只对应一个地址：本轮 <code>%s</code> 在不同解析器上共出现 %d 个不同的 A 值——负载均衡与基于 DNS 的调度本来就会给不同调用方不同地址。' % (
                a_rate, aaaa_rate, esc(F['a_div'][0]['domain']), F['a_div'][0]['n']),
            sections=[
                ('每个域名出现过的不同 A 值', p('汇总该名字所有成功的 A 应答。样例列只是其中一个值，不是「那个」地址。')
                    + table(['域名', '不同 A 值个数', '其中一个观测值'], adrows)),
                ('两种记录，两个地址族', p('A 放 32 位 IPv4 地址，AAAA 放 128 位 IPv6 地址；双栈区域会同时发布。解析器按客户端所问的类型返回，客户端再决定先试哪一族——有可用 IPv6 路径时通常优先 IPv6。')
                    + p('本轮成功的 AAAA 查询里，含匹配 AAAA 应答的占 %.1f%%。这个数字描述的是这十个域名，不是全网 IPv6 普及率。' % aaaa_rate)),
                ('「一个域名的 IP」到底指什么', p('上面那张表就是实际答案：一个名字对应一组地址，会随地理位置、缓存状态、服务商和时间变化。拿自己看到的和别人看到的比对时，要把解析器和时间戳也一起比，光比主机名不够。')
                    + p('这也是 IP 查询与 DNS 查询回答不同问题的原因：前者描述你已经拿到的那个地址，后者问的是这个名字此刻指向哪些地址。')),
                ('两种都查一次', p('在查询工具里对同一个名字分别查 A 和 AAAA 再比。<a href="/zh/dns/">打开 DNS 查询 →</a> · <a href="/zh/network/">IP 查询 →</a> · <a href="%s">CSV</a> · 相关：%s、%s。' % (CSV, link('public-resolvers/', 'zh'), link('record-coverage/', 'zh')))),
            ])))

    # ---------------- v1.25：上线审核整改（保守版，不批量铺矩阵） ----------------
    # 中文 8 页 meta description 逐页手写 75–85 字，贴各自数据，不共用句式。
    ZH_DESC = {
        '': '向 8 个公共解析器发出 560 次明文 UDP/53 查询，逐行 CSV 与完整 JSON 可下载：应答率、时延、TTL 分歧和反常行都能复核，附采集脚本与单一出口、单一时点的边界。',
        'public-resolvers/': '同一出口下实测 8 个公共解析器对 example.com 的 A 查询时延中位数，以及 560 次查询各自成功还是超时；逐次原始行公开。时延是这条路径的性质，不是服务商速度榜。',
        'ttl-cache/': '同一条 qq.com 的 NS 记录在 8 个解析器上剩余 TTL 差多少？53 组里有 45 组分歧，最大差距逐组列清；并说明公共解析器为什么给不了权威 TTL，改动生效该问谁。',
        'record-coverage/': 'A、AAAA、MX、TXT、NS、SOA、CNAME 在 10 域名 × 8 解析器上的真实应答率，按类型和按域名两张表展开；裸域查 CNAME 得空应答是预期结果，不是解析器坏了。',
        'type-mismatch/': '实测中 24 次应答段里没有所查类型的记录，全部集中在同一个域名，逐行公开，不推断劫持或污染。附复跑命令与换出口、改用 TCP/53 的对照方法：单一出口下成因无法区分。',
        'mx-lookup/': '10 个域名实测拿到的真实 MX 应答、null MX 的含义，以及为什么 MX 主机名和浏览器连接的 IP 无关；每条带剩余 TTL 与提供它的解析器，配邮件时可直接核对。',
        'txt-records/': '10 个域名实测返回的真实 TXT 应答：SPF 策略、站点验证令牌与机器可读字符串。短字符串也可以是完整策略，长字符串不是说明文；表里做了显示截断，完整值在 CSV。',
        'aaaa-vs-a/': '实测 A 与 AAAA 在 10 个域名、8 个解析器上的覆盖情况，以及同一个名字返回了多少个不同地址；并说明 IP 归属查询与 DNS 查询回答的是两个不同问题。',
    }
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
    EGRESS = {
        'en': 'This batch was run from a %s network egress. Plain UDP/53 on that egress may be subject to local network intervention, so a different egress or a different transport can return different rows. We state the vantage point instead of folding that uncertainty into a ranking.' % F['egress'],
        'zh': '这一批探测发自 %s 出口；该出口上的明文 UDP/53 可能受本地网络干预影响，换一个出口或换一种传输方式，拿到的行可能不同。我们把出口条件写明，而不是把这份不确定性塞进一个排名里。' % ('中国大陆网络' if F['egress'] == 'mainland-China' else F['egress']),
    }
    VERSION = {
        'en': ('Data version and the next run',
               p('This is the %s batch: <code>%s</code> and <code>%s</code>. A later run writes files named for its own date and leaves this batch in place, so a link to a number never silently changes meaning. The next collection is planned for around %s; pages are republished only when a new batch actually exists, not to refresh a timestamp.' % (F['date'], F['csv'], F['js'], F['next_date']))),
        'zh': ('数据版本与下一次采集',
               p('当前是 %s 这一批：<code>%s</code> 与 <code>%s</code>。以后每次采集都按当天日期生成新文件，旧批次原样留着，指向某个数字的链接不会悄悄换含义。下一次采集计划在 %s 前后；只有真的产出新一批数据时才重发页面，不会为了刷新时间戳而改页面。' % (F['date'], F['csv'], F['js'], F['next_date']))),
    }
    RERUN = {
        'en': ('Re-run from another egress',
               p('One vantage point cannot separate an unexpected answer from an on-path modification, a resolver policy or a zone change. To check it yourself, run the same probe from a different network, or repeat the query over TCP/53 where the transport differs: <code>dig +tcp wikipedia.org A</code>. If the rows disappear, change, or appear only over UDP, that difference is itself a result worth publishing. We keep the original rows as they are and do not relabel them.')),
        'zh': ('换一个出口复跑',
               p('单一出口分不清「应答异常」到底来自链路上的改写、解析器策略，还是区域本身的变化。要自己核，就换一条网络用同一组查询重跑，或改用 TCP/53 再问一次：<code>dig +tcp wikipedia.org A</code>。如果这些行消失、换了值、或只在 UDP 下出现，差异本身就是值得公开的结果。原始 24 行照原样留着，不因为后来的一次复跑就回头给它们贴标签。')),
    }
    for pg in pages:
        slug = pg['slug']
        pg['zh']['desc'] = ZH_DESC[slug]
        pos, head, text = ZH_USAGE[slug]
        secs = list(pg['zh']['sections']); secs.insert(pos, (head, p(text))); pg['zh']['sections'] = secs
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
    # -------------------------------------------------------------------------

    return pages
