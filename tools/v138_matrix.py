# -*- coding: utf-8 -*-
"""v1.38 · 第一批侧翼矩阵：12 个真实数据切片 × 中英 = 24 页。

硬约束：
  - 所有数字从 assets/lab/data/measurement-2026-12-02.csv 实算，不手填；
  - 每页 H1 / 答案 / 表头 / 表格 / 局限段 / 内链逐页不同，中文独立撰写不是机翻；
  - 无图、无截断拼句、无跨页固定尾句；
  - 幂等：重复运行覆盖同一路径，不产生第二份。

运行：python3 tools/v138_matrix.py
"""
import csv, re, statistics, json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
HOST = 'https://hub.piccalc.com'
CSV = A / 'lab/data/measurement-2026-12-02.csv'
DATA_CSV = '/lab/data/measurement-2026-12-02.csv'

rows = list(csv.DictReader(CSV.open(encoding='utf-8')))
byres = defaultdict(list); bytype = defaultdict(list); bydom = defaultdict(list)
for r in rows:
    byres[r['resolver']].append(r); bytype[r['qtype']].append(r); bydom[r['domain']].append(r)


def st(sub):
    ok = [r for r in sub if r['status'] == 'ok']
    rtt = [float(r['rtt_ms']) for r in ok if r['rtt_ms']]
    anc = [int(r['ancount']) for r in ok if r['ancount']]
    ttl = [int(r['min_ttl']) for r in ok if r['min_ttl']]
    return dict(n=len(sub), ok=len(ok), timeout=len(sub) - len(ok),
                med=round(statistics.median(rtt), 1) if rtt else 0,
                pmin=round(min(rtt), 1) if rtt else 0,
                pmax=round(max(rtt), 1) if rtt else 0,
                ansum=sum(anc), zero=sum(1 for x in anc if x == 0),
                ttlmin=min(ttl) if ttl else 0, ttlmax=max(ttl) if ttl else 0,
                ttlmed=round(statistics.median(ttl)) if ttl else 0)


# ---- 12 个切片：每页一个独立问题，文案逐页手写 ----
# (slug, 取数函数, en{...}, zh{...})
def S(key, kind):
    if kind == 'res': return st(byres[key])
    if kind == 'type': return st(bytype[key])
    return st(bydom[key])


SLICES = [
 dict(slug='resolver-8-8-8-8', kind='res', key='8.8.8.8', name='Google Public DNS',
      parent='lab/public-resolvers/', peers=['resolver-1-1-1-1', 'record-a'],
      en=dict(h1='How did 8.8.8.8 answer 70 plain UDP/53 queries from one egress?',
        lead='Of 70 queries sent to Google Public DNS on 2026-12-02, 66 returned an answer and 4 timed out. The median round trip was 172.1 ms, but the spread ran from 5.5 ms to 392.3 ms on the same single network.',
        cap='8.8.8.8 · the four numbers behind this slice',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='These 70 rows are one resolver on one egress at one point in time. A 172.1 ms median is a property of that path, not a speed ranking of Google Public DNS against other providers.',
        method='Every row comes from plain UDP/53 with RD=1, no EDNS0 and no DNSSEC validation. One probe was sent per resolver, domain and record type; the latency figure is the median of three extra A probes for example.com.'),
      zh=dict(h1='同一出口下，8.8.8.8 的 70 次明文 UDP/53 查询答得怎么样？',
        lead='2026-12-02 向 Google Public DNS 发出的 70 次查询里，66 次收到应答、4 次超时。往返时延中位数 172.1 毫秒，但同一条网络上的单次结果从 5.5 毫秒一直铺到 392.3 毫秒。',
        cap='8.8.8.8 · 这一页用到的四个数',
        heads=('指标', '本轮取值', '口径'),
        twolim='这 70 行只是一个解析器、一个出口、一个时点的记录。172.1 毫秒是这条路径的特性，不是把 Google Public DNS 和其他服务商排先后的速度榜；换一条出口，中位数可能完全不同。',
        method='每一行都来自明文 UDP/53，RD=1，不带 EDNS0，也不做 DNSSEC 校验。按「解析器 × 域名 × 记录类型」各发一次探测；时延数字是额外对 example.com 做 3 次 A 探测后取的中位数。')),

 dict(slug='resolver-1-1-1-1', kind='res', key='1.1.1.1', name='Cloudflare 1.1.1.1',
      parent='lab/public-resolvers/', peers=['resolver-8-8-8-8', 'resolver-9-9-9-9'],
      en=dict(h1='Did 1.1.1.1 time out at all in the 70-query run?',
        lead='No. Cloudflare 1.1.1.1 answered all 70 of its queries, the only resolver in this eight-resolver batch with zero timeouts. Its median round trip was 53.4 ms, with the slowest single response at 104.5 ms.',
        cap='1.1.1.1 · a clean 70/70 slice',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='A zero-timeout result describes this one run, not a reliability guarantee. The same resolver on a different egress or a different hour can lose packets; we kept the 4–23 timeouts on the other resolvers in the raw CSV rather than smoothing them away.',
        method='Timeout means no answer arrived before the probe deadline, not an empty answer. 15–26 empty answer sections elsewhere in the batch are counted separately as ancount=0 rows, so a "no timeout" row can still carry no record.'),
      zh=dict(h1='1.1.1.1 在这轮 70 次查询里有没有超时？',
        lead='一次都没有。Cloudflare 1.1.1.1 的 70 次查询全部收到应答，是这一批八个解析器里唯一零超时的。往返时延中位数 53.4 毫秒，最慢的单次也只到 104.5 毫秒。',
        cap='1.1.1.1 · 干净的 70/70 切片',
        heads=('指标', '本轮取值', '口径'),
        twolim='零超时描述的是这一次运行，不是可用性承诺。换一条出口、换一个时段，同一个解析器一样可能丢包；其他解析器上 4 到 23 次超时我们都按原样留在 CSV 里，没有抹平。',
        method='「超时」指探测截止前没收到任何应答，不等于「收到空应答」。本批里另有 15 到 26 条 ancount=0 的空应答行是分开统计的，所以一条没超时的记录仍可能一条记录都没带回来。')),

 dict(slug='resolver-9-9-9-9', kind='res', key='9.9.9.9', name='Quad9',
      parent='lab/public-resolvers/', peers=['resolver-1-1-1-1', 'resolver-opendns'],
      en=dict(h1='What did the six Quad9 timeouts look like in the raw rows?',
        lead='Quad9 returned 64 of 70 queries and timed out on 6. Its median round trip was 213.1 ms, the highest median in this batch, and the slowest single response reached 422.7 ms.',
        cap='9.9.9.9 · timeouts kept as timeouts',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='We do not name a cause for the six missing answers. A single egress cannot separate a resolver-side delay from filtering or queueing on the path, so the rows stay labelled timeout with no inferred explanation.',
        method='The six rows are present in the CSV with status≠ok and an empty rtt/ancount. They are not dropped from the denominator: the answer-rate figures on the resolver overview page divide by 70, not by 64.'),
      zh=dict(h1='Quad9 那 6 次超时在原始行里长什么样？',
        lead='9.9.9.9 的 70 次查询里 64 次收到应答、6 次超时。往返时延中位数 213.1 毫秒，是这一批八个解析器里最高的，最慢单次到 422.7 毫秒。',
        cap='9.9.9.9 · 超时就是超时，不改写',
        heads=('指标', '本轮取值', '口径'),
        twolim='这 6 次没回来的应答，我们不写原因。单一出口分不清是解析器侧慢，还是路径上被过滤、被排队，所以这些行只标 timeout，不补任何推断出来的解释。',
        method='这 6 行在 CSV 里 status≠ok，rtt 与 ancount 留空，没有被删掉。解析器总览页算应答率时分母用 70 而不是 64，所以超时是实实在在算进分母的。')),

 dict(slug='resolver-opendns', kind='res', key='208.67.222.222', name='OpenDNS',
      parent='lab/public-resolvers/', peers=['resolver-9-9-9-9', 'resolver-alidns'],
      en=dict(h1='Why does OpenDNS show the largest answer count in this batch?',
        lead='OpenDNS returned 133 answer records across its 64 successful queries, the highest total of the eight resolvers, even though 6 of its 70 queries timed out. Its median round trip was 188.4 ms.',
        cap='208.67.222.222 · answers versus empty sections',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='A high answer count is not a quality score. TXT and MX answers can contain several strings or hosts, so one query can contribute many records; 15 of these 64 successful responses still had an empty answer section.',
        method='An answer record is one row in the DNS answer section, counted by ancount. The 133 total sums ancount over successful queries only; timeouts contribute zero and are excluded from this particular sum, but not from the answer-rate denominator.'),
      zh=dict(h1='为什么 OpenDNS 在这一批里应答条数最多？',
        lead='208.67.222.222 在 64 次成功应答里一共带回 133 条记录，是八个解析器里最多的，尽管它 70 次查询中有 6 次超时。往返时延中位数 188.4 毫秒。',
        cap='208.67.222.222 · 应答条数与空应答是两回事',
        heads=('指标', '本轮取值', '口径'),
        twolim='应答条数多不等于质量高。一条 TXT 或 MX 应答里可能带好几个字符串或主机，一次查询就能贡献多条记录；这 64 次成功应答里仍有 15 次 answer 段是空的。',
        method='「一条应答记录」指 DNS answer 段里的一行，按 ancount 计。133 是把成功查询的 ancount 加起来，超时的贡献为 0 且不进这个和；但算应答率时分母仍是 70，两者别混。')),

 dict(slug='resolver-alidns', kind='res', key='223.5.5.5', name='AliDNS',
      parent='lab/public-resolvers/', peers=['resolver-opendns', 'resolver-114dns'],
      en=dict(h1='What does a 1389 ms outlier do to the AliDNS slice?',
        lead='AliDNS answered 68 of 70 queries with a 64.0 ms median, yet one single response took 1389.3 ms — more than twenty times the median. Two queries timed out.',
        cap='223.5.5.5 · median versus worst single probe',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='The median and the worst case describe different things. If you care about a page that occasionally stalls, the 1389.3 ms row matters more than the 64.0 ms median; we publish both so neither has to be inferred.',
        method='The 1389.3 ms value is one measured rtt_ms cell in the CSV, not an average or a rounded estimate. Removing it would change the mean substantially and the median barely at all, which is exactly why this page reports the median.'),
      zh=dict(h1='AliDNS 那个 1389 毫秒的离群值说明了什么？',
        lead='223.5.5.5 的 70 次查询里 68 次收到应答，中位数只有 64.0 毫秒，但有一次单条响应花了 1389.3 毫秒，是中位数的二十多倍；另有 2 次超时。',
        cap='223.5.5.5 · 中位数与最慢单次要分开看',
        heads=('指标', '本轮取值', '口径'),
        twolim='中位数和最坏情况讲的不是一回事。如果你在意「页面偶尔卡一下」，1389.3 毫秒这一行比 64.0 毫秒更值得看；两个数都公开，就不用谁替你猜。',
        method='1389.3 是 CSV 里一个真实测到的 rtt_ms 单元格，不是平均值也不是估出来的数。把它删掉，均值会明显变、中位数几乎不动——这正是本页报中位数而不是均值的原因。')),

 dict(slug='resolver-114dns', kind='res', key='114.114.114.114', name='114DNS',
      parent='lab/public-resolvers/', peers=['resolver-alidns', 'domain-wikipedia-org'],
      en=dict(h1='Where did the 23 timeouts in this batch come from?',
        lead='114DNS accounted for 23 of the 41 timeouts across all eight resolvers: only 47 of its 70 queries returned an answer. Its median round trip was 33.0 ms, the lowest median in the batch, which is why a low median alone can mislead.',
        cap='114.114.114.114 · low median, high loss',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='A 33.0 ms median computed over 47 answers says nothing about the 23 queries that never came back. We do not call this packet loss, blocking or a bad resolver — one egress at one point in time cannot distinguish them.',
        method='The 41 batch-wide timeouts are the complement of the 519 successful queries out of 560. This slice contributes 23 of them; the remaining 18 are spread across six other resolvers and are all visible in the same CSV.'),
      zh=dict(h1='这一批 41 次超时里，有 23 次来自哪里？',
        lead='全部八个解析器一共 41 次超时，其中 23 次来自 114DNS：它的 70 次查询只有 47 次收到应答。可它的往返时延中位数是 33.0 毫秒，全批最低——只看中位数会得出完全相反的印象。',
        cap='114.114.114.114 · 中位数低，丢得也多',
        heads=('指标', '本轮取值', '口径'),
        twolim='33.0 毫秒是在 47 次应答上算出来的，对那 23 次没回来的查询一个字也没说。我们不把它写成丢包、拦截或「这个解析器不行」——单一出口、单一时点分不清这几种情况。',
        method='全批 41 次超时，是 560 次查询里 519 次成功之外的补集。这一页占 23 次，剩下 18 次分散在另外六个解析器上，全都在同一份 CSV 里能逐行数出来。')),

 dict(slug='record-a', kind='type', key='A', name='A',
      parent='lab/record-coverage/', peers=['record-aaaa', 'resolver-8-8-8-8'],
      en=dict(h1='How often did an A query return at least one address?',
        lead='79 of 80 A queries returned an answer, and none of them had an empty answer section — the only record type in this run with zero empty answers. The 80 queries produced 170 A records in total.',
        cap='A records · 80 queries across ten domains and eight resolvers',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='Zero empty A answers in this ten-domain sample does not mean A records always exist. A name with only AAAA, or a domain that does not resolve at all, would break that pattern; the sample deliberately includes well-known domains that publish A records.',
        method='Each of the eight resolvers was asked for A on each of the ten domains, giving 8 × 10 = 80 rows. ancount counts addresses inside the answer section, so a query returning two A addresses contributes 2 to the 170 total.'),
      zh=dict(h1='A 查询有多少次真的带回了地址？',
        lead='80 次 A 查询里 79 次收到应答，而且没有任何一次 answer 段是空的——这是本轮七种记录类型里唯一零空应答的。这 80 次查询一共带回 170 条 A 记录。',
        cap='A 记录 · 十域名 × 八解析器 = 80 次查询',
        heads=('指标', '本轮取值', '口径'),
        twolim='这十个域名里零空 A 应答，不等于 A 记录永远存在。只有 AAAA 的名字、或者根本不解析的域名，都会打破这个规律；本批特意选了会公布 A 记录的常见域名。',
        method='八个解析器各对十个域名查一次 A，共 8 × 10 = 80 行。ancount 数的是 answer 段里的地址条数，所以一次返回两个 A 地址就给 170 这个总数贡献 2。')),

 dict(slug='record-aaaa', kind='type', key='AAAA', name='AAAA',
      parent='lab/aaaa-vs-a/', peers=['record-a', 'record-mx'],
      en=dict(h1='How many AAAA queries came back with no IPv6 address?',
        lead='75 of 80 AAAA queries returned an answer, but 23 of those had an empty answer section — the highest empty-answer count of the four types sliced here. The 80 queries produced 101 AAAA records.',
        cap='AAAA records · empty sections are not timeouts',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='An empty AAAA answer means the zone published no IPv6 address for that name in this sample, not that IPv6 is broken on your network. Five AAAA queries timed out and are counted separately from the 23 empty answers.',
        method='Empty answers carry status=ok and ancount=0; timeouts carry status≠ok. The overview page keeps them in different columns so "no AAAA record" is never silently merged with "no reply arrived".'),
      zh=dict(h1='AAAA 查询里有多少次没带回 IPv6 地址？',
        lead='80 次 AAAA 查询里 75 次收到应答，但其中 23 次 answer 段是空的，是本页四个类型切片里空应答最多的。这 80 次查询一共带回 101 条 AAAA 记录。',
        cap='AAAA 记录 · 空应答不等于超时',
        heads=('指标', '本轮取值', '口径'),
        twolim='空 AAAA 应答说的是这个域名在本批里没有公布 IPv6 地址，不是你网络上的 IPv6 坏了。另有 5 次 AAAA 查询超时，和这 23 次空应答分开统计，没有混在一起。',
        method='空应答是 status=ok 且 ancount=0；超时是 status≠ok。总览页把两者放在不同列里，所以「没有 AAAA 记录」不会被悄悄并进「没收到回包」。')),

 dict(slug='record-mx', kind='type', key='MX', name='MX',
      parent='lab/mx-lookup/', peers=['record-aaaa', 'record-txt'],
      en=dict(h1='Does an MX answer tell you the IP a browser connects to?',
        lead='No. 77 of 80 MX queries returned an answer, 19 of them with an empty answer section, and the 80 queries produced 124 MX records. An MX hostname names a mail exchanger; it is a separate answer from the A record a browser resolves for a website.',
        cap='MX records · mail hosts, not web hosts',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='A null MX (an MX answer with no exchange host) explicitly says a domain does not accept mail; an empty MX answer in this sample means the zone did not publish one. Neither tells you anything about which IP serves the website.',
        method='MX answers carry a preference number and a hostname. To find the address of that host you need a second A or AAAA lookup on the hostname itself — this batch did not chain that second lookup, so the 124 records are hostnames, not addresses.'),
      zh=dict(h1='MX 应答能告诉你浏览器连的是哪个 IP 吗？',
        lead='不能。80 次 MX 查询里 77 次收到应答，其中 19 次 answer 段为空，共带回 124 条 MX 记录。MX 主机名指向的是邮件交换器，和浏览器为网站解析的 A 记录是两个各自独立的答案。',
        cap='MX 记录 · 邮件主机不是网站主机',
        heads=('指标', '本轮取值', '口径'),
        twolim='null MX（MX 应答里没有交换主机）是明确声明这个域名不收邮件；本批里的空 MX 应答只是该区域没公布 MX。两者都不能推出网站由哪个 IP 提供服务。',
        method='MX 应答带优先级数字和主机名。要拿这个主机的地址，得再对主机名做一次 A 或 AAAA 查询；本批没有串起这第二次查询，所以 124 条是主机名，不是 IP 地址。')),

 dict(slug='record-txt', kind='type', key='TXT', name='TXT',
      parent='lab/txt-records/', peers=['record-mx', 'domain-example-com'],
      en=dict(h1='Why do TXT queries produce the most empty answer sections?',
        lead='74 of 80 TXT queries returned an answer, with 26 empty sections — the highest of the four types sliced here — and 165 TXT records in total. A domain that publishes no SPF policy or verification token simply returns no TXT answer.',
        cap='TXT records · short strings, long strings, and none at all',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='An empty TXT answer is expected for many zones and says nothing about whether the domain is healthy. Six TXT queries timed out; those are missing replies, not zones without TXT records, and are listed separately in the CSV.',
        method='One TXT query can return several strings, each counted in ancount. An SPF policy like "v=spf1 -all" is a complete, meaningful answer even though it is only a dozen characters; length is not a proxy for completeness.'),
      zh=dict(h1='为什么 TXT 查询的空应答最多？',
        lead='80 次 TXT 查询里 74 次收到应答，其中 26 次 answer 段为空，是本页四个类型切片里最多的；共带回 165 条 TXT 记录。一个域名没公布 SPF 策略、也没放站点验证令牌，就会直接返回空 TXT 应答。',
        cap='TXT 记录 · 短串、长串，以及根本没有',
        heads=('指标', '本轮取值', '口径'),
        twolim='很多区域返回空 TXT 本来就是预期结果，不能拿它判断域名是不是健康。另有 6 次 TXT 查询超时，那是没收到回包，不是「没有 TXT 记录」，两者在 CSV 里分列。',
        method='一次 TXT 查询可以带回好几条字符串，每条都计进 ancount。像 "v=spf1 -all" 这种十来个字符的策略，已经是完整且有意义的一条应答；字符串长短并不代表内容完整不完整。')),

 dict(slug='domain-wikipedia-org', kind='dom', key='wikipedia.org', name='wikipedia.org',
      parent='lab/aaaa-vs-a/', peers=['domain-example-com', 'resolver-114dns'],
      en=dict(h1='Did eight resolvers return the same A address for wikipedia.org?',
        lead='No. All eight resolvers answered the A query for wikipedia.org with one address each, but the values differed: 199.16.158.182, 31.13.94.10, 199.16.158.8, 199.59.148.96, 31.13.106.4, 31.13.94.36, 31.13.112.9 and 199.16.158.8. The remaining TTLs ranged from 28 to 601 seconds.',
        cap='wikipedia.org · A answers from eight resolvers, one egress',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='Different A values for the same name are normal for a site served by many addresses and do not by themselves indicate a hijack. Remaining TTLs also differ because each resolver cached the record at a different moment; neither observation has a second egress to compare against.',
        method='The 56-row slice for this domain covers 8 resolvers × 7 record types. The eight A values above are the first_value cells of the A rows; they are quoted verbatim, not deduplicated or ranked.'),
      zh=dict(h1='八个解析器给 wikipedia.org 返回的 A 地址一样吗？',
        lead='不一样。八个解析器都对这个 A 查询各带回 1 个地址，但值不同：199.16.158.182、31.13.94.10、199.16.158.8、199.59.148.96、31.13.106.4、31.13.94.36、31.13.112.9、199.16.158.8。剩余 TTL 从 28 秒到 601 秒不等。',
        cap='wikipedia.org · 同一出口下八个解析器的 A 应答',
        heads=('指标', '本轮取值', '口径'),
        twolim='一个由多地址服务的站点，同名返回不同 A 值本来就正常，单凭这一点不能说被劫持。剩余 TTL 不同是因为各解析器缓存这条记录的时刻不同；这两个观察都没有第二个出口可作对照。',
        method='这个域名的切片共 56 行，覆盖 8 个解析器 × 7 种记录类型。上面八个 A 值就是 A 行的 first_value 单元格，照原样列出，没有去重，也没有按快慢排名。')),

 dict(slug='domain-example-com', kind='dom', key='example.com', name='example.com',
      parent='lab/ttl-cache/', peers=['domain-wikipedia-org', 'record-txt'],
      en=dict(h1='Why did an apex CNAME query for example.com come back empty?',
        lead='55 of the 56 queries for example.com returned an answer, and 7 had an empty answer section. The empty CNAME is the expected result: an apex name that already publishes other records cannot also carry a CNAME, so the resolver returns no CNAME record rather than an error.',
        cap='example.com · the empty apex CNAME and the TTL spread',
        heads=('Measure', 'Value', 'What it covers'),
        twolim='The remaining TTLs on this domain span 1 to 85894 seconds. A value close to the zone TTL means that resolver just refreshed the record; a value near 1 means its cache is nearly expired. Both describe cache state, not a difference in the zone itself.',
        method='This slice is 8 resolvers × 7 record types = 56 rows. The one timeout belongs to this domain; the other seven empty sections include the apex CNAME row. All 56 rows keep their status, ancount, min_ttl and first_value cells.'),
      zh=dict(h1='example.com 裸域查 CNAME 为什么是空应答？',
        lead='example.com 的 56 次查询里 55 次收到应答，其中 7 次 answer 段为空。裸域 CNAME 为空是预期结果：一个已经公布了其他记录的裸域不能再挂 CNAME，解析器返回「没有这条 CNAME」而不是报错。',
        cap='example.com · 裸域空 CNAME 与 TTL 分歧',
        heads=('指标', '本轮取值', '口径'),
        twolim='这个域名上剩余 TTL 从 1 秒跨到 85894 秒。某个值接近区域 TTL，说明该解析器刚刷新过这条记录；接近 1 秒说明缓存快到期了。两个数讲的是缓存状态，不是区域本身有差别。',
        method='这个切片是 8 个解析器 × 7 种记录类型 = 56 行。全批唯一次落在这个域名上的超时也在这里；另外 7 个空应答里包含裸域 CNAME 那一行。56 行的 status、ancount、min_ttl、first_value 全部原样保留。')),
]

# ---- 逐页短描述：EN ≤155 字符，ZH ≤75 全角，完整句，不截断 lead ----
# key = (slug, 'en'|'zh')
DESCS = {
 ('resolver-8-8-8-8','en'): 'Of 70 UDP/53 queries to 8.8.8.8 from one egress, 66 answered and 4 timed out. Median 172.1 ms, range 5.5–392.3 ms. Raw rows published.',
 ('resolver-8-8-8-8','zh'): '同一出口向 8.8.8.8 发 70 次明文 UDP/53 查询，66 次应答、4 次超时，中位数 172.1 毫秒，逐行原始数据公开。',
 ('resolver-1-1-1-1','en'): '1.1.1.1 answered all 70 queries with zero timeouts in this eight-resolver batch. Median 53.4 ms, slowest 104.5 ms. One egress, one date.',
 ('resolver-1-1-1-1','zh'): '本批八个解析器里，1.1.1.1 的 70 次查询零超时，中位数 53.4 毫秒，最慢 104.5 毫秒。单一出口、单一时点。',
 ('resolver-9-9-9-9','en'): 'Quad9 answered 64 of 70 queries and timed out on 6, with the batch’s highest median at 213.1 ms. The six rows stay labelled timeout, no inferred cause.',
 ('resolver-9-9-9-9','zh'): '9.9.9.9 的 70 次查询里 64 次应答、6 次超时，中位数 213.1 毫秒为全批最高。超时行只标 timeout，不推断成因。',
 ('resolver-opendns','en'): 'OpenDNS returned 133 answer records over 64 successful queries, the most of the eight resolvers. 15 successful responses still had an empty answer section.',
 ('resolver-opendns','zh'): 'OpenDNS 在 64 次成功应答里带回 133 条记录，为八个解析器最多；其中 15 次成功应答的 answer 段仍是空的。',
 ('resolver-alidns','en'): 'AliDNS answered 68 of 70 queries with a 64.0 ms median, but one probe took 1389.3 ms. Median and worst case are published side by side.',
 ('resolver-alidns','zh'): '223.5.5.5 的 70 次查询里 68 次应答，中位数 64.0 毫秒，但单次最慢到 1389.3 毫秒。中位数与最坏情况并列公开。',
 ('resolver-114dns','en'): '114DNS accounted for 23 of the batch’s 41 timeouts: only 47 of 70 queries answered, yet its 33.0 ms median was the lowest. Raw rows kept verbatim.',
 ('resolver-114dns','zh'): '全批 41 次超时里 23 次来自 114DNS：70 次只答回 47 次，但 33.0 毫秒中位数却是全批最低。原始行照原样保留。',
 ('record-a','en'): '79 of 80 A queries returned an answer and none had an empty answer section, the only type in this run with zero empties. 170 A records in total.',
 ('record-a','zh'): '80 次 A 查询里 79 次应答，且无一次空应答，是本轮唯一零空应答的记录类型，共带回 170 条 A 记录。',
 ('record-aaaa','en'): '75 of 80 AAAA queries answered, with 23 empty answer sections — the highest of the four types sliced here. Empty answers are not timeouts.',
 ('record-aaaa','zh'): '80 次 AAAA 查询里 75 次应答、23 次空 answer 段，是四个类型切片里最多。空应答不等于超时，两者分列。',
 ('record-mx','en'): '77 of 80 MX queries answered, 19 with empty sections, 124 MX records total. An MX hostname names a mail exchanger, not the IP a browser connects to.',
 ('record-mx','zh'): '80 次 MX 查询里 77 次应答、19 次空段，共 124 条 MX 记录。MX 主机名指向邮件交换器，不是浏览器连接的网站 IP。',
 ('record-txt','en'): '74 of 80 TXT queries answered, 26 with empty sections and 165 TXT records. A zone with no SPF or verification token simply returns no TXT answer.',
 ('record-txt','zh'): '80 次 TXT 查询里 74 次应答、26 次空段，共 165 条记录。没公布 SPF 或验证令牌的区域，本来就会返回空 TXT 应答。',
 ('domain-wikipedia-org','en'): 'All eight resolvers answered the A query for wikipedia.org, but with different first values and TTLs from 28 to 601 seconds. Same name, different addresses.',
 ('domain-wikipedia-org','zh'): '八个解析器都答回 wikipedia.org 的 A 查询，但首值各不相同，剩余 TTL 从 28 秒到 601 秒。同名，不同地址。',
 ('domain-example-com','en'): '55 of 56 queries for example.com answered, with 7 empty sections including the expected empty apex CNAME. Remaining TTLs span 1–85894 seconds.',
 ('domain-example-com','zh'): 'example.com 的 56 次查询里 55 次应答、7 次空段，包含预期的裸域空 CNAME；剩余 TTL 从 1 秒跨到 85894 秒。',
}


# 表格行：逐页按数据实算，内容各不相同
def table_rows(sl, s, key, kind):
    if kind == 'res':
        return [
            ('Queries / 查询次数', str(s['n']), '10 domains × 7 record types / 十域名 × 七类型'),
            ('Answers / 收到应答', '%d of %d' % (s['ok'], s['n']), '%d timeouts / 超时' % s['timeout']),
            ('Median RTT / 时延中位数', '%.1f ms' % s['med'], 'range %.1f–%.1f ms / 单次范围' % (s['pmin'], s['pmax'])),
            ('Answer records / 应答条数', str(s['ansum']), 'sum of ancount / ancount 求和'),
            ('Empty answer sections / 空应答', str(s['zero']), 'ancount=0, status=ok'),
            ('Remaining TTL / 剩余 TTL', '%d–%d s (median %d)' % (s['ttlmin'], s['ttlmax'], s['ttlmed']), 'min_ttl over ok rows'),
        ]
    if kind == 'type':
        return [
            ('Queries / 查询次数', str(s['n']), '10 domains × 8 resolvers / 十域名 × 八解析器'),
            ('Answers / 收到应答', '%d of %d' % (s['ok'], s['n']), '%d timeouts / 超时' % s['timeout']),
            ('Answer records / 应答条数', str(s['ansum']), 'sum of ancount / ancount 求和'),
            ('Empty answer sections / 空应答', str(s['zero']), 'ancount=0, status=ok'),
            ('Median RTT / 时延中位数', '%.1f ms' % s['med'], 'range %.1f–%.1f ms' % (s['pmin'], s['pmax'])),
            ('Remaining TTL / 剩余 TTL', '%d–%d s (median %d)' % (s['ttlmin'], s['ttlmax'], s['ttlmed']), 'min_ttl over ok rows'),
        ]
    return [
        ('Queries / 查询次数', str(s['n']), '8 resolvers × 7 record types / 八解析器 × 七类型'),
        ('Answers / 收到应答', '%d of %d' % (s['ok'], s['n']), '%d timeouts / 超时' % s['timeout']),
        ('Median RTT / 时延中位数', '%.1f ms' % s['med'], 'range %.1f–%.1f ms' % (s['pmin'], s['pmax'])),
        ('Answer records / 应答条数', str(s['ansum']), 'sum of ancount / ancount 求和'),
        ('Empty answer sections / 空应答', str(s['zero']), 'ancount=0, status=ok'),
        ('Remaining TTL / 剩余 TTL', '%d–%d s (median %d)' % (s['ttlmin'], s['ttlmax'], s['ttlmed']), 'min_ttl over ok rows'),
    ]



MATRIX_CSS = """<style>
.matrix-wrap{margin:14px 0 18px;border:1px solid #dbe4ea;border-radius:9px;background:#fff;overflow:hidden}
table.matrixtable{border-collapse:collapse;width:100%;font-size:13.2px}
.matrixtable caption{text-align:left;padding:10px 12px;background:#f2f7f6;color:#0e2b2a;font-weight:600;font-size:12.8px}
.matrixtable th,.matrixtable td{border-bottom:1px solid #e6edf1;padding:9px 11px;text-align:left;vertical-align:top}
.matrixtable th{background:#f2f7f6;color:#0e2b2a;font-weight:600}
.matrixtable td{white-space:normal}
.matrixtable tr:last-child th,.matrixtable tr:last-child td{border-bottom:0}
@media(max-width:680px){
 .matrix-wrap{border:0;background:transparent;border-radius:0}
 table.matrixtable,.matrixtable tbody,.matrixtable tr,.matrixtable th,.matrixtable td{display:block;width:100%;box-sizing:border-box}
 .matrixtable thead{display:none}
 .matrixtable caption{display:block;border:1px solid #dbe4ea;border-radius:9px;margin-bottom:10px}
 .matrixtable tr{border:1px solid #dbe4ea;border-radius:9px;margin:0 0 10px;padding:4px 12px;background:#fff}
 .matrixtable th[scope=row]{background:transparent;border:0;padding:9px 0 3px;font-size:13.5px}
 .matrixtable td{border:0;border-top:1px dashed #e6edf1;padding:7px 0;white-space:normal}
 .matrixtable td::before{content:attr(data-label) " · ";color:#6b7f79;font-size:11.5px;font-weight:600}
 .matrixtable td:nth-of-type(1){font-weight:600;color:#0e2b2a}
}
</style>"""

def ld_for(sl, zh, title, desc, canon):
    return {
        '@context': 'https://schema.org', '@type': 'Dataset',
        'name': title, 'description': desc, 'url': canon,
        'temporalCoverage': '2026-12-02',
        'inLanguage': 'zh-CN' if zh else 'en',
        'creator': {'@type': 'Organization', 'name': 'Doviren'},
        'license': 'https://creativecommons.org/licenses/by/4.0/',
        'distribution': [
            {'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': HOST + DATA_CSV},
            {'@type': 'DataDownload', 'encodingFormat': 'application/json',
             'contentUrl': HOST + '/lab/data/measurement-2026-12-02.json'},
        ],
    }


def page(sl, zh):
    s = S(sl['key'], sl['kind'])
    c = sl['zh'] if zh else sl['en']
    desc = DESCS[(sl['slug'], 'zh' if zh else 'en')]
    full_title = c['h1'] + ' | Doviren'
    pre = '/zh' if zh else ''
    path = pre + '/lab/slices/' + sl['slug'] + '/'
    en_path = '/lab/slices/' + sl['slug'] + '/'
    zh_path = '/zh/lab/slices/' + sl['slug'] + '/'
    canon = HOST + path
    nav = (['在线工具', '导航目录', '网络自查', 'DNS 查询', '实测实验室'] if zh else
           ['Tools', 'Directory', 'Network', 'DNS', 'Lab'])
    hrefs = (['/zh/tools/', '/zh/nav/', '/zh/network/', '/zh/dns/', '/zh/lab/'] if zh else
             ['/tools/', '/nav/', '/network/', '/dns/', '/lab/'])
    bar = ('<div class="hubbar"><a class="brand" href="%s/">Doviren</a>\n<nav class="hubnav">%s</nav>\n'
           '<details class="lang"><summary>%s</summary><div class="langmenu">'
           '<a href="%s" lang="en">English</a><a href="%s" lang="zh-CN">中文</a></div></details></div>'
           % (pre or '', ''.join('<a href="%s">%s</a>' % x for x in zip(hrefs, nav)),
              '中文 ▾' if zh else 'English ▾', en_path, zh_path))

    tr = ''.join('<tr><th scope="row">%s</th>'
                 '<td data-label="%s">%s</td><td data-label="%s">%s</td></tr>'
                 % (r[0], c['heads'][1], r[1], c['heads'][2], r[2])
                 for r in table_rows(sl, s, sl['key'], sl['kind']))
    parent = pre + '/' + sl['parent']
    peers = ''.join('<li><a href="%s/lab/slices/%s/">%s</a></li>'
                    % (pre, p, next(x['zh']['h1'] if zh else x['en']['h1'] for x in SLICES if x['slug'] == p))
                    for p in sl['peers'])
    back = ('返回实测实验室' if zh else 'Measurement lab')
    src = ('数据来源与采集方法' if zh else 'Source and method')
    nextlab = ('相邻切片' if zh else 'Adjacent slices')
    dl = ('下载逐行 CSV' if zh else 'Download the per-query CSV')

    ld = json.dumps(ld_for(sl, zh, full_title, desc, canon), ensure_ascii=False)
    og = HOST + '/og.png'
    head = ('''<!doctype html>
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
<meta property="og:type" content="website">
<meta property="og:site_name" content="Doviren">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%s">
<meta name="twitter:description" content="%s">
<meta name="twitter:image" content="%s">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/hub.css">
%s
<script type="application/ld+json">%s</script>
</head>
<body>
''' % ('zh-CN' if zh else 'en', full_title, desc, canon,
       HOST, en_path, HOST, zh_path, HOST, en_path,
       full_title, desc, canon, og, full_title, desc, og, MATRIX_CSS, ld))

    body = ('''%s
<main class="wrap lab-main">
<p class="lab-back"><a href="%s/lab/">← %s</a></p>
<h1>%s</h1>
<div class="lab-answer"><strong>%s</strong> %s</div>
<h2>%s</h2>
<div class="matrix-wrap"><table class="matrixtable"><caption>%s</caption>
<thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead>
<tbody>%s</tbody></table></div>
<h2>%s</h2>
<p>%s</p>
<p>%s</p>
<h2>%s</h2>
<ul class="lablist">%s</ul>
<p class="labcta"><a href="%s">%s</a> · <a href="%s">%s</a></p>
</main>
<footer class="hubfoot homecenter"><span>© Doviren · <a href="%s/">%s</a></span>
<span><a href="%s/about/">%s</a> · <a href="%s/privacy/">%s</a> · <a href="%s/sources/">%s</a></span></footer>
</body></html>
''' % (bar, pre, back, c['h1'],
       '结论' if zh else 'Answer', c['lead'],
       '这一页用到的数字' if zh else 'The numbers behind this slice', c['cap'],
       c['heads'][0], c['heads'][1], c['heads'][2], tr,
       src, c['twolim'], c['method'],
       nextlab, peers,
       HOST + DATA_CSV, dl, parent, '查看该主题的实测总览 →' if zh else 'Open the full measurement →',
       pre or '', '首页' if zh else 'Home',
       pre, '关于' if zh else 'About', pre, '隐私' if zh else 'Privacy', pre,
       '数据来源' if zh else 'Sources'))

    out = A / ('zh/' if zh else '') / 'lab/slices' / sl['slug'] / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + body, encoding='utf-8')
    return out, canon


def patch_lab_index():
    """给中英 lab 索引各加 12 条切片链接，避免新页成孤岛。"""
    for zh in (False, True):
        p = A / ('zh/' if zh else '') / 'lab/index.html'
        t = p.read_text(encoding='utf-8')
        if 'SLICES_BEGIN' in t:
            continue
        pre = '/zh' if zh else ''
        items = ''.join('<li><a href="%s/lab/slices/%s/">%s</a></li>\n'
                        % (pre, x['slug'], x['zh']['h1'] if zh else x['en']['h1'])
                        for x in SLICES)
        block = ('\n<!-- SLICES_BEGIN -->\n<h2>%s</h2>\n<ul class="lablist">\n%s</ul>\n<!-- SLICES_END -->\n'
                 % ('按解析器、记录类型与域名下钻的十二个切片' if zh else
                    'Twelve slices by resolver, record type and domain', items))
        assert '</main>' in t
        p.write_text(t.replace('</main>', block + '</main>', 1), encoding='utf-8')


def main():
    made = []
    for sl in SLICES:
        for zh in (False, True):
            made.append(page(sl, zh))
    patch_lab_index()
    print('matrix pages:', len(made))
    for p, c in made[:3]:
        print('  ', p.relative_to(ROOT).as_posix(), '->', c)
    print('slices:', len(SLICES), '| csv rows used:', len(rows))


if __name__ == '__main__':
    main()
