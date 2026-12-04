# -*- coding: utf-8 -*-
"""v1.37：中文页 43 条 figcaption 逐页化。

v1.32 给中英插图统一写过一句「点图在当前页放大，不会跳到单独图片地址」，
英文页已在 fix_lab_copy.py 里逐页重写，中文页这一批同样要拆掉模板句。
文案全部预写，脚本只做精确替换，幂等。
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
CSV = '/lab/data/measurement-2026-12-02.csv'

ZH_CAPS = {
 'zh/lab/index.html': '图 · 八个公共解析器 A 查询的时延中位数与应答率，单一出口，2026-12-02。数据：' + CSV + '。',
 'zh/lab/aaaa-vs-a/index.html': '图 · 十个域名、八个解析器上 A 与 AAAA 的应答率。数据：' + CSV + '。',
 'zh/lab/mx-lookup/index.html': '图 · 十个域名实测的 MX 应答类型分布。数据：' + CSV + '。',
 'zh/lab/public-resolvers/index.html': '图 · 每个解析器 70 次查询的时延中位数，同一出口。数据：' + CSV + '。',
 'zh/lab/record-coverage/index.html': '图 · 十域名下各 DNS 记录类型的应答率。数据：' + CSV + '。',
 'zh/lab/ttl-cache/index.html': '图 · 同一条 NS 记录在八个解析器上的剩余 TTL。数据：' + CSV + '。',
 'zh/lab/txt-records/index.html': '图 · 十个域名返回的不同 TXT 应答形态。数据：' + CSV + '。',
 'zh/lab/type-mismatch/index.html': '图 · 24 条应答段里缺所查类型的记录。数据：' + CSV + '。',

 'zh/guides/ai-tools-for-content-creators/index.html': '图 · 写作、编辑到发布各环节对应的工具类别。来源：上文的对照表。',
 'zh/guides/best-free-background-removers/index.html': '图 · 五款去背景工具的导出尺寸上限与注册要求。来源：上文的对照表。',
 'zh/guides/compress-images-without-losing-quality/index.html': '图 · 三档压缩设置下的文件体积与观感对照。来源：上文的对照表。',
 'zh/guides/developer-tools-that-save-time/index.html': '图 · 八款开发者工具按省掉的步骤归类。来源：上文的对照表。',
 'zh/guides/free-photoshop-alternatives/index.html': '图 · 网页编辑器在图层、格式与导出上的支持范围。来源：上文的对照表。',
 'zh/guides/online-pdf-tools-compared/index.html': '图 · Smallpdf、iLovePDF、PDF24 按任务划分的免费额度。来源：上文的对照表。',
 'zh/guides/dns/index.html': '图 · 一次 DNS 查询会返回哪些记录类型、每个字段怎么读。来源：上文的查询示例。',
 'zh/guides/index.html': '图 · 五组指南各自回答的问题。来源：上文的分组列表。',
 'zh/nav/index.html': '图 · 二十篇评测按用途归好的工具目录。来源：上文的目录表。',

 'zh/nav/tools/base64-encode/index.html': '图 · 编码与解码方向，以及补齐 = 的规则。来源：上文的评测对照。',
 'zh/nav/tools/calchub/index.html': '图 · 九个计算器及各自结果下方印出的公式。来源：上文的评测对照。',
 'zh/nav/tools/chatpdf/index.html': '图 · 文档体积上限与免费档允许的问题类型。来源：上文的评测对照。',
 'zh/nav/tools/cloudconvert/index.html': '图 · 按格式族划分的输入与输出支持范围。来源：上文的评测对照。',
 'zh/nav/tools/convert-case/index.html': '图 · 大小写规则及改写前后的例子。来源：上文的评测对照。',
 'zh/nav/tools/convertio/index.html': '图 · 支持的输入格式与免费转换额度。来源：上文的评测对照。',
 'zh/nav/tools/epoch-converter/index.html': '图 · Unix 秒、毫秒与 UTC 可读时间并排。来源：上文的评测对照。',
 'zh/nav/tools/favicon-io/index.html': '图 · 三条生成路径各自产出的图标尺寸。来源：上文的评测对照。',
 'zh/nav/tools/firefly/index.html': '图 · 点数消耗、素材授权与公有领域范围。来源：上文的评测对照。',
 'zh/nav/tools/ilovepdf/index.html': '图 · 合并、拆分、提取、解锁、加密各自的限制。来源：上文的评测对照。',
 'zh/nav/tools/jsonlint/index.html': '图 · 解析器面对尾逗号、注释与深层嵌套的表现。来源：上文的评测对照。',
 'zh/nav/tools/paraphraser/index.html': '图 · 改写模式与每种模式可接受的文本长度。来源：上文的评测对照。',
 'zh/nav/tools/pdf24/index.html': '图 · 网页版功能与 Windows 离线版的差别。来源：上文的评测对照。',
 'zh/nav/tools/photopea/index.html': '图 · 格式支持、免费档限制与实手编辑核查点。来源：上文的评测对照。',
 'zh/nav/tools/piccalc/index.html': '图 · 从抠图到证件照、全程本地完成的图片任务。来源：上文的评测对照。',
 'zh/nav/tools/regex101/index.html': '图 · 各正则引擎流派及匹配行为差异。来源：上文的评测对照。',
 'zh/nav/tools/remove-bg/index.html': '图 · 边缘质量、预览分辨率与点数档位。来源：上文的评测对照。',
 'zh/nav/tools/smallpdf/index.html': '图 · 界面、任务清单与每日免费次数。来源：上文的评测对照。',
 'zh/nav/tools/tinypng/index.html': '图 · PNG 与 JPEG 样例的量化压缩结果。来源：上文的评测对照。',
 'zh/nav/tools/uuid-generator/index.html': '图 · RFC 4122 各版本及变体位所在。来源：上文的评测对照。',

 'zh/tools/category/convert/index.html': '图 · 十个换算工具及各自接受的单位。来源：上文的工具清单。',
 'zh/tools/category/finance/index.html': '图 · 十个财务工具各自需要的输入。来源：上文的工具清单。',
 'zh/tools/category/generate/index.html': '图 · 十个生成器分别产出什么。来源：上文的工具清单。',
 'zh/tools/category/health/index.html': '图 · 十个健康生活工具及其测量区间。来源：上文的工具清单。',
 'zh/tools/category/text/index.html': '图 · 十个文本与代码工具及其输入格式。来源：上文的工具清单。',
 'zh/tools/index.html': '图 · 56 个工具按五类排布的全貌。来源：上文的工具清单。',
}

CAP_RE = re.compile(r'<figcaption[^>]*>[\s\S]*?</figcaption>')


def main():
    n = 0
    for rel, cap in ZH_CAPS.items():
        p = A / rel
        if not p.exists():
            print('MISS', rel); continue
        t = p.read_text(encoding='utf-8')
        if '<figcaption>' + cap + '</figcaption>' in t:
            continue
        new, k = CAP_RE.subn('<figcaption>' + cap + '</figcaption>', t, count=1)
        if k:
            p.write_text(new, encoding='utf-8'); n += 1
    print('zh captions rewritten:', n, '/', len(ZH_CAPS))


if __name__ == '__main__':
    main()
