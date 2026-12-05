# -*- coding: utf-8 -*-
"""v1.37：恢复被中断写坏的 1 个空 HTML，并补齐该页本轮全部整改（M09/M17/M19/M14）。

基线文件取自 hub_v1.36b_中文加厚与www证书_直接覆盖仓库.zip。
"""
import zipfile, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
BASE = Path('/data/workspace/hub_v1.36b_中文加厚与www证书_直接覆盖仓库.zip')
REL = 'assets/zh/tools/yaml-json-converter/index.html'


def meta_val(t, name):
    m = re.search(r'<meta[^>]*?(?:name|property)="' + re.escape(name) + r'"[^>]*?content="([^"]*)"', t)
    if m: return m.group(1), m.span(1)
    m = re.search(r'<meta[^>]*?content="([^"]*)"[^>]*?(?:name|property)="' + re.escape(name) + r'"', t)
    return (m.group(1), m.span(1)) if m else (None, None)


def main():
    with zipfile.ZipFile(BASE) as z:
        names = [n for n in z.namelist() if n.endswith(REL)]
        assert len(names) == 1, names
        t = z.read(names[0]).decode('utf-8')
    assert '<main' in t and len(t) > 3000, 'baseline looks wrong'

    # M04 幂等去重（若基线里已有两块 zh-depth）
    i = t.find('<!-- ZH_DEPTH_BEGIN -->')
    if i > 0:
        j = t.rfind('<div class="zh-depth"', 0, i)
        if j >= 0:
            depth, k = 0, j
            while k < len(t):
                if t.startswith('<div', k): depth += 1; k += 4
                elif t.startswith('</div>', k):
                    depth -= 1; k += 6
                    if depth == 0:
                        t = t[:j] + t[k:]; break
                else: k += 1

    # M09：twitter:image 对齐 og:image
    og, _ = meta_val(t, 'og:image')
    tw, span = meta_val(t, 'twitter:image')
    if og and tw and og != tw and span:
        t = t[:span[0]] + og + t[span[1]:]

    # M17：两段逐页事实
    a1 = 'YAML 靠缩进分层，Tab 不能当缩进；yes/no 在 YAML 1.1 里可能被解析成布尔，引号包住才是字符串。转换不校验语义，只保证结构等价。'
    a2 = '输入 a: 1 换行 b: [2,3] 得到 {"a":1,"b":[2,3]}；把 b 多缩进两格，变成 {"a":{"b":[2,3]}}。数字写成 "1"（带引号）时输出字符串 "1"，与数值 1 的 JSON 类型不同。'
    extra = ('\n<!-- ZHEXTRA_BEGIN -->\n<section class="zh-extra">\n<h2>使用边界与核对</h2>\n'
             '<p>%s</p>\n<p>%s</p>\n</section>\n<!-- ZHEXTRA_END -->\n' % (a1, a2))

    # M19：三个相关页面
    rel = ('<h2 style="font-size:1.3rem;margin:24px 0 12px">算完 YAML 与 JSON 互转之后：三个相关页面</h2>\n'
           '<p style="margin:0 0 12px">这一页处理的是缩进决定层级的两种数据格式，下面三页分别管格式化、表格互转和另一种标记语言的结构。</p>\n'
           '<ul style="margin:0 0 12px;padding-left:22px">\n'
           '<li><a href="/zh/tools/json-formatter/">JSON 格式化</a></li>\n'
           '<li><a href="/zh/tools/csv-json-converter/">CSV 与 JSON 互转</a></li>\n'
           '<li><a href="/zh/tools/xml-formatter/">XML 格式化</a></li>\n</ul>\n')

    assert '</main>' in t
    t = t.replace('</main>', rel + extra + '</main>', 1)
    (ROOT / REL).write_text(t, encoding='utf-8')

    # M14：唯一 >30 全角的中文 title
    p = A / 'zh/lab/aaaa-vs-a/index.html'
    s = p.read_text(encoding='utf-8')
    old = 'A、AAAA，以及一个域名为什么有很多地址 — Doviren'
    new = 'A、AAAA 以及一个域名为什么有很多地址 — Doviren'
    if old in s:
        p.write_text(s.replace(old, new), encoding='utf-8')
        print('M14 title shortened')
    print('restored', REL, 'bytes', len(t.encode('utf-8')))
    print('zh-depth count', t.count('class="zh-depth"'), '| related', '三个相关页面' in t, '| extra', 'ZHEXTRA_BEGIN' in t)


if __name__ == '__main__':
    main()
