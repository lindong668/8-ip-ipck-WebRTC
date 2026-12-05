# -*- coding: utf-8 -*-
"""v1.38 · M17 把 43 个中文工具页补到 1800（去重后 main 纯文本）。

文案全部来自 tools/v138_zh1800_data.py 的逐页预写常量；
脚本只做「带幂等标记的插入」，不生成句子、不截断、不跨页复用。
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
sys.path.insert(0, str(Path(__file__).resolve().parent))
from v138_zh1800_data import DATA  # noqa: E402


def main_len(t):
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', t)
    if not m:
        return 0
    return len(re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', m.group(1))))


def block(cap, heads, rows, p1, p2):
    tr = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % r for r in rows)
    return ('\n<!-- ZH1800_BEGIN -->\n<section class="zh-param">\n'
            '<h2>%s</h2>\n<table><caption>%s · 本页参数与边界</caption>'
            '<thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
            '<tbody>%s</tbody></table>\n<p>%s</p>\n<p>%s</p>\n'
            '</section>\n<!-- ZH1800_END -->\n' % (cap, cap, heads[0], heads[1], heads[2], tr, p1, p2))


def main():
    n = 0
    for slug, (cap, heads, rows, p1, p2) in DATA.items():
        p = A / 'zh' / 'tools' / slug / 'index.html'
        if not p.exists():
            print('MISS', slug); continue
        t = p.read_text(encoding='utf-8')
        if 'ZH1800_BEGIN' in t:
            continue
        before = main_len(t)
        t2 = t.replace('</main>', block(cap, heads, rows, p1, p2) + '</main>', 1)
        p.write_text(t2, encoding='utf-8')
        after = main_len(t2)
        n += 1
        print('  %-28s %4d -> %4d (+%d)' % (slug, before, after, after - before))
    print('pages patched:', n)


if __name__ == '__main__':
    main()
