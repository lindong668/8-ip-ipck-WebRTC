# -*- coding: utf-8 -*-
"""Regenerate sitemap.xml, keeping <lastmod> strictly honest.

Rules (unchanged since v1.26, clarified in v1.31)
--------------------------------------------------
* <lastmod> is optional. On a first release, or a site-wide revision where
  200+ pages change at once, writing one date for all of them tells a crawler
  nothing and looks like a bulk-generated feed. We omit the field instead.
* A date is written ONLY for files explicitly passed via --stamp / --stamp-from-git,
  or for genuinely NEW URLs first entering the sitemap (v1.31).
* Existing lastmod values are preserved and never moved backwards.
* A single commit touching more than MAX_STAMP=40 pages is treated as a
  site-wide revision: no new lastmod at all.
* Dates are always the real Beijing (UTC+8) build date. No invented history,
  no backfilling, no 200-pages-same-day.

Staging rule (2026-12-04): /answers/ URLs are allowlisted to the 14 pilot
pages only (PILOT_ANSWERS). All other answers pages are noindex and excluded
from the sitemap. Run with --stamp <14 pilot files> to lastmod just the pilots.

Batch 1 (2026-12-04): /lab/slices/ pages are thin template slices, now
noindex and excluded from the sitemap (270 -> 246). Files stay online.

Usage (from repo root)
----------------------
  python3 tools/gen_sitemap.py
      Refresh URL set. No new lastmod except first-publish dates for new URLs.

  python3 tools/gen_sitemap.py --stamp assets/lab/index.html assets/zh/lab/index.html
      Write today's date for exactly those changed pages.

  python3 tools/gen_sitemap.py --stamp <files> --stamp-date 2026-12-04
      Stamp those files with 2026-12-04 instead of today (C03 backfill:
      pages actually changed on 2026-12-04 but never stamped). The date
      must not be in the future; an existing newer lastmod is never moved back.

  python3 tools/gen_sitemap.py --stamp-from-git
      Stamp pages changed in the working tree / last commit (used by CI).
"""
import re, os, sys, subprocess
from pathlib import Path
from datetime import datetime, timedelta, timezone

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets'
SM = ASSETS / 'sitemap.xml'
BASE = 'https://hub.piccalc.com'
MAX_STAMP = 40


PILOT_ANSWERS = {
    "https://hub.piccalc.com/answers/bmi-value-175cm-72kg-3f1a98/",
    "https://hub.piccalc.com/zh/answers/bmi-value-175cm-72kg-3f1a98/",
    "https://hub.piccalc.com/answers/loan-value-10000-principal-5-5-apr-36months-e42f74/",
    "https://hub.piccalc.com/zh/answers/loan-value-10000-principal-5-5-apr-36months-e42f74/",
    "https://hub.piccalc.com/answers/tip-value-86-4-bill-18-3people-50f2fe/",
    "https://hub.piccalc.com/zh/answers/tip-value-86-4-bill-18-3people-50f2fe/",
    "https://hub.piccalc.com/answers/discount-value-199-price-25-off-eb05d8/",
    "https://hub.piccalc.com/zh/answers/discount-value-199-price-25-off-eb05d8/",
    "https://hub.piccalc.com/answers/temp-value-32-f-862ae9/",
    "https://hub.piccalc.com/zh/answers/temp-value-32-f-862ae9/",
    "https://hub.piccalc.com/answers/unit-km-value-1km-5f34d3/",
    "https://hub.piccalc.com/zh/answers/unit-km-value-1km-5f34d3/",
    "https://hub.piccalc.com/answers/storage-value-1gib-951784/",
    "https://hub.piccalc.com/zh/answers/storage-value-1gib-951784/",
}


def answers_allowed(loc):
    """Matrix staging (2026-12-04): only the 14 pilot /answers/ pages stay in
    the sitemap. The other 286 answers pages are noindex and must not be
    the sitemap. The bare /answers/ and /zh/answers/ index pages entered the
    sitemap in v1.44 (B04) as genuinely new URLs with first-publish lastmod."""
    if '/answers/' not in loc:
        return True
    if loc in ('https://hub.piccalc.com/answers/',
               'https://hub.piccalc.com/zh/answers/'):
        return True  # v1.44 B04: index pages enter the sitemap (first publish)
    return loc in PILOT_ANSWERS

def url_to_file(loc):
    path = loc.replace(BASE, '', 1).split('?')[0].split('#')[0].strip('/')
    if path == '':
        return ASSETS / 'index.html'
    return ASSETS / path / 'index.html'


def loc_of_file(rel):
    rel = rel.replace('\\', '/')
    if not rel.startswith('assets/'):
        return None
    p = rel[len('assets/'):]
    if p == 'index.html':
        return BASE + '/'
    if p.endswith('/index.html'):
        return BASE + '/' + p[:-len('/index.html')] + '/'
    if p.endswith('.html'):
        return BASE + '/' + p
    return None


def changed_from_git():
    out = []
    for cmd in (['git', 'diff', '--name-only', 'HEAD~1', 'HEAD'],
                ['git', 'diff', '--name-only']):
        try:
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=15)
            if r.returncode == 0:
                out += [x.strip() for x in r.stdout.splitlines() if x.strip()]
        except Exception:
            pass
    return sorted(set(out))


def main():
    args = sys.argv[1:]
    stamp_files = []
    if '--stamp-from-git' in args:
        stamp_files = changed_from_git()
    elif '--stamp' in args:
        i = args.index('--stamp')
        stamp_files = []
        j = i + 1
        while j < len(args):
            a = args[j]
            if a == '--stamp-date':
                j += 2  # 跳过 --stamp-date 及其日期值，不当作文件
                continue
            if a.startswith('--'):
                break
            stamp_files.append(a)
            j += 1

    today = (datetime.now(timezone.utc) + timedelta(hours=8)).strftime('%Y-%m-%d')
    stamp_date = None
    if '--stamp-date' in args:
        i = args.index('--stamp-date')
        if i + 1 >= len(args) or args[i + 1].startswith('--'):
            print('ERROR: --stamp-date 需要一个 YYYY-MM-DD 日期')
            sys.exit(2)
        stamp_date = args[i + 1]
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', stamp_date):
            print('ERROR: --stamp-date 格式应为 YYYY-MM-DD，如 2026-12-04')
            sys.exit(2)
        if stamp_date > today:
            print('ERROR: --stamp-date 不能是未来日期（今天 %s）' % today)
            sys.exit(2)
    stamp_locs = {x for x in (loc_of_file(f) for f in stamp_files) if x}
    if len(stamp_locs) > MAX_STAMP:
        print('guard: %d files > MAX_STAMP=%d, no new lastmod written' % (len(stamp_locs), MAX_STAMP))
        stamp_locs = set()
        stamp_files = []

    old = SM.read_text(encoding='utf-8') if SM.exists() else ''
    locs = [l for l in re.findall(r'<loc>([^<]+)</loc>', old) if answers_allowed(l) and '/lab/slices/' not in l]
    prev = dict(re.findall(r'<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>', old))
    # First release: every URL would look "new". Do NOT write 200 identical dates.
    is_first_release = '<loc>' not in old
    new_locs = set()

    for dp, dn, fn in os.walk(ASSETS):
        if 'geo' in dp.split(os.sep) or 'flags' in dp.split(os.sep) or 'shots' in dp.split(os.sep):
            continue
        for f in fn:
            if f == 'index.html':
                rel = os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, '/')
                loc = loc_of_file(rel)
                if loc and loc not in locs and '/404' not in loc and answers_allowed(loc) and '/lab/slices/' not in loc:
                    locs.append(loc)
                    new_locs.add(loc)

    # A batch of >40 new pages is a site-wide revision, not a content update.
    stamp_new = (not is_first_release) and 0 < len(new_locs) <= MAX_STAMP

    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    n_new = 0
    for loc in locs:
        if loc in stamp_locs:
            d = stamp_date or today
            if loc in prev and prev[loc] > d:
                d = prev[loc]
            if loc not in prev or d != prev[loc]:
                n_new += 1
            lines.append('  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (loc, d))
        elif stamp_new and loc in new_locs and loc not in prev:
            # Genuinely new URL: write its real first-publish date, nothing else.
            lines.append('  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (loc, today))
            n_new += 1
        elif loc in prev:
            lines.append('  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (loc, prev[loc]))
        else:
            lines.append('  <url><loc>%s</loc></url>' % loc)
    lines.append('</urlset>')
    SM.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    total = len(locs)
    stamped = sum(1 for x in lines if '<lastmod>' in x)
    print('sitemap: %d urls, %d with lastmod (%d newly stamped %s)' %
          (total, stamped, n_new, stamp_date or today))
    if new_locs:
        print('new URLs: %d, first-publish-date written: %s' %
              (len(new_locs), 'yes' if stamp_new else 'no (first release or >%d at once)' % MAX_STAMP))
    if stamp_files:
        print('stamped files:', ', '.join(sorted(stamp_files))[:400])


if __name__ == '__main__':
    main()
