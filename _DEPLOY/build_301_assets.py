# -*- coding: utf-8 -*-
"""由 301_待配置清单_仅en-zh.csv 生成 Cloudflare Bulk Redirects 可直接导入的 CSV，
并产出 verify_301.py 验收脚本。只做文件生成，不访问网络、不改站里任何 URL。"""
import csv, re
from pathlib import Path
from collections import Counter, defaultdict

D = Path(__file__).resolve().parent
SRC = D / '301_待配置清单_仅en-zh.csv'
OUT = D / '301_CF导入_仅en-zh.csv'
VERIFY = D / 'verify_301.py'
ROOT = D.parent
ASSETS = ROOT / 'assets'

with open(SRC, encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))

# 只留 CF 需要的三列，顺序固定；status_code 一律 301
clean = []
for r in rows:
    s, t = r['source_url'].strip(), r['target_url'].strip()
    assert s.startswith('http') and t.startswith('https://hub.piccalc.com/'), (s, t)
    clean.append((s, t, '301'))

with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['source_url', 'target_url', 'status_code'])
    w.writerows(clean)

VERIFY.write_text('''# -*- coding: utf-8 -*-
"""199 条旧 URL 301 验收：离线自检 +（规则生效后）在线逐条验证。

用法：
  python3 verify_301.py                 # 离线自检，不联网，秒出
  python3 verify_301.py --online         # 在线逐条跑（需旧域 DNS/规则已生效）
  python3 verify_301.py --online --limit 20 --workers 6
  python3 verify_301.py --online --out report.csv

在线模式会检查每一条：301、Location 单跳直达目标、无循环、最终 200、
最终页 canonical 自指目标 URL、响应不含 noindex。
"""
import csv, re, sys, argparse, urllib.request, urllib.error
from pathlib import Path
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

D = Path(__file__).resolve().parent
ROOT = D.parent
ASSETS = ROOT / 'assets'
SRC = D / '301_CF导入_仅en-zh.csv'

def load():
    with open(SRC, encoding='utf-8', newline='') as f:
        return [(r['source_url'], r['target_url'], r['status_code'])
                for r in csv.DictReader(f) if r['source_url'].startswith('http')]

def target_file(t):
    m = re.search(r'https://hub\\.piccalc\\.com(/[^?#]*)', t)
    p = m.group(1).strip('/') if m else ''
    f = ASSETS / (p if p else 'index.html')
    if f.is_dir():
        f = f / 'index.html'
    return f

def offline(rows):
    print('=== 离线自检（不联网） ===')
    print('条数:', len(rows))
    print('列/状态码:', sorted(set(c for _, _, c in rows)))
    src = Counter(s for s, _, _ in rows)
    dup = [(s, n) for s, n in src.items() if n > 1]
    print('重复源 URL:', len(dup), dup[:3])
    hosts = Counter(re.search(r'https?://([^/]+)', s).group(1) for s, _, _ in rows)
    print('来源 host:', dict(hosts))
    print('目标 host 全为 hub.piccalc.com:',
          all(re.match(r'https://hub\\.piccalc\\.com/', t) for _, t, _ in rows))
    self_loop = [(s, t) for s, t, _ in rows if s == t]
    print('自环:', len(self_loop))
    missing = []
    canon_bad = []
    for s, t, _ in rows:
        f = target_file(t)
        if not f.exists():
            missing.append((s, t)); continue
        html = f.read_text(encoding='utf-8')
        c = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if not c or c.group(1).rstrip('/') != t.rstrip('/'):
            canon_bad.append((t, c.group(1) if c else '(无)'))
    print('目标页未落地:', len(missing), missing[:3])
    print('目标页 canonical 未自指:', len(canon_bad), canon_bad[:3])
    # 多对一：内容真被合并时 Google 明确允许，只列出供人工确认，不计失败
    dst = defaultdict(list)
    for s, t, _ in rows:
        dst[t].append(s)
    multi = [(t, ss) for t, ss in dst.items() if len(ss) > 1]
    print('多对一映射（内容合并，允许）:', len(multi))
    for t, ss in multi[:8]:
        print('  ->', t, '|', len(ss), '条')
    # 旧站首页 -> 新站首页 是唯一正当的「指向首页」；其余旧页跳首页 = soft 404
    BASE = 'https://hub.piccalc.com'
    def is_home_src(s):
        m = re.search(r'https?://[^/]+(/[^?#]*)', s)
        p = (m.group(1) if m else '/').strip('/')
        return p in ('', 'index.html', 'en', 'en/index.html', 'zh', 'zh/index.html')
    home_ok = [s for s, t, _ in rows
               if t.rstrip('/') == BASE and is_home_src(s)]
    home_bad = [s for s, t, _ in rows
                if t.rstrip('/') == BASE and not is_home_src(s)]
    print('旧站首页 -> 新站首页（正当）:', len(home_ok), home_ok[:3])
    print('其他旧页硬跳首页（必须为 0，否则 soft 404）:', len(home_bad), home_bad[:5])
    ok = (len(rows) == 199 and not dup and not self_loop and not missing
          and not canon_bad and not home_bad)
    print('\\n离线自检:', 'PASS' if ok else 'FAIL')
    return ok

def fetch_one(item, timeout=15):
    s, t, code = item
    rec = {'source': s, 'target': t, 'status': '', 'location': '', 'hops': 0,
           'final': '', 'canonical': '', 'result': 'FAIL', 'note': ''}
    try:
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code_, msg, hdrs, newurl):
                return None
        op = urllib.request.build_opener(NoRedirect)
        r = op.open(urllib.request.Request(s, headers={'User-Agent': 'Mozilla/5.0 301-verify'}),
                    timeout=timeout)
        rec['status'] = r.status
        rec['final'] = r.geturl()
        rec['result'] = 'FAIL'
        rec['note'] = '未返回重定向'
        return rec
    except urllib.error.HTTPError as e:
        rec['status'] = e.code
        loc = e.headers.get('Location', '')
        rec['location'] = loc
        rec['hops'] = 1
        if e.code != 301:
            rec['note'] = '状态码不是 301'
            return rec
        if loc.rstrip('/') != t.rstrip('/'):
            rec['note'] = 'Location 不是目标页（可能多跳/跳首页）'
            return rec
        if 'noindex' in (e.headers.get('X-Robots-Tag', '') or '').lower():
            rec['note'] = '301 响应带 noindex'
            return rec
    except Exception as e:
        rec['note'] = '请求失败: ' + str(e)[:80]
        return rec
    # 跟到最终页
    try:
        r2 = urllib.request.urlopen(urllib.request.Request(
            t, headers={'User-Agent': 'Mozilla/5.0 301-verify'}), timeout=timeout)
        rec['final'] = r2.geturl()
        body = r2.read().decode('utf-8', 'replace')
        c = re.search(r'<link rel="canonical" href="([^"]+)"', body)
        rec['canonical'] = c.group(1) if c else ''
        if r2.status != 200:
            rec['note'] = '目标页非 200'
        elif rec['canonical'].rstrip('/') != t.rstrip('/'):
            rec['note'] = '目标页 canonical 未自指'
        else:
            rec['result'] = 'PASS'
    except Exception as e:
        rec['note'] = '目标页请求失败: ' + str(e)[:70]
    return rec

def online(rows, limit, workers, timeout, out):
    subset = rows[:limit] if limit else rows
    print('=== 在线逐条验证 %d 条（workers=%d） ===' % (len(subset), workers))
    with ThreadPoolExecutor(max_workers=workers) as ex:
        res = list(ex.map(lambda x: fetch_one(x, timeout), subset))
    p = sum(1 for r in res if r['result'] == 'PASS')
    print('PASS %d / %d | FAIL %d' % (p, len(res), len(res) - p))
    for r in res:
        if r['result'] != 'PASS':
            print('  FAIL', r['source'][:78], '|', r['status'], r['note'])
    if out:
        with open(out, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(res[0].keys()))
            w.writeheader(); w.writerows(res)
        print('明细写出:', out)
    return p == len(res)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--online', action='store_true')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--workers', type=int, default=6)
    ap.add_argument('--timeout', type=int, default=15)
    ap.add_argument('--out', default='')
    a = ap.parse_args()
    rows = load()
    ok = offline(rows)
    if a.online:
        ok = online(rows, a.limit, a.workers, a.timeout, a.out) and ok
    print('\\n总判定:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
''', encoding='utf-8')

print('CSV 写出:', OUT, OUT.stat().st_size, 'B | 数据行', len(clean))
print('验收脚本:', VERIFY, VERIFY.stat().st_size, 'B')
