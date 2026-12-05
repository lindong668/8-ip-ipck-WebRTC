# -*- coding: utf-8 -*-
"""v1.37 补丁：M17 遗漏的 5 个中文工具页 + M19 缺「三个相关页面」的 1 页。

文案全部为预写完整句，脚本只做带标记的幂等插入。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'

EXTRA = {
 'base64-tool': (
   'Base64 把 3 个字节编成 4 个字符，输入长度不是 3 的倍数时末尾补 1 或 2 个 =；中文按 UTF-8 字节编码，一个汉字占 3 字节，不能按字符数估长度。',
   '输入 Hello, world 得到 SGVsbG8sIHdvcmxk；输入「中」得到 5Lit 共 4 个字符且无填充，解码后回到原字。删掉末尾的 = 再解码，多数实现仍能还原，但严格校验会报长度错误。'),
 'calorie-calculator': (
   'Mifflin-St Jeor 公式里女性常数是 −161、男性是 +5，选错性别会差 166 千卡；活动系数乘在 BMR 上得到 TDEE，减重缺口不能直接用 TDEE 当摄入量。',
   '女、30 岁、165 厘米、65 千克，BMR = 10×65 + 6.25×165 − 5×30 − 161 = 1370 千卡/日；乘 1.55 得 TDEE 约 2124 千卡/日。把体重改成 70 千克，BMR 增加 50 千卡。'),
 'json-to-typescript': (
   '推导只依据样例里的值，数组为空时无法判断元素类型，生成 unknown[] 而不是 any；字段值有时为 null 会合并成联合类型。',
   '输入 {"id":1,"name":"a","tags":[]} 生成 id: number、name: string、tags: unknown[]；把 tags 改成 ["x"]，同一字段变成 string[]。数字 1.5 会推成 number，不会细分整数。'),
 'markdown-to-html': (
   '转换只处理标准 Markdown 语法，原始 HTML 默认按字面转义还是透传取决于设置；表格与脚注不是所有解析器都支持。',
   '输入 **粗体** 与 [链接](https://example.com) 得到 <strong>粗体</strong> 与带 href 的 <a>；输入 3 行列表得到 <ul> 包 3 个 <li>。把标题写成一个 #，输出 <h1> 而不是 <h2>，层级可核对。'),
 'yaml-json-converter': (
   'YAML 靠缩进分层，Tab 不能当缩进；yes/no 在 YAML 1.1 里可能被解析成布尔，引号包住才是字符串。转换不校验语义，只保证结构等价。',
   '输入 a: 1 换行 b: [2,3] 得到 {"a":1,"b":[2,3]}；把 b 多缩进两格，变成 {"a":{"b":[2,3]}}。数字写成 "1"（带引号）时输出字符串 "1"，与数值 1 的 JSON 类型不同。'),
}

RELATED = {
 'yaml-json-converter': (
   '算完 YAML 与 JSON 互转之后：三个相关页面',
   '这一页处理的是缩进决定层级的两种数据格式，下面三页分别管格式化、表格互转和另一种标记语言的结构。',
   [('/zh/tools/json-formatter/', 'JSON 格式化'),
    ('/zh/tools/csv-json-converter/', 'CSV 与 JSON 互转'),
    ('/zh/tools/xml-formatter/', 'XML 格式化')]),
}


def main():
    n_extra = n_rel = 0
    for slug, (a1, a2) in EXTRA.items():
        p = A / 'zh' / 'tools' / slug / 'index.html'
        t = p.read_text(encoding='utf-8')
        if 'ZHEXTRA_BEGIN' in t:
            continue
        block = ('\n<!-- ZHEXTRA_BEGIN -->\n<section class="zh-extra">\n<h2>使用边界与核对</h2>\n'
                 '<p>%s</p>\n<p>%s</p>\n</section>\n<!-- ZHEXTRA_END -->\n' % (a1, a2))
        if '</main>' in t:
            p.write_text(t.replace('</main>', block + '</main>', 1), encoding='utf-8')
            n_extra += 1

    for slug, (h2, lead, links) in RELATED.items():
        p = A / 'zh' / 'tools' / slug / 'index.html'
        t = p.read_text(encoding='utf-8')
        if '三个相关页面' in t:
            continue
        block = ('<h2 style="font-size:1.3rem;margin:24px 0 12px">%s</h2>\n'
                 '<p style="margin:0 0 12px">%s</p>\n'
                 '<ul style="margin:0 0 12px;padding-left:22px">\n%s\n</ul>\n'
                 % (h2, lead, '\n'.join('<li><a href="%s">%s</a></li>' % x for x in links)))
        anchor = '<h2 style="font-size:1.3rem;margin:24px 0 12px">延伸阅读</h2>'
        if anchor in t:
            p.write_text(t.replace(anchor, block + anchor, 1), encoding='utf-8')
            n_rel += 1
        elif '</main>' in t:
            p.write_text(t.replace('</main>', block + '</main>', 1), encoding='utf-8')
            n_rel += 1

    print('M17 extra pages :', n_extra)
    print('M19 related     :', n_rel)


if __name__ == '__main__':
    main()
