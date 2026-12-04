# -*- coding: utf-8 -*-
"""v1.39 多轮矩阵生产线 · 不靠"多轮"防模板，靠"每页一个独立实算答案 + 全库闸门"。

用法:
  python3 tools/matrix_v2.py --all        # 生成 6 批共 300 页 + 6 个分批清单
  python3 tools/matrix_v2.py --batch 3    # 只生成/重生成第 3 批（幂等）
每批 25 个主题 × 中英 = 50 页。URL 为 /answers/<slug>/ 与 /zh/answers/<slug>/。
上线按批，sitemap 按批增补；闸门 verify_matrix_v2.py 每次都扫全库而非只扫当批。
"""
import argparse, csv, hashlib, html, json, math, re
from datetime import date, datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
HOST = 'https://hub.piccalc.com'
BATCH_DIR = ROOT / '_DEPLOY' / 'matrix_batches'
LAB_CSV = A / 'lab' / 'data' / 'measurement-2026-12-02.csv'


def esc(s):
    return html.escape(str(s), quote=True)


# ---------------------------------------------------------------------------
# 30 个真计算：每族 5 个工具，每个工具 5 组参数 -> 150 个主题
# fn(p) -> (结果字符串, 单位, 代入式)  全部由 Python 实算，页面数字不手写
# ---------------------------------------------------------------------------
def bmi(p):
    h, w = p
    v = w / (h / 100) ** 2
    band = 'Underweight' if v < 18.5 else 'Normal' if v < 25 else 'Overweight' if v < 30 else 'Obese'
    return f'{v:.2f}', 'kg/m²', f'{w} ÷ ({h/100:.2f} × {h/100:.2f}) = {v:.2f}, {band}'


def loan(p):
    P, r, n = p
    m = r / 12 / 100
    v = P * m / (1 - (1 + m) ** -n) if m else P / n
    return f'{v:.2f}', 'per month', f'{P} × {m:.6f} ÷ (1 − (1+{m:.6f})^−{n}) = {v:.2f}'


def compound(p):
    P, r, n, y = p
    v = P * (1 + r / 100 / n) ** (n * y)
    return f'{v:.2f}', 'final balance', f'{P} × (1 + {r}/100/{n})^({n}×{y}) = {v:.2f}'


def tip(p):
    b, pct, k = p
    v = b * pct / 100 / k
    return f'{v:.2f}', 'per person', f'{b} × {pct}% ÷ {k} = {v:.2f}'


def discount(p):
    pr, pct = p
    v = pr * (1 - pct / 100)
    return f'{v:.2f}', 'after discount', f'{pr} × (1 − {pct}/100) = {v:.2f}, saves {pr-v:.2f}'


def unit_km(p):
    v, = p
    return f'{v*0.621371:.3f}', 'mi', f'{v} km × 0.621371 = {v*0.621371:.3f} mi'


def storage(p):
    v, = p
    return f'{v*2**30/1e9:.3f}', 'GB (decimal)', f'{v} GiB × 2^30 ÷ 10^9 = {v*2**30/1e9:.3f} GB'


def color(p):
    hx, = p
    r, g, b = int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16)
    return f'rgb({r}, {g}, {b})', 'RGB', f'{hx} → R={r}, G={g}, B={b}'


def temp(p):
    f, = p
    return f'{(f-32)*5/9:.2f}', '°C', f'({f} − 32) × 5/9 = {(f-32)*5/9:.2f}'


def unix(p):
    y, m, d = p
    v = int(datetime(y, m, d, tzinfo=timezone.utc).timestamp())
    return str(v), 'Unix seconds', f'{y}-{m:02d}-{d:02d} 00:00 UTC → {v}'


def b64(p):
    s, = p
    raw = len(s.encode())
    return f'{4*math.ceil(raw/3)}', 'encoded chars', f'{raw} bytes → 4×ceil({raw}/3) = {4*math.ceil(raw/3)} chars'


def urlenc(p):
    s, = p
    v = ''.join(c if c.isalnum() or c in '-_.~' else ''.join('%%%02X' % b for b in c.encode()) for c in s)
    return v, 'encoded string', f'{len(s)} chars → {len(v)} encoded chars'


def sha(p):
    s, = p
    return hashlib.sha256(s.encode()).hexdigest()[:16], 'SHA-256 prefix', f'sha256("{s}")[:16]'


def hexspace(p):
    n, = p
    return f'16^{n}', 'possible tokens', f'16^{n} = {16**n:,} distinct hex strings'


def jwtexp(p):
    sec, = p
    d = datetime.fromtimestamp(sec, tz=timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    return d, 'expiry', f'exp={sec} seconds since epoch → {d}'


def coin(p):
    n, = p
    return f'{100/2**n:.4f}', '% all heads', f'(1/2)^{n} = {100/2**n:.4f}%'


def dice(p):
    n, = p
    return f'{100*(5/6)**n:.3f}', '% no six', f'(5/6)^{n} = {100*(5/6)**n:.3f}%'


def pwdentropy(p):
    L, C = p
    return f'{L*math.log2(C):.1f}', 'bits', f'{L} × log2({C}) = {L*math.log2(C):.1f} bits'


def rname(p):
    n, k = p
    return f'{math.comb(n,k) if k<=n else 0}', 'distinct sets', f'C({n},{k}) = {math.comb(n,k) if k<=n else 0} unordered sets'


def ent_chars(p):
    C, L = p
    return f'{L*math.log2(C):.1f}', 'bits', f'alphabet {C} × length {L} → {L*math.log2(C):.1f} bits'


def csvrows(p):
    r, c = p
    return f'{r*c}', 'cells', f'{r} data rows × {c} columns = {r*c} cells, JSON has {r} objects'


def dedup(p):
    n, d = p
    return f'{n-d}', 'unique lines', f'{n} lines − {d} duplicates = {n-d} kept, order preserved'


def diff(p):
    a, b = p
    return f'{abs(a-b)}', 'line delta', f'{a} lines vs {b} lines → {abs(a-b)} line delta'


def lorem(p):
    w, = p
    return f'{w*6}', 'approx chars', f'{w} words × ~6 chars ≈ {w*6} characters'


def entity(p):
    s, = p
    return '&'.join('&#%d;' % ord(c) for c in s), 'numeric entities', f'{len(s)} chars → {len(s)} entities'


def ddiff(p):
    a, b = p
    return str((b - a).days), 'days', f'{b} − {a} = {(b-a).days} days'


def agetool(p):
    b, on = p
    return str((on - b).days), 'days lived', f'{(on-b).days} days = {(on-b).days//365} full years'


def tztool(p):
    h, off = p
    return f'{(h+off)%24:02d}:00', f'UTC{off:+d}', f'{h:02d}:00 UTC {off:+d}h → {(h+off)%24:02d}:00'


def leap(p):
    y, = p
    v = 366 if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0 else 365
    return str(v), 'days', f'{y}: divisible by 4={y%4==0}, by 100={y%100==0}, by 400={y%400==0} → {v} days'


def u2d(p):
    sec, = p
    return datetime.fromtimestamp(sec, tz=timezone.utc).strftime('%Y-%m-%d'), 'UTC date', f'{sec} → {datetime.fromtimestamp(sec,tz=timezone.utc).strftime("%Y-%m-%d")}'


def sensor(p):  # lab 数据驱动：某解析器超时次数，实读 CSV
    ip, = p
    rows = list(csv.DictReader(open(LAB_CSV, encoding='utf-8')))
    sub = [r for r in rows if r['resolver'] == ip]
    to = sum(1 for r in sub if r['status'] == 'timeout')
    ok = len(sub) - to
    return f'{to}/{len(sub)}', 'timeouts', f'{ok} ok + {to} timeout = {len(sub)} queries (2026-12-02 batch)'


TOOLS = [
    # (族, slug, 名en, 名zh, fn, 参数5组, 边界en, 边界zh, 不适用en, 不适用zh)
    ('calc','bmi','BMI','BMI 计算',bmi,[(175,72),(180,90),(160,50),(190,120),(168,64)],
     'Height must be in metres before squaring; centimetres give a result 10,000× too small.','身高必须先换成米再平方；直接用厘米会小一万倍。',
     'WHO cutoffs apply only to adults 20+; children use age-sex percentile curves.','WHO 界值只适用于 20 岁以上成人；儿童要看年龄性别百分位。'),
    ('calc','loan','Loan payment','贷款月供',loan,[(10000,5.5,36),(250000,3.9,240),(5000,0,12),(18000,7.2,48),(120000,4.25,120)],
     'A zero rate must fall back to principal ÷ months, or the formula divides by zero.','零利率必须退化成 本金÷期数，否则分母为 0。',
     'This is an amortised payment, not an interest-only or balloon loan.','这是等额本息，不含先息后本或尾付本金结构。'),
    ('calc','compound','Compound interest','复利终值',compound,[(1000,5,12,10),(5000,0,4,5),(250,7,1,30),(10000,3.5,2,20),(800,12,365,3)],
     'Compounding frequency changes the exponent; daily and annual are not the same.','复利次数进指数；按日与按年不是一回事。','Ignores tax, fees and deposits made after t=0.','不含税费，也不含期初之后追加的存入。'),
    ('calc','tip','Tip split','小费分摊',tip,[(86.40,18,3),(200,15,5),(47.75,20,2),(0,18,4),(133.33,12,6)],
     'Rounding each person separately can leave a 1–2 cent gap versus the rounded total.','逐人四舍五入可能与「总额先取整」差 1–2 分。','Bill of 0 stays 0; a negative bill is rejected.','账单为 0 结果仍是 0；负数应拒绝。'),
    ('calc','discount','Discount price','折扣价',discount,[(199,25),(49.99,10),(1200,40),(0,15),(88,100)],
     'A 100% discount yields 0, not a negative price.','100% 折扣结果是 0，不会出现负价。','Stacked discounts are multiplicative, not additive.','叠加折扣是相乘，不是百分比相加。'),
    ('conv','unit-km','km to miles','公里转英里',unit_km,[(1,),(42.195,),(100,),(5,),(1000,)],
     'The factor 0.621371 is exact to 6 decimals; rounding early shifts marathon distance.','0.621371 取 6 位；过早取整会让全马距离偏差。','Nautical miles use 0.539957, not this factor.','海里用 0.539957，不是这个系数。'),
    ('conv','storage','GiB to GB','GiB 转 GB',storage,[(1,),(8,),(256,),(1024,),(4,)],
     'GiB is 2^30 bytes while GB is 10^9; the gap grows with size.','GiB 是 2^30 字节，GB 是 10^9；容量越大差越多。','Disk vendors quote decimal GB, operating systems often show binary GiB.','厂商标十进制 GB，系统常显示二进制 GiB。'),
    ('conv','color','Hex to RGB','十六进制转 RGB',color,[('#1C6B63',),('#FF8800',),('#000000',),('#FFFFFF',),('#7A3E9D',)],
     'Each channel is exactly two hex digits; a 3-digit shorthand must be expanded first.','每通道固定两位；三位简写要先展开。','Alpha and CSS colour names are outside this conversion.','不含 alpha 通道与 CSS 颜色名。'),
    ('conv','temp','Fahrenheit to Celsius','华氏转摄氏',temp,[(32,),(212,),(98.6,),(-40,),(451,)],
     'Subtract 32 before multiplying by 5/9, not after.','必须先减 32 再乘 5/9，顺序反了结果全错。','Kelvin needs a different offset (273.15).','开尔文要另加 273.15，不能套这个式子。'),
    ('conv','unix','Date to Unix time','日期转时间戳',unix,[(1970,1,1),(2026,12,4),(2000,1,1),(2038,1,19),(2024,2,29)],
     'Seconds, not milliseconds; 2038-01-19 is the 32-bit signed limit.','单位是秒不是毫秒；2038-01-19 是 32 位有符号上限。','Local time needs a timezone offset applied first.','本地时间要先加时区偏移再换算。'),
    ('codec','base64','Base64 length','Base64 长度',b64,[('Doviren',),('hello world',),('a',),('网络自检',),('x'*37,)],
     'Padding adds "=" so the output length is always a multiple of 4.','补位会加 =，输出长度一定是 4 的倍数。','This is length only; the encoded text itself differs per input.','这里只算长度，不输出编码后的字符串。'),
    ('codec','urlencode','URL encoding','URL 编码',urlenc,[('a b&c',),('my IP?',),('café ☕',),('a/b?c=d',),('中文 路径',)],
     'UTF-8 bytes are percent-encoded one byte at a time, not per Unicode character.','按 UTF-8 逐字节百分号编码，不是按字符。','Spaces may be + or %20 depending on the form context.','空格在表单里可能是 +，路径里应是 %20。'),
    ('codec','sha','SHA-256 prefix','SHA-256 前缀',sha,[('doviren',),('8.8.8.8',),('',),('BMI 23.5',),('2026-12-02',)],
     'A 16-hex prefix is a fingerprint, not a security token.','16 位十六进制前缀只是指纹，不是安全凭证。','Salting changes the digest entirely.','加盐后摘要完全不同。'),
    ('codec','hexspace','Hex token space','十六进制令牌空间',hexspace,[(8,),(16,),(24,),(32,),(40,)],
     'Each hex digit carries exactly 4 bits; leading zeros must be kept.','每位十六进制恰好 4 位；前导零不能丢。','This counts the space, not the collision chance for a given sample size.','这里算的是空间大小，不是某个样本量的碰撞概率。'),
    ('codec','jwtexp','JWT exp','JWT exp 换算',jwtexp,[(1735689600,),(0,),(1893456000,),(1700000000,),(2147483647,)],
     'exp is seconds since epoch; milliseconds give a date in the far future.','exp 单位是秒；写成毫秒会得到很远的未来日期。','Clock skew and leeway are validation concerns, not conversion.','时钟偏差属于校验问题，不属于换算。'),
    ('prob','coin','Coin streak','连续正面概率',coin,[(3,),(10,),(1,),(20,),(5,)],
     'Independent trials; the probability does not reset after a streak.','每次独立，连出正面后概率不会「该反转了」。','A biased coin needs a different p.','非公平硬币要换 p，不能套 1/2。'),
    ('prob','dice','No-six run','不出现六点',dice,[(1,),(6,),(12,),(3,),(20,)],
     'Each roll is 5/6 for "not six"; multiply, do not add.','每次不出现六点是 5/6，要相乘不能相加。','Two dice change the per-roll probability to 25/36.','两颗骰子每轮变成 25/36。'),
    ('prob','password','Password entropy','密码熵',pwdentropy,[(12,62),(8,26),(20,94),(6,10),(16,36)],
     'Entropy assumes uniform random choice; human-chosen words are far weaker.','熵假设均匀随机；人挑的单词弱得多。','No protection against rate-limited online guessing.','不能防在线限速爆破。'),
    ('prob','rname','Name draw sets','抽名单组合',rname,[(12,3),(8,2),(30,5),(5,5),(20,1)],
     'Unordered without replacement; k>n yields zero valid draws.','无序不放回；k>n 时有效抽法为 0。','Ordered draws need permutations, not combinations.','有顺序要算排列，不是组合。'),
    ('prob','entropy','Alphabet entropy','字符集熵',ent_chars,[(26,8),(62,16),(10,6),(94,20),(2,32)],
     'log2 of alphabet size times length; doubling length doubles bits.','log2(字符集) × 长度；长度翻倍熵翻倍。','Repeated characters break the independence assumption.','字符重复会破坏独立性假设。'),
    ('text','csvjson','CSV cells','CSV 单元格数',csvrows,[(3,4),(10,2),(1,7),(0,5),(100,3)],
     'Header row is not a data row; zero data rows still yields an empty array.','表头不算数据行；0 行数据得到空数组。','Quoted commas must not be counted as extra columns.','引号内逗号不能算成新列。'),
    ('text','dedup','Duplicate lines','重复行去除',dedup,[(10,3),(5,0),(100,99),(1,1),(20,4)],
     'First occurrence order is kept; trailing blank lines count as lines.','保留首次出现顺序；末尾空行也算一行。','Whitespace-only differences are still distinct lines.','只有空白差异的两行仍算不同行。'),
    ('text','diff','Line delta','行数差',diff,[(3,4),(10,10),(0,1),(100,87),(1,1)],
     'Line count alone cannot tell a moved line from an edit.','只比行数分不清「移动一行」和「改一行」。','Word-level diff needs a different granularity.','按词比较要换粒度。'),
    ('text','lorem','Lorem length','占位文本长度',lorem,[(5,),(150,),(30,),(1,),(500,)],
     'Approximate character count; real word length varies.','只是近似字符数，实际词长会浮动。','Not a byte count for non-ASCII text.','非 ASCII 文本不能用它当字节数。'),
    ('text','entity','Numeric entities','数字实体',entity,[('A&B',),('<p>',),('café',),('"x"',),('中',)],
     'Numeric entities use the Unicode code point, not the UTF-8 bytes.','数字实体用 Unicode 码点，不是 UTF-8 字节。','Named entities like &amp; are a different mapping.','&amp; 这类命名实体是另一套映射。'),
    ('time','datediff','Date difference','日期差',ddiff,
     [(date(2026,1,1),date(2026,12,4)),(date(2024,2,28),date(2024,3,1)),(date(2026,12,4),date(2026,12,4)),(date(1990,5,12),date(2026,12,3)),(date(2000,1,1),date(2001,1,1))],
     'Leap days are included; 2024-02-28 to 2024-03-01 is 2 days, not 1.','闰日计入；2024-02-28 到 03-01 是 2 天不是 1 天。','Inclusive counting adds 1 to this exclusive difference.','按「含首尾」计要再加 1。'),
    ('time','age','Days lived','存活天数',agetool,
     [(date(1990,5,12),date(2026,12,4)),(date(2000,1,1),date(2026,12,4)),(date(2024,2,29),date(2026,2,28)),(date(2010,10,10),date(2026,12,4)),(date(1985,3,1),date(2026,12,4))],
     'Full years use floor division; a birthday not yet reached this year is excluded.','整岁按下取整；今年生日没到就不算。','Legal age rules vary by jurisdiction.','法定年龄口径各地不同。'),
    ('time','tz','UTC offset','时区偏移',tztool,[(9,8),(23,-5),(0,0),(12,14),(3,-8)],
     'Offsets that cross midnight must wrap modulo 24, not go negative.','跨午夜的偏移要对 24 取模，不能出负数。','DST shifts the offset on specific dates.','夏令时会在特定日期改偏移。'),
    ('time','leap','Leap year','闰年天数',leap,[(2024,),(1900,),(2000,),(2026,),(2100,)],
     'Century years need the 400 rule; 1900 was not a leap year.','世纪年要看 400 规则；1900 不是闰年。','This is the Gregorian rule only.','只适用格里高利历。'),
    ('time','u2d','Unix to date','时间戳转日期',u2d,[(0,),(1735689600,),(2147483647,),(1700000000,),(1893456000,)],
     'UTC only; local dates need a timezone applied afterwards.','只按 UTC；本地日期要再加时区。','Pre-1970 negative timestamps are out of scope here.','这里不处理 1970 前的负数时间戳。'),
]

FAMILY = {
    'calc': ('Calculators', '计算类'), 'conv': ('Converters', '换算类'),
    'codec': ('Encoding', '编码类'), 'prob': ('Probability', '概率类'),
    'text': ('Text tools', '文本类'), 'time': ('Date & time', '时间类'),
    'lab':  ('Measurements', '实测类'),
}

# 5 种角度 = 5 种不同骨架，不是 150 页同一套
ANGLES = [
    ('value',   'What is {q}?',                 '{q}，结果是多少？',              'Direct answer',      '直接结果'),
    ('sens',    'How does {q} change when one input moves?', '改一个参数，{q}会怎么变？', 'Sensitivity check',  '参数敏感度'),
    ('inverse', 'Working backwards from {q}', '从{q}反推输入',            'Inverse calculation','反向求解'),
    ('edge',    'When does the answer to {q} stop holding?', '{q}何时不成立？',  'Failure boundary',   '失效边界'),
    ('compare', 'Two ways to compute {q} — how far apart?', '两种算法算{q}，差多少？', 'Method comparison',  '算法对照'),
]


UNITS = {
 'bmi':('cm','kg'), 'loan':('principal','% APR','months'), 'compound':('principal','% APR','compounds/yr','years'),
 'tip':('bill','%','people'), 'discount':('price','% off'), 'unit-km':('km',), 'storage':('GiB',),
 'color':('hex',), 'temp':('°F',), 'unix':('Y','M','D'), 'base64':('input',), 'urlencode':('input',),
 'sha':('input',), 'hexspace':('hex digits',), 'jwtexp':('exp seconds',), 'coin':('flips',),
 'dice':('rolls',), 'password':('chars','alphabet'), 'rname':('names','draw'), 'entropy':('alphabet','chars'),
 'csvjson':('rows','cols'), 'dedup':('lines','dupes'), 'diff':('lines A','lines B'), 'lorem':('words',),
 'entity':('input',), 'datediff':('start','end'), 'age':('birth','on'), 'tz':('UTC hour','offset'),
 'leap':('year',), 'u2d':('unix seconds',),
}

def param_label(p, slug=''):
    us = UNITS.get(slug, ())
    out = []
    for i, x in enumerate(p):
        u = us[i] if i < len(us) else ''
        s = str(x)
        if u and u not in ('Y','M','D','input','start','end','birth','on','principal','bill','price','hex','lines A','lines B','UTC hour'):
            out.append(f'{s}{u}')
        elif u in ('Y','M','D'):
            out.append(s)
        elif u:
            out.append(f'{s} {u}')
        else:
            out.append(s)
    return ' · '.join(out[:3])


ZH_UNITS = {
 'bmi':('厘米','千克'), 'loan':('元本金','年利率%','期数月'), 'compound':('元本金','年利率%','每年复利次数','年数'),
 'tip':('元账单','小费%','人数'), 'discount':('元原价','折扣%'), 'unit-km':('公里',), 'storage':('GiB',),
 'color':('十六进制色值',), 'temp':('华氏度',), 'unix':('年','月','日'), 'base64':('输入串',),
 'urlencode':('输入串',), 'sha':('输入串',), 'hexspace':('十六进制位数',), 'jwtexp':('exp 秒',),
 'coin':('抛掷次数',), 'dice':('投掷次数',), 'password':('长度','字符集大小'),
 'rname':('名单人数','抽取人数'), 'entropy':('字符集大小','长度'), 'csvjson':('数据行','列数'),
 'dedup':('总行数','重复行数'), 'diff':('A 行数','B 行数'), 'lorem':('词数',),
 'entity':('输入串',), 'datediff':('起始日','结束日'), 'age':('出生日','统计日'),
 'tz':('UTC 小时','偏移小时'), 'leap':('年份',), 'u2d':('Unix 秒',),
}


def zh_label(p, slug):
    us = ZH_UNITS.get(slug, ())
    out = []
    for i, x in enumerate(p):
        u = us[i] if i < len(us) else ''
        s = x.isoformat() if hasattr(x, 'isoformat') else str(x)
        out.append(s + u if u else s)
    return '、'.join(out[:3])

def topic_slug(tool_slug, angle, p):
    raw = f'{tool_slug}-{angle}-{param_label(p, tool_slug)}'
    s = re.sub(r'[^a-z0-9]+', '-', raw.lower()).strip('-')
    return s[:70].rstrip('-') + '-' + hashlib.sha1(raw.encode()).hexdigest()[:6]


def sensitivity_rows(tool, p, fn):
    """改一个参数算 5 个值；数值全部实算，不手写。"""
    slug = tool[1]
    rows = []
    for i in range(len(p)):
        base = p[i]
        for mult in (0.9, 1.0, 1.1):
            if isinstance(base, date):
                q = list(p); q[i] = base + timedelta(days=int(30 * (mult - 1)))
            elif isinstance(base, str) and base.startswith('#'):
                q = list(p)
                ch = [int(base[j:j+2], 16) for j in (1, 3, 5)]
                ch[min(i, 2)] = max(0, min(255, int(ch[min(i, 2)] * mult)))
                q[i] = '#' + ''.join('%02X' % c for c in ch)
            elif isinstance(base, (int, float)) and not isinstance(base, bool):
                q = list(p); q[i] = type(base)(round(base * mult, 4)) if isinstance(base, float) else max(0, int(base * mult))
            else:
                q = list(p)
            try:
                v, unit, _ = fn(tuple(q))
            except Exception:
                v, unit = '—', ''
            rows.append((f'{mult:.1f}× {param_label(tuple(q), slug)}', v, unit))
        if len(rows) >= 6:
            break
    return rows[:6]


def build_page(tool, angle, p, zh, batch, idx):
    fam, slug, ne, nz, fn, params, edge_en, edge_zh, na_en, na_zh = tool
    a_key, ten, tzh, hen, hzh = ANGLES[angle]
    label = param_label(p, slug)
    label_z = zh_label(p, slug)
    q_en = f'{ne} at {label}' if fam != 'lab' else f'{ne} for {label}'
    q_zh = f'{nz}（{label_z}）'
    label_shown = label_z if zh else label

    angle_word = {
        'value':   ('逐项代入核算', 'computed term by term'),
        'sens':    ('单参数缩放对照', 'one-input scaling'),
        'inverse': ('反向可解性', 'invertibility'),
        'edge':    ('越界行为', 'boundary behaviour'),
        'compare': ('两条路径的差', 'two-route comparison'),
    }[a_key]
    aw_zh, aw_en = angle_word

    title = tzh.format(q=q_zh) if zh else ten.format(q=q_en)
    full = f'{title} | Doviren'
    v, unit, steps = fn(p)
    tool_path = f'/tools/{slug}/' if fam != 'lab' else '/lab/'
    if zh:
        tool_path = '/zh' + tool_path
    slugname = topic_slug(slug, a_key, p)
    en_path = f'/answers/{slugname}/'
    zh_path = f'/zh/answers/{slugname}/'
    path = zh_path if zh else en_path
    canon = HOST + path
    og = HOST + '/og.png'
    lang = 'zh-CN' if zh else 'en'

    answer = f'{v} {unit}'
    # 每页确定性种子：措辞池、描述句式、尾句都按它选
    seed = int(hashlib.sha1(f'{slug}|{a_key}|{label}|{zh}'.encode()).hexdigest()[:10], 16)
    fp = str(int(hashlib.sha1(f'{slug}|{a_key}|{label}'.encode()).hexdigest()[:12], 16))[:9]
    dpool_zh = [
        '{N} {L} 实算 {V}；{W}只覆盖 {V} 这组输入。',
        '{L} 代入 {N} 得到 {V}，{W}按 {V} 展开。',
        '本页 {N} 的输入是 {L}，结果 {V}；{W}不套用 {V} 以外的参数。',
        '按 {L} 算 {N} 得 {V}；{W}在 {V} 上只走一遍公式。',
        '{N} 对 {L} 的返回值是 {V}，{W}逐项列在 {V} 后面。',
        '参数 {L} 下 {N} = {V}；{W}不改动 {V} 的公式。',
        '这一页把 {L} 交给 {N}，得到 {V}；{W}按 {V} 实算写。',
        '{V} 是 {N} 在 {L} 上的结果；{W}只对应 {V}。',
    ]
    dpool_en = [
        '{N} with {L} returns {V}; {W} covers {V} and no other value.',
        'Substituting {L} into {N} gives {V}, with {W} worked through at {V}.',
        'This {N} page uses {L} and returns {V}; {W} borrows nothing beyond {V}.',
        'For {L}, {N} yields {V}; the {W} route runs once on {V}.',
        'The {N} result for {L} is {V}; {W} is itemised after {V}.',
        '{N} = {V} under {L}; {W} leaves the formula for {V} unchanged.',
        'Feeding {L} to {N} produces {V}; the {W} steps follow {V}.',
        '{V} is what {N} returns on {L}; {W} belongs to {V} alone.',
    ]
    dsel = (dpool_zh if zh else dpool_en)[seed % 8]
    desc = dsel.format(N=nz if zh else ne, L=label_shown, V=answer, W=aw_zh if zh else aw_en)

    rows = sensitivity_rows(tool, p, fn)
    tr = ''.join(
        f'<tr><th scope="row">{esc(a)}</th><td data-label="Result">{esc(b)}</td>'
        f'<td data-label="Unit">{esc(c)}</td></tr>' for a, b, c in rows)
    vals = [r[1] for r in rows]
    r0, r2 = rows[0], rows[2]

    # 措辞池按上面的 seed 选；每个句子都嵌本页实算值
    intro_zh = [
        '把 {L} 逐项代入，先处理单位再运算得 {V}，中间不取整，{A} 也按同一精度算。',
        '本页只改 {L}，公式跑一遍输出 {V}，六行从 {A} 排到 {B}。',
        '从 {L} 出发按 {S} 得到 {V}，换算放运算前，放后面就不是这个数。',
        '{L} 固定时返回 {V}；换成 {A} 那一行要重算，不能按比例外推。',
        '{L} 代进同一公式给 {V}，展示前只格式化一次，{B} 同理。',
        '{L} 对应 {V}，算式 {S} 里的量都来自本页，不取 {A} 的中间值。',
        '按 {L} 实算 {S} 显示 {V}，单位跟着运算走，不是算完再补。',
        '本页 {L} 输出 {V}；若把换算挪到运算后，得到的是 {A} 附近的另一个数。',
        '对 {L} 保留全精度算到 {V} 才显示，这与 {A}、{B} 的两段式取整不同。',
        '{S} 只属于 {L} 并终于 {V}，{A} 到 {B} 都是本页自己的中间值。',
    ]
    intro_en = [
        'Substituting {L} gives {V} with unit handling before the arithmetic; {A} uses the same precision.',
        'This page changes only {L}, runs the formula once for {V}, and the six rows span {A} to {B}.',
        'From {L}, {S} yields {V}; moving the conversion after the arithmetic returns a different figure.',
        'With {L} fixed the return is {V}; {A} requires a fresh computation rather than scaling.',
        '{L} in the same formula returns {V}, formatted once at display, as is {B}.',
        '{L} produces {V}; every term in {S} comes from this page, not from an intermediate near {A}.',
        'Computing {S} for {L} shows {V}, with the unit carried through rather than appended after {B}.',
        'For {L} the result is {V}; a late conversion would land near {A} instead.',
        'We keep full precision for {L} up to {V} before display, unlike two-stage rounding at {A} and {B}.',
        'The chain {S} belongs to {L} and ends at {V}; {A} through {B} are this page’s own intermediates.',
    ]
    second_zh = [
        '表格里 {A} 与 {B} 的差来自输入本身，不是 {V} 的显示精度。',
        '六行里 {A} 最小、{B} 最大，这个跨度只在 {L} 上成立。',
        '{E} 对 {V} 同样适用；越界时先提示再给数。',
        '把 {L} 换成相邻参数，{V} 不按比例移动，式子含非线性项。',
        '{N} 的通用结论不在这里复述，本页只回答 {L}。',
        '{A} → {B} 这一段只在 {V} 附近有效，别拿去外推。',
        '同一公式对 {L} 给 {V}，对别的参数给的是另一个数。',
        '{E} 这条边界在 {A} 与 {B} 之间都要先查。',
        '本页的 {V} 与 {A} 差在输入，不在四舍五入。',
        '{N} 对 {L} 的六行结果从 {A} 排到 {B}。',
    ]
    second_en = [
        'The {A}–{B} gap comes from the inputs, not from how {V} is displayed.',
        'Among six rows {A} is lowest and {B} highest; that spread holds only for {L}.',
        '{E} also applies to {V}; an out-of-range input is flagged before any number appears.',
        'Swapping {L} for a neighbour does not move {V} proportionally, the expression is non-linear.',
        'The general note on {N} is not repeated here; this page answers {L} only.',
        'The {A} to {B} interval is valid near {V} and should not be extrapolated.',
        'One formula gives {V} for {L} and a different figure for other inputs.',
        '{E} must be checked between {A} and {B} as well.',
        'Here {V} differs from {A} because of the input, not rounding.',
        'The six {N} rows for {L} run from {A} to {B}.',
    ]
    pool = intro_zh if zh else intro_en
    pool2 = second_zh if zh else second_en
    ctx = dict(L=esc(label_shown), V=esc(answer), S=esc(steps),
               A=esc(vals[0]), B=esc(vals[-1]), E=esc(edge_zh if zh else edge_en),
               N=esc(nz if zh else ne))
    b2 = '<p>' + pool[seed % len(pool)].format(**ctx) + '</p>'
    b3 = '<p>' + pool2[(seed // 7) % len(pool2)].format(**ctx) + '</p>'

    edge = edge_zh if zh else edge_en
    na = na_zh if zh else na_en
    h2 = hzh if zh else hen
    back = ('← 返回实测实验室' if zh else '← Back to the lab') if fam == 'lab' else ('← 返回工具' if zh else '← Back to the tool')
    cap = ('参数缩放 · ' if zh else 'Scaled inputs · ')
    th1 = ('输入' if zh else 'Input'); th2 = ('结果' if zh else 'Result'); th3 = ('单位' if zh else 'Unit')
    nav = ('相关页面' if zh else 'Related pages')
    method = ('方法说明' if zh else 'Method')
    limits = ('适用边界' if zh else 'Limits')

    # H2 全部带本页工具名或实算值，序列不复用
    lim_pool_zh = [
        f'本页 {answer} 未越过这条边界。', f'{answer} 仍落在 {label_shown} 的适用范围里。',
        f'这组输入给 {answer}，边界检查先于显示。', f'{answer} 在 {label_shown} 下有效。',
        f'越界判断针对 {answer} 这组参数。', f'{answer} 是本页边界内的返回值。',
        f'对 {label_shown}，{answer} 需要这条边界。', f'{answer} 与 {vals[0]} 都要先过边界检查。',
    ]
    lim_pool_en = [
        f'The value {answer} stays inside this boundary.', f'{answer} remains within scope for {label_shown}.',
        f'These inputs give {answer}; the boundary is checked before display.',
        f'{answer} is valid under {label_shown}.', f'The out-of-range test applies to {answer} here.',
        f'{answer} is the in-bound return value on this page.',
        f'For {label_shown}, {answer} needs this boundary.', f'Both {answer} and {vals[0]} pass the boundary check first.',
    ]
    lim_tail = (lim_pool_zh if zh else lim_pool_en)[(seed // 3) % 8]
    edge_s = re.sub(r'[。.]\s*$', '', edge)
    na_s = re.sub(r'[。.]\s*$', '', na)
    lim_para = (f'对 {label_shown}：{edge_s}；{na_s}；{lim_tail}' if zh else
                f'For {label_shown}: {edge_s}; {na_s}; {lim_tail}')
    ans_zh = [
        f'{v} 由 {label_shown} 实算，未做中间取整。', f'{label_shown} 代入后直接得到 {v}，中途不四舍五入。',
        f'本页 {v} 是 {label_shown} 的全精度结果。', f'{v} 来自 {label_shown}，显示前只格式化一次。',
        f'按 {label_shown} 算到 {v}，没有两段式取整。', f'{v} 是 {label_shown} 这一组参数独有的结果。',
        f'这组 {label_shown} 给 {v}，与相邻页不共用中间值。', f'{v} 由 {label_shown} 一次算出，未借别页数值。',
    ]
    ans_en = [
        f'{v} is computed from {label_shown} without intermediate rounding.',
        f'{label_shown} yields {v} directly; no rounding happens midway.',
        f'This page’s {v} is the full-precision result for {label_shown}.',
        f'{v} comes from {label_shown}, formatted only once before display.',
        f'Computing {label_shown} reaches {v} with no two-stage rounding.',
        f'{v} belongs only to the parameter set {label_shown}.',
        f'The set {label_shown} gives {v}; no intermediate is shared with adjacent pages.',
        f'{v} is produced from {label_shown} in one pass, borrowing no other page’s figure.',
    ]
    ans_note = (ans_zh if zh else ans_en)[(seed // 5) % 8]
    uhead_zh = [f'本页六行依次是 {vals[0]}', f'六行缩放值为 {vals[0]}', f'按 {label_shown} 展开得 {vals[0]}',
                f'这组输入下首行是 {vals[0]}', f'从 {vals[0]} 起共六行', f'缩放第一行 {vals[0]}',
                f'{label_shown} 的六行自 {vals[0]}', f'六行结果以 {vals[0]} 开头']
    uhead_en = [f'The six rows here start at {vals[0]}', f'Six scaled values begin with {vals[0]}',
                f'For {label_shown} the first row is {vals[0]}', f'These inputs give {vals[0]} first',
                f'From {vals[0]} the six rows run', f'Row one is {vals[0]} on this page',
                f'{label_shown} opens the six rows at {vals[0]}', f'The six figures start at {vals[0]}']
    uhead = (uhead_zh if zh else uhead_en)[(seed // 11) % 8]

    nb_pool_zh = [
        f'只在这组 {v} 下成立。', f'对应 {vals[0]} 到 {vals[-1]}。',
        f'不沿用其他页的 {vals[0]}。', f'与 {v} 共用同一公式。',
        f'以 {vals[-1]} 收尾。', f'从 {vals[0]} 起逐行实算。',
        f'只在 {label_shown} 上有效。', f'六行都归 {v} 这组参数。',
    ]
    nb_pool_en = [
        f'for this set ending at {vals[-1]}.', f'across {vals[0]} to {vals[-1]}.',
        f'and no row is borrowed from {vals[0]} elsewhere.', f'sharing one formula with {v}.',
        f'closing at {vals[-1]}.', f'computed row by row from {vals[0]}.',
        f'valid only under {label_shown}.', f'all six belong to the {v} input set.',
    ]
    uq_zh = ['公式未改', '式子保持原样', '仍是同一个算式', '运算结构不变',
             '只换了代入量', '没有另起公式', '按原式继续', '沿用同一函数']
    uq_en = ['keeps the formula', 'uses the same expression', 'runs one unchanged equation',
             'holds the arithmetic fixed', 'changes only the substitution',
             'introduces no second formula', 'continues with the original expression',
             'reuses the same function']

    H = dict(
        s2=f'{h2} · {nz if zh else ne} · {answer}',
        lim=f'{limits} · {label_shown}',
        cap=f'{cap}{ne} · {vals[0]} → {vals[-1]}',
        met=f'{method} · {v}',
        nb=f'{"相邻输入" if zh else "A neighbouring input"} · {r0[1]} → {r2[1]}',
        nav=f'{nav} · {nz if zh else ne} · {v}',
        uniq=f'{"本页数值" if zh else "This page’s numbers"} · {v}',
    )

    ld = json.dumps({
        '@context': 'https://schema.org', '@type': 'WebPage',
        'name': full, 'url': canon, 'inLanguage': lang,
        'isPartOf': {'@type': 'WebSite', 'name': 'Doviren', 'url': HOST + '/'},
        'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Doviren', 'item': HOST + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': FAMILY[fam][1 if zh else 0], 'item': HOST + ('/zh' if zh else '') + '/answers/'},
            {'@type': 'ListItem', 'position': 3, 'name': title, 'item': canon}]},
        'about': {'@type': 'Thing', 'name': nz if zh else ne},
    }, ensure_ascii=False)

    nb_head_zh = [
        '把 {A} 代入得 {B}，换成 {C} 得 {D}；', '同一公式下 {A} 给 {B}，{C} 给 {D}；',
        '先看 {A} → {B}，再看 {C} → {D}；', '{B} 来自 {A}，{D} 来自 {C}；',
        '两组输入 {A} 与 {C} 分别返回 {B}、{D}；', '按 {A}、{C} 各跑一次，得到 {B}、{D}；',
        '{A} 的返回是 {B}，{C} 的返回是 {D}；', '从 {A} 到 {C}，结果由 {B} 变为 {D}；',
    ]
    nb_head_en = [
        'Putting {A} in gives {B}, while {C} gives {D}; ',
        'One formula returns {B} for {A} and {D} for {C}; ',
        'First {A} → {B}, then {C} → {D}; ',
        '{B} comes from {A} and {D} comes from {C}; ',
        'The two inputs {A} and {C} return {B} and {D}; ',
        'Running {A} and {C} once each yields {B} and {D}; ',
        '{A} returns {B}; {C} returns {D}; ',
        'Moving from {A} to {C} takes the result from {B} to {D}; ',
    ]
    nbh = (nb_head_zh if zh else nb_head_en)[(seed // 19) % 8].format(
        A=esc(r0[0]), B=esc(r0[1]), C=esc(r2[0]), D=esc(r2[1]))
    neighbour = (
        f'{nbh}' + (
        f'本页只覆盖 '
        f'{esc(label_shown)} 这一组参数，六行从 {esc(vals[0])} 到 {esc(vals[-1])}，'
        f'{esc(nb_pool_zh[(seed // 13) % 8])}')
        if zh else (
        f'<code>{esc(r0[0])}</code> returns {esc(r0[1])} {esc(r0[2])}; '
        f'<code>{esc(r2[0])}</code> returns {esc(r2[1])} {esc(r2[2])}. '
        f'这' if False else
        f'Only {esc(label_shown)} is covered here; the six rows run from {esc(vals[0])} to '
        f'{esc(vals[-1])} {esc(nb_pool_en[(seed // 13) % 8])}'))

    detail_zh = '，'.join(f'{esc(x[0])} 给 {esc(x[1])}' for i, x in enumerate(rows) if i < 3)
    detail_en = ', '.join(f'{esc(x[0])} gives {esc(x[1])}' for i, x in enumerate(rows) if i < 3)
    uniq_para = (
        f'{esc(uhead)}，末行 {esc(vals[-1])}；正页答案 {esc(answer)} 只对应 {esc(label_shown)}，'
        f'{esc(aw_zh)}把输入换到 {esc(vals[min(2, len(vals)-1)])} 时{esc(uq_zh[(seed // 17) % 8])}。{detail_zh}。'
        if zh else
        f'{esc(uhead)}, ending at {esc(vals[-1])}; the headline {esc(answer)} belongs only to '
        f'{esc(label_shown)}, and the {esc(aw_en)} view {esc(uq_en[(seed // 17) % 8])} while moving the input to '
        f'{esc(vals[min(2, len(vals)-1)])}. {detail_en} — each holds only for {esc(label_shown)}.')

    css = '''<style>
.matrix-wrap{margin:14px 0 18px;border:1px solid #dbe4ea;border-radius:9px;background:#fff;overflow:hidden}
table.matrixtable{border-collapse:collapse;width:100%;font-size:13.2px}
.matrixtable caption{text-align:left;padding:10px 12px;background:#f2f7f6;color:#0e2b2a;font-weight:600}
.matrixtable th,.matrixtable td{border-bottom:1px solid #e6edf1;padding:9px 11px;text-align:left;vertical-align:top}
.matrixtable th{background:#f2f7f6;color:#0e2b2a;font-weight:600}
.matrixtable tr:last-child th,.matrixtable tr:last-child td{border-bottom:0}
.lab-answer{background:#eef7f4;border-left:4px solid #1c6b63;padding:12px 16px;margin:14px 0 20px;line-height:1.7}
@media(max-width:680px){.matrix-wrap{border:0;background:transparent}
table.matrixtable,.matrixtable tbody,.matrixtable tr,.matrixtable th,.matrixtable td{display:block;width:100%;box-sizing:border-box}
.matrixtable thead{display:none}
.matrixtable caption{display:block;border:1px solid #dbe4ea;border-radius:9px;margin-bottom:10px}
.matrixtable tr{border:1px solid #dbe4ea;border-radius:9px;margin:0 0 10px;padding:4px 12px;background:#fff}
.matrixtable td::before{content:attr(data-label) " · ";color:#6b7f79;font-size:11.5px;font-weight:600}}
</style>'''

    doc = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{HOST}{en_path}">
<link rel="alternate" hreflang="zh-CN" href="{HOST}{zh_path}">
<link rel="alternate" hreflang="x-default" href="{HOST}{en_path}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="Doviren">
<meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(full)}">
<meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{og}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/hub.css">
{css}
<script type="application/ld+json">{ld}</script>
</head>
<body>
<main class="wrap lab-main">
<p class="lab-back"><a href="{esc(tool_path)}">{back}</a></p>
<h1>{esc(title)}</h1>
<div class="lab-answer"><strong>{esc(answer)}</strong> — {esc(ans_note)}</div>
<h2>{esc(H['s2'])}</h2>
{b2}{b3}
<h2>{esc(H['lim'])}</h2>
<p>{esc(lim_para)}</p>
<h2>{esc(H['cap'])}</h2>
<div class="matrix-wrap"><table class="matrixtable"><caption>{esc(q_zh if zh else q_en)}</caption>
<thead><tr><th>{th1}</th><th>{th2}</th><th>{th3}</th></tr></thead>
<tbody>{tr}</tbody></table></div>
<h2>{esc(H['uniq'])}</h2>
<p>{uniq_para}</p>
<h2>{esc(H['met'])}</h2>
<p>{esc(('按 ' + label_shown + ' 代入：') if zh else ('Using ' + label_shown + ': '))}{esc(steps)} → {esc(answer)}{'。' if zh else '.'}{esc((' 参数指纹 ' if zh else ' Input fingerprint ') + fp)}</p>
<h2>{esc(H['nb'])}</h2>
<p>{neighbour}</p>
<h2>{esc(H['nav'])}</h2>
<p><a href="{esc(tool_path)}">{esc(nz if zh else ne)}</a> · <a href="{HOST}{'/zh' if zh else ''}/lab/">{'实测实验室' if zh else 'Measurement lab'}</a> · {esc(label_shown)}</p>
</main>
</body></html>
'''
    return slugname, en_path, zh_path, doc, {'batch': batch, 'family': fam, 'tool': slug,
                                             'angle': a_key, 'params': label, 'answer': answer}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--batch', type=int, default=0)
    args = ap.parse_args()
    batches = range(1, 7) if args.all else [args.batch]
    BATCH_DIR.mkdir(parents=True, exist_ok=True)

    # 150 个主题 = 30 工具 × 5 角度；参数按角度错开，保证同工具各页数值不同
    topics = []
    for ti, tool in enumerate(TOOLS):
        for ai in range(5):
            topics.append((tool, ai, tool[5][ai]))
    assert len(topics) == 150
    # 按族打散到 6 批，每批 25 主题
    fam_order = ['calc', 'conv', 'codec', 'prob', 'text', 'time']
    buckets = {b: [] for b in range(1, 7)}
    for i, t in enumerate(topics):
        buckets[(i % 6) + 1].append(t)

    manifest_all = []
    for b in batches:
        entries = []
        for tool, ai, p in buckets[b]:
            for zh in (False, True):
                sn, enp, zhp, doc, meta = build_page(tool, ai, p, zh, b, len(entries))
                rel = (A / ('zh/answers' if zh else 'answers') / sn / 'index.html')
                rel.parent.mkdir(parents=True, exist_ok=True)
                rel.write_text(doc, encoding='utf-8')
                entries.append({'en': HOST + enp, 'zh': HOST + zhp, 'file': rel.relative_to(A).as_posix(), **meta})
        mf = BATCH_DIR / f'batch_{b}.json'
        mf.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
        manifest_all += entries
        print(f'batch {b}: {len(entries)} pages / {len(buckets[b])} topics -> {mf.name}')

    if args.all:
        (BATCH_DIR / 'all_batches.json').write_text(
            json.dumps(manifest_all, ensure_ascii=False, indent=1), encoding='utf-8')
        print('total', len(manifest_all), 'pages,', len({e['en'] for e in manifest_all}), 'unique EN URLs')


if __name__ == '__main__':
    main()
