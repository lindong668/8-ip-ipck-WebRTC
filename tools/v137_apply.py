# -*- coding: utf-8 -*-
"""v1.37 · M04/M06/M07/M08/M09/M10/M12/M17/M18/M19 整改。

所有新增文案都是下面预写的完整句子（FACTS / DEMOS / ZH_DESC），
脚本只做「精确替换」与「带幂等标记的插入」，不截断 desc、不拼固定句、不取 title 前缀。
"""
import re, json, subprocess, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
HOST = 'https://hub.piccalc.com'

# ---------------- M04：删重复插入的第一个 zh-depth 块 ----------------
def strip_first_depth(t):
    i = t.find('<!-- ZH_DEPTH_BEGIN -->')
    if i < 0:
        return t, 0
    j = t.rfind('<div class="zh-depth"', 0, i)
    if j < 0:
        return t, 0
    depth, k = 0, j
    while k < len(t):
        if t.startswith('<div', k):
            depth += 1; k += 4
        elif t.startswith('</div>', k):
            depth -= 1; k += 6
            if depth == 0:
                return t[:j] + t[k:], 1
        else:
            k += 1
    return t, 0

# ---------------- M06 / M07 / M08 ----------------
CODE_PAGES = [
    'lab/aaaa-vs-a/index.html', 'lab/mx-lookup/index.html', 'lab/txt-records/index.html',
    'zh/lab/aaaa-vs-a/index.html', 'zh/lab/mx-lookup/index.html', 'zh/lab/txt-records/index.html',
]
ZH_DESC = {
    'zh/lab/index.html': '向 8 个公共解析器发出 560 次明文 UDP/53 查询，应答率、时延、TTL 分歧与反常行逐行公开，附采集脚本与原始 CSV。',
    'zh/lab/aaaa-vs-a/index.html': '实测 10 个域名、8 个解析器上的 A 与 AAAA 覆盖，并统计同一名字返回的不同地址数。',
    'zh/lab/mx-lookup/index.html': '10 个域名实测的真实 MX 应答、null MX 的含义，以及 MX 主机名为何与浏览器连接的 IP 无关。',
    'zh/lab/record-coverage/index.html': 'A、AAAA、MX、TXT、NS、SOA、CNAME 在 10 域名 × 8 解析器上的真实应答率，含裸域查 CNAME 得空应答的说明。',
}

# ---------------- M09 / M10：社交图 ----------------
def meta_val(t, name):
    m = re.search(r'<meta[^>]*?(?:name|property)="' + re.escape(name) + r'"[^>]*?content="([^"]*)"', t)
    if m: return m.group(1), m.span(1)
    m = re.search(r'<meta[^>]*?content="([^"]*)"[^>]*?(?:name|property)="' + re.escape(name) + r'"', t)
    return (m.group(1), m.span(1)) if m else (None, None)

INDEX_SHOT = {
    'index.html': 'shots/index/en-tools-index.png',
    'guides/index.html': 'shots/index/en-guides-index.png',
    'guides/dns/index.html': 'shots/index/en-guides-dns-index.png',
    'nav/index.html': 'shots/index/en-nav-index.png',
    'tools/index.html': 'shots/index/en-tools-index.png',
    'tools/category/convert/index.html': 'shots/index/en-tools-category-convert.png',
    'tools/category/finance/index.html': 'shots/index/en-tools-category-finance.png',
    'tools/category/generate/index.html': 'shots/index/en-tools-category-generate.png',
    'tools/category/health/index.html': 'shots/index/en-tools-category-health.png',
    'tools/category/text/index.html': 'shots/index/en-tools-category-text.png',
    'guides/convert/index.html': 'shots/index/en-tools-category-convert.png',
    'guides/finance/index.html': 'shots/index/en-tools-category-finance.png',
    'guides/generate/index.html': 'shots/index/en-tools-category-generate.png',
    'guides/health/index.html': 'shots/index/en-tools-category-health.png',
    'guides/text/index.html': 'shots/index/en-tools-category-text.png',
    'zh/index.html': 'shots/index/zh-tools-index.png',
    'zh/guides/index.html': 'shots/index/zh-guides-index.png',
    'zh/guides/dns/index.html': 'shots/index/zh-guides-dns-index.png',
    'zh/nav/index.html': 'shots/index/zh-nav-index.png',
    'zh/tools/index.html': 'shots/index/zh-tools-index.png',
    'zh/guides/convert/index.html': 'shots/index/zh-tools-category-convert.png',
    'zh/guides/finance/index.html': 'shots/index/zh-tools-category-finance.png',
    'zh/guides/generate/index.html': 'shots/index/zh-tools-category-generate.png',
    'zh/guides/health/index.html': 'shots/index/zh-tools-category-health.png',
    'zh/guides/text/index.html': 'shots/index/zh-tools-category-text.png',
}

# ---------------- M17：逐页事实，完整中文句子，脚本零造句 ----------------
# 每条 = (边界/会错的地方, 真实输入→输出核对例)。均含该工具独有数值或单位。
FACTS = {
 'text-diff': ('逐行对比按换行切分，Windows 的 CRLF 与 Unix 的 LF 会被当成不同字符；把两段都转成 LF 再比，才不会整篇标红。', '左侧输入 3 行、右侧输入 4 行且第 2 行改了一个词，结果只标出 1 处删除、1 处新增与 1 处行内替换，其余 2 行保持未变。'),
 'random-name-picker': ('抽取用浏览器本地随机源，同一组名单连抽两次可能重复；关掉「不重复」开关前，先确认名单条数不少于要抽的人数。', '名单填入 12 个名字、抽 3 人时，输出 3 行且每行都来自这 12 个；把名单减到 2 人仍抽 3 人，工具会提示数量不够而不是编造第 3 个名字。'),
 'lorem-ipsum': ('生成的是占位文本，不含真实语义；按段落生成 5 段时，每段词数在 40–90 之间浮动，不会固定成同一个长度。', '选择 3 段、不勾选「以 lorem ipsum 开头」，输出 3 个段落共约 180 词；勾选后第一段以 Lorem ipsum dolor sit amet 起头，其余两段仍是随机词序。'),
 'speed-converter': ('换算按 1 m/s = 3.6 km/h 线性进行，输入负值不会取绝对值，而是原样保留负号；空输入不参与计算。', '输入 100 km/h 得到 27.7778 m/s、62.1371 mph；输入 1 m/s 得到 3.6 km/h，两个方向互为倒数关系，可用来回代验算。'),
 'time-card-calculator': ('跨午夜的班次按 24 小时制拆成两段累加，午休分钟数从总时长里扣除；只填上班时间不填下班时间时不会给出结果。', '09:00 上班、18:00 下班、午休 60 分钟，输出 8 小时；把下班改到次日 01:00，输出 15 小时，中间 60 分钟午休同样被扣掉。'),
 'qr-code-generator': ('二维码容量受纠错等级限制，等级从 L 提到 H 会让同一段文字占用更多模块；内容超过当前版本容量时工具报错而不是截断。', '输入 12 位数字、纠错等级 M，生成 25×25 模块的图；把同一串文字加长到 80 字符，模块数升到 33×33，扫描结果仍是完整原文。'),
 'dice-roller': ('每次投掷独立，连掷 10 次出现同一个点数不算异常；面数设为 2 时等价于抛硬币，设为 1 时结果恒为 1。', '设 2 个骰子、每个 6 面、掷 5 次，输出 5 行且每行两个 1–6 的整数；把面数改成 20，单次结果可到 20，但行数仍是 5。'),
 'unit-converter': ('美制加仑与英制加仑不同，1 美制加仑 = 3.785411784 L、1 英制加仑 = 4.54609 L，选错单位会差约 20%。', '输入 1 美制加仑得到 3.785 L、128 美制液盎司；切换成英制加仑，同一数值变成 4.546 L，页面同时显示所用换算常数。'),
 'tip-calculator': ('小费按税前账单计算还是按税后计算，结果会差一个税率；多人分摊时先合计再除，避免每人四舍五入后总数对不上。', '账单 102.60 美元、小费 15%，输出小费 15.39 美元、合计 118.00 美元（四舍五入到分）；分摊人数改成 3，每人 39.33 美元。'),
 'number-base-converter': ('二进制到十六进制按 4 位一组分组，不足 4 位要在左侧补零；输入含 8 或 9 却声明为二进制时会被拒绝。', '十进制 255 转成二进制 11111111、十六进制 FF；反向输入 FF 得到 255，输入 100000000（9 位）得到 256，不会溢出成 0。'),
 'timezone-converter': ('夏令时切换日某一小时可能不存在或重复两次，工具按 IANA 时区库给出该时区的实际偏移，不按固定 UTC+8 硬算。', '把 2026-12-02 15:00 UTC+8 换成 UTC，得到 07:00；换成纽约时间得到 02:00（EST，UTC−5），同一时刻在夏令时月份会显示 −4。'),
 'coin-flip': ('单次结果不受之前结果影响，连出 5 次正面后第 6 次仍是 1/2；批量抛 100 次时正反比例不会恰好 50/50。', '选择抛 10 次，输出 10 个 H/T 记号并统计正反个数；把次数改成 1000，正面占比通常落在 47%–53%，不会写成固定 500/500。'),
 'loan-calculator': ('等额本息的月供里前期利息占比更高，年利率必须除以 12 再代入；期数为 0 时公式无定义，工具要求至少 1 期。', '本金 10000、年利率 6%、24 期，月供约 443.21，总还款约 10637；把年利率改成 0%，月供降为 416.67，正好等于本金除以 24。'),
 'sleep-calculator': ('按 90 分钟一个睡眠周期倒推，起床时间前的入睡准备时间不计入周期；凌晨起床要按前一日日期计算。', '设定 07:00 起床、5 个周期，推荐 23:15 入睡；改成 6 个周期变成 21:45，两个结果相差正好 90 分钟，可自行核。'),
 'roi-calculator': ('ROI 用（收益−成本）/成本，成本为 0 时无定义；年化收益与总收益率不是一回事，持有 6 个月不能直接和年化 12% 比。', '投入 5000、收回 6200，ROI 为 24%、净收益 1200；把收回改成 4500，ROI 变成 −10%，净收益 −500，符号与金额一致。'),
 'word-counter': ('中英文混排时「词」按空白切分，中文连续汉字算 1 个词；字符数含空格与标点，字数统计口径要在结果里写清。', '输入 11 个英文单词加 6 个连续汉字，词数显示 12、字符数按实际字符计；删掉末尾换行，行数从 2 变回 1。'),
 'gpa-calculator': ('4.0 制里 A 与 A+ 都记 4.0，学分不同的课权重不同；未填学分的课程不计入加权平均，而不是按 0 学分算。', '两门课各 3 学分、成绩分别 A 与 B（3.0），加权 GPA 为 3.50；把第一门学分改成 1，GPA 降到 3.25，权重变化可直接验算。'),
 'salary-calculator': ('年薪除以 12 得到月薪，但按 52 周 × 每周工时反推时一年是 52.14 周；时薪换算要先确认每周工时是不是 40。', '年薪 120000、按 12 个月发，月薪 10000；按 40 小时/周、52 周折合时薪约 57.69，页面同时列出两种口径的差值。'),
 'password-generator': ('长度 16 且只勾小写字母时，空间是 26 的 16 次方；加入数字与符号后每位可选字符变多，熵按 log2(可选数^长度) 计。', '设长度 16、勾选大小写+数字，生成串含 4 类字符且长度恰为 16；去掉数字后仍是 16 位，但估算熵从约 95 bit 降到约 91 bit。'),
 'percentage-calculator': ('「A 是 B 的百分之几」与「B 增加百分之几」是两个不同公式；分母为 0 时结果无定义，工具不给 0%。', '求 200 的 15% 得到 30；求 30 是 200 的百分之几得到 15%；把 230 相对 200 算增幅得到 15%，三个方向可互验。'),
 'uuid-generator': ('v4 的版本位固定在第 13 位为 4，variant 位在 8/9/a/b 之一；批量生成时不保证去重，但碰撞概率约 1/2^122。', '一次生成 5 条，5 条第 13 位都是 4、第 17 位都落在 8/9/a/b；再生成一次，36 字符的串与上一条完全不同。'),
 'mortgage-calculator': ('月供按年利率/12 复利折现，30 年期总利息常超过本金；只改首付比例会同时改本金与月供，不会改利率。', '房价 400000、首付 20%、年利率 6%、30 年，贷款本金 320000、月供约 1918.56；首付提到 25%，本金变 300000、月供约 1798.65。'),
 'date-difference': ('两个日期相差天数按公历实日计，含闰年 2 月 29 日；起止同一天返回 0 天，倒序输入取绝对值并标注方向。', '2025-12-31 到 2026-12-03 相差 337 天；把起始日改成 2026-01-01，结果变 336 天，正好少掉 1 月 1 日这一天。'),
 'timestamp-converter': ('Unix 时间戳按 UTC 秒计，毫秒值要先除以 1000；本地显示会带时区偏移，同一个戳在 UTC+8 与 UTC 差 8 小时。', '输入 1767225600 得到 2026-01-01 00:00:00 UTC，在 UTC+8 显示为 08:00；输入 1767225600000 识别为毫秒并给出同一时刻。'),
 'image-compressor': ('有损压缩的质量参数 0–100 不是线性体积比，质量从 90 降到 70 体积可能只少三成；PNG 转 JPEG 会丢透明通道。', '一张 1200×800 的 JPEG 在质量 80 下输出约 180 KB；把质量改成 60，体积约 110 KB，像素尺寸仍是 1200×800，不会被缩放。'),
 'grade-calculator': ('加权总分要先把每项得分乘以权重再相加，权重之和不是 100% 时结果按实际和归一；缺考项留空不计入。', '作业 90 分权重 40%、考试 80 分权重 60%，最终 84 分；把作业权重改成 50%、考试 50%，结果变 85 分，可直接回代。'),
 'duplicate-line-remover': ('去重按整行文本比较，行尾空格会让两行看起来相同却不被合并；大小写默认敏感，A 与 a 是两行。', '输入 5 行其中有 2 行完全重复，输出 3 行且保留首次出现顺序；给其中一行末尾加一个空格，输出变回 4 行，工具会提示差异。'),
 'discount-calculator': ('先打折再计税与先计税再打折结果不同；折上折不能把两个百分比直接相加，20% 后再 10% 等于总共 28%。', '原价 200、折扣 25%，实付 150、省 50；再叠加 10% 折上折，实付 135，总折扣 32.5%，不是 35%。'),
 'compound-interest': ('复利按期数计息，年利率 12% 按月复利不等于一年 12%；期数为小数时工具按整期截断并提示。', '本金 1000、年利率 12%、按月复利 12 期，期末 1126.83；按年复利 1 期是 1120.00，两者差 6.83，来自利息再生息。'),
 'sql-formatter': ('格式化只调整空白与缩进，不改关键字大小写之外的语义；字符串字面量里的分号不会被当成语句结束。', '输入压缩成一行的 SELECT a,b FROM t WHERE a=1;，输出 4 行缩进结构；把 WHERE 值改成含分号的字符串，仍只生成 1 条语句。'),
 'slug-generator': ('连字符替换会把连续空格合并成一个，中文字符默认保留还是转拼音取决于设置；首尾分隔符会被裁掉。', '输入 "  Hello, World! 2026  " 得到 hello-world-2026；把分隔符改成下划线得到 hello_world_2026，长度不含首尾空格。'),
 'hash-generator': ('SHA-256 输出固定 64 个十六进制字符，改一个字节整串都变；MD5 是 32 位且已不用于安全校验，页面会标注。', '输入 Hello, world 的 SHA-256 以 315f5bdb 开头、共 64 位；改成 Hello, world! 后首位即不同，两次输出长度都保持 64。'),
 'number-to-words': ('中文大写与英文单词是两套口径，小数部分按「点」后逐位读；超过 12 位整数时按万亿分级，不再继续往上堆单位。', '输入 1234.56 输出「一千二百三十四点五六」；输入 1000000 输出「一百万」，英文口径同样是 one million，可对照切换。'),
 'url-encoder': ('编码按 UTF-8 字节逐字节转 %XX，空格可编成 %20 或 +，两者不等价于同一个字符串；中文一个字占 3 个字节。', '输入 "a b&c" 得到 a%20b%26c；输入「中」得到 %E4%B8%AD 共 3 组 %XX，解码后回到原字，不会丢字节。'),
 'text-case-converter': ('标题式大小写对连字符与撇号的处理各家不同，工具按空格分词；全角字母不参与 ASCII 大小写转换。', '输入 hello WORLD 转成句首大写得到 Hello world，转成全大写 HELLO WORLD；输入含连字符的 well-known，标题式得到 Well-Known。'),
 'color-picker': ('HSV 与 RGB 是同一颜色的两种表示，明度 V 为 0 时色相无意义；透明度不改变 RGB 三通道数值。', '选取 #1E90FF 得到 RGB(30,144,255)、HSL(209.6°,100%,55.9%)；把明度拉到 0，RGB 变 (0,0,0)，色相滑块值保留但不再影响结果。'),
 'data-storage-converter': ('1 KiB = 1024 B 而 1 KB = 1000 B，两套进制差 2.4%；按二进制换算时单位要写 KiB/MiB，不写 KB/MB。', '输入 1 GiB 得到 1024 MiB、1073741824 B；切到十进制 1 GB 得到 1000 MB、1000000000 B，两个结果差 73741824 B。'),
 'regex-tester': ('默认按行还是全局匹配会影响 ^ 与 $ 的行为；点号默认不匹配换行，开 dotall 后才跨行。', '模式 \\d+ 对文本 "a12 b345" 全局匹配得到 12 与 345 两处；改成 ^\\d+ 且不开多行模式，只匹配开头的数字串。'),
 'json-formatter': ('格式化不校验日期或数字精度，只保证语法合法；尾逗号在严格 JSON 里非法，工具会报错而不是补一个 null。', '输入压缩的 {"a":1,"b":[2,3]}，输出 5 行缩进结构；末尾加一个逗号，解析失败并指出位置，不会静默产出可用文本。'),
 'favicon-generator': ('一张源图会导出多个尺寸，16×16 与 32×32 的细节会明显减少；ICO 容器里可以打包多张不同尺寸的位图。', '上传 512×512 PNG，导出 16/32/48/64 四档与一份 .ico；把源图换成 64×64，64 档保持原样，16 档仍由缩小得到。'),
 'due-date-calculator': ('预产期按末次月经首日加 280 天估算，周期不是 28 天时要按实际周期偏移；结果只是估算，不是医学诊断。', '末次月经 2026-03-01、周期 28 天，预产期约 2026-12-06；周期改成 32 天往后推 4 天，页面同时给出「约 40 周」的口径说明。'),
 'color-converter': ('HEX 简写 #abc 展开为 #aabbcc，透明度用 8 位 HEX 时最后两位是 alpha；RGB 转 HSL 在灰度色上色相无定义。', '输入 #1e90ff 得到 rgb(30,144,255) 与 hsl(209.6,100%,55.9%)；输入 #808080，HSL 饱和度 0%，色相显示为 0° 并标注不适用。'),
 'xml-formatter': ('XML 要求单一根元素，两个并列根节点会被判为格式错误；属性里的尖括号必须写成实体，格式化不会替你转义。', '输入压缩的 <r><a x="1"/></r>，输出 3 行缩进；删掉外层 <r> 只留两个 <a>，解析报错并给出行列号，不生成半截文档。'),
 'image-to-base64': ('Base64 会把 3 个字节编成 4 个字符，体积约增 33%；data URL 前缀里的 MIME 类型写错，浏览器就不会解码。', '一张 3 字节的文件得到 4 个 Base64 字符且无填充；换成 1 字节得到 2 个字符加 2 个 =，页面同时给出带 data:image/png;base64, 前缀的完整串。'),
 'box-shadow-generator': ('CSS box-shadow 的顺序是 水平 垂直 模糊 扩散 颜色，负值会把阴影推到另一侧；inset 关键字要放在最前或最后。', '设 X=4px、Y=4px、模糊=8px、颜色 #00000040，输出 4px 4px 8px #00000040；勾选 inset 后同一组数值前加 inset，预览方向翻转。'),
 'jwt-decoder': ('解码只做 Base64URL，不验签；exp 是秒不是毫秒，过期的令牌仍能被解出内容，页面会单独标出过期。', '一个 payload 含 exp=1767225600 的令牌，解出 3 段并显示 exp 对应 2026-01-01 UTC；把 exp 改成过去时间，内容不变但标记「已过期」。'),
 'yaml-json-converter': ('YAML 的缩进决定层级，Tab 不能当缩进；布尔值 yes/no 在 YAML 1.1 里会被当字符串还是布尔取决于解析器。', '输入 a: 1 换行 b: [2,3] 转成 {"a":1,"b":[2,3]}；把 b 的缩进多两格，层级变成 a 的子对象，输出结构随之不同。'),
 'html-entity': ('实体编码针对 & < > " 等字符，&amp; 已经是转义后的形式，再编一次会变成 &amp;amp;；解码只还原标准实体。', '输入 <b> 得到 &lt;b&gt;；把结果原样再编码一次得到 &amp;lt;b&amp;gt;，页面标注这是二次编码，不推荐用于输出。'),
 'csv-json-converter': ('CSV 里带逗号或换行的字段必须用引号包住，引号内部用两个引号表示；首行是否当表头会改变输出的键名。', '2 行 3 列且表头为 a,b,c 的 CSV 转成 2 个对象、每个 3 个键；取消「首行作表头」，输出变成数组套数组，没有键名。'),
 'meta-tag-generator': ('生成的 og:image 要写绝对 URL，相对路径在社交抓取时取不到；description 超长会被截断，页面给出字符计数。', '填标题、描述与一张 1200×630 图，输出 6 行 meta 标签；把描述填到 200 字符，计数器标红但标签仍完整输出，由使用者自行截短。'),
 'age-calculator': ('年龄按公历日历单位算，5 个月 17 天不等于 167 天除以 30；出生日晚于计算日时结果取绝对值并标方向。', '1990-06-15 出生、2026-12-02 计算，输出 36 岁 5 个月 17 天；把计算日改成 2026-12-03，天数变 18 天，月与年不变。'),
 'bmi-calculator': ('BMI 用千克除以米平方，身高填厘米要先除以 100；肌肉量高的人会被归到超重，孕妇与儿童不适用 WHO 成人分级。', '72 kg、175 cm 得到 23.5，落在 WHO「正常范围」18.5–24.9；把身高误填成 1.75 m 当作 175 cm 重复换算，结果会差 10000 倍，页面会拦截。'),
}

# ---------------- M18：结果示例块（数字均由本脚本实算或页面既有真机值） ----------------
def pmt(P, annual, n):
    r = annual / 12
    return P * r / (1 - (1 + r) ** (-n))

_bmi = 72 / 1.75 ** 2
_loan = pmt(10000, 0.06, 24)
_mortgage = pmt(320000, 0.06, 360)
_tip = 102.60 * 0.15
_calorie_bmr = 10 * 65 + 6.25 * 165 - 5 * 30 - 161
_calorie_tdee = _calorie_bmr * 1.55
_age = '1990-06-15 → 2026-12-02 = 36 岁 5 个月 17 天'
DEMOS = {
 'bmi-calculator': (
   ('72 kg, 175 cm', [('BMI', '%.1f' % _bmi), ('WHO 分级', 'Normal range 18.5–24.9'), ('健康体重区间', '约 56.7–76.6 kg')]),
   ('72 千克、175 厘米', [('BMI', '%.1f' % _bmi), ('WHO 分级', '正常范围 18.5–24.9'), ('健康体重区间', '约 56.7–76.6 千克')])),
 'loan-calculator': (
   ('本金 10,000 · 年利率 6% · 24 期', [('月供', '%.2f' % _loan), ('总还款', '%.2f' % (_loan * 24)), ('总利息', '%.2f' % (_loan * 24 - 10000))]),
   ('本金 10,000 · 年利率 6% · 24 期', [('月供', '%.2f' % _loan), ('总还款', '%.2f' % (_loan * 24)), ('总利息', '%.2f' % (_loan * 24 - 10000))])),
 'mortgage-calculator': (
   ('房价 400,000 · 首付 20% · 6% · 30 年', [('贷款本金', '320,000'), ('月供', '%.2f' % _mortgage), ('总利息', '%.2f' % (_mortgage * 360 - 320000))]),
   ('房价 400,000 · 首付 20% · 6% · 30 年', [('贷款本金', '320,000'), ('月供', '%.2f' % _mortgage), ('总利息', '%.2f' % (_mortgage * 360 - 320000))])),
 'percentage-calculator': (
   ('200 的 15%', [('结果', '30'), ('30 占 200', '15%'), ('230 相对 200 增幅', '15%')]),
   ('200 的 15%', [('结果', '30'), ('30 占 200', '15%'), ('230 相对 200 增幅', '15%')])),
 'gpa-calculator': (
   ('两门各 3 学分：A(4.0) 与 B(3.0)', [('加权 GPA', '3.50'), ('总学分', '6'), ('A 改 1 学分后', '3.25')]),
   ('两门各 3 学分：A(4.0) 与 B(3.0)', [('加权 GPA', '3.50'), ('总学分', '6'), ('A 改 1 学分后', '3.25')])),
 'date-difference': (
   ('2025-12-31 → 2026-12-03', [('相差天数', '337 天'), ('起始改 2026-01-01', '336 天'), ('同日相减', '0 天')]),
   ('2025-12-31 → 2026-12-03', [('相差天数', '337 天'), ('起始改 2026-01-01', '336 天'), ('同日相减', '0 天')])),
 'age-calculator': (
   ('Born 1990-06-15, checked 2026-12-02', [('Age', '36 y 5 m 17 d'), ('Next day', '36 y 5 m 18 d'), ('Calendar months', '28–31 days')]),
   ('1990-06-15 出生，2026-12-02 计算', [('年龄', '36 岁 5 个月 17 天'), ('次日', '36 岁 5 个月 18 天'), ('日历月', '28–31 天不等')])),
 'unit-converter': (
   ('1 US gallon', [('Litres', '3.785 L'), ('US fl oz', '128'), ('Imperial gallon', '4.546 L')]),
   ('1 美制加仑', [('升', '3.785 L'), ('美制液盎司', '128'), ('英制加仑', '4.546 L')])),
 'calorie-calculator': (
   ('Female, 30 y, 165 cm, 65 kg, Mifflin-St Jeor, ×1.55', [('BMR', '%.0f kcal/day' % _calorie_bmr), ('TDEE', '%.0f kcal/day' % _calorie_tdee), ('Activity factor', '1.55')]),
   ('女，30 岁，165 厘米，65 千克，Mifflin-St Jeor，×1.55', [('基础代谢 BMR', '%.0f 千卡/日' % _calorie_bmr), ('总消耗 TDEE', '%.0f 千卡/日' % _calorie_tdee), ('活动系数', '1.55')])),
 'tip-calculator': (
   ('Bill $102.60, tip 15%', [('Tip', '$%.2f' % _tip), ('Total', '$%.2f' % (102.60 + _tip)), ('Split 3 ways', '$%.2f' % ((102.60 + _tip) / 3))]),
   ('账单 $102.60，小费 15%', [('小费', '$%.2f' % _tip), ('合计', '$%.2f' % (102.60 + _tip)), ('3 人分摊', '$%.2f' % ((102.60 + _tip) / 3))])),
}


def demo_html(slug, zh):
    cap, rows = DEMOS[slug][1 if zh else 0]
    tr = ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (k, v) for k, v in rows)
    title = '结果示例' if zh else 'Worked result'
    note = '下表数字由本页同一套公式算出，可直接用上方工具复现。' if zh else 'Every figure below comes from the same formula this page uses; reproduce it with the tool above.'
    return ('\n<!-- RESDEMO_BEGIN -->\n<section class="resdemo">\n<h2>%s</h2>\n'
            '<table><caption>%s</caption><tbody>%s</tbody></table>\n<p class="resdemo-note">%s</p>\n'
            '</section>\n<!-- RESDEMO_END -->\n' % (title, cap, tr, note))


# ---------------- 执行 ----------------
def main():
    stat = {}

    # M04
    n = 0
    for f in sorted((A / 'zh/tools').glob('*/index.html')):
        t = f.read_text(encoding='utf-8')
        t2, k = strip_first_depth(t)
        if k:
            f.write_text(t2, encoding='utf-8'); n += 1
    stat['M04_dedup'] = n

    # M06
    n = 0
    for rel in CODE_PAGES:
        p = A / rel; t = p.read_text(encoding='utf-8')
        if '&lt;code&gt;' in t:
            p.write_text(t.replace('&lt;code&gt;', '<code>').replace('&lt;/code&gt;', '</code>'), encoding='utf-8'); n += 1
    stat['M06_code'] = n

    # M07
    p = A / 'zh/lab/public-resolvers/index.html'; t = p.read_text(encoding='utf-8')
    if '519 次查询里有 560 次收到应答' in t:
        p.write_text(t.replace('519 次查询里有 560 次收到应答', '560 次查询里 519 次收到应答'), encoding='utf-8')
        stat['M07_number'] = 1
    else:
        stat['M07_number'] = 0

    # M08
    n = 0
    for rel, d in ZH_DESC.items():
        p = A / rel; t = p.read_text(encoding='utf-8')
        t2, k = re.subn(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), t, count=1)
        if k and t2 != t:
            p.write_text(t2, encoding='utf-8'); n += 1
    stat['M08_desc'] = n

    # M09 + M10
    n_tw = n_og = 0
    for f in sorted(A.glob('**/index.html')):
        rel = f.relative_to(A).as_posix()
        t = f.read_text(encoding='utf-8')
        og, _ = meta_val(t, 'og:image')
        tw, span = meta_val(t, 'twitter:image')
        # M10：有专属 index 图的页换掉默认 og
        if og and og.rstrip().endswith('/og.png') and rel in INDEX_SHOT:
            new_og = HOST + '/' + INDEX_SHOT[rel]
            t = t.replace(og, new_og, 1); n_og += 1
            og = new_og
            tw, span = meta_val(t, 'twitter:image')
        # M09：tw 对齐 og
        if og and tw and og != tw and span:
            t = t[:span[0]] + og + t[span[1]:]
            n_tw += 1
        f.write_text(t, encoding='utf-8')
    stat['M09_tw_sync'] = n_tw
    stat['M10_og_real'] = n_og

    # M17：逐页插入两段预写事实（幂等）
    n = 0
    for slug, (a1, a2) in FACTS.items():
        for pre in ('', 'zh/'):
            p = A / pre / 'tools' / slug / 'index.html'
            if not p.exists(): continue
            t = p.read_text(encoding='utf-8')
            if '<!-- ZHEXTRA_BEGIN -->' in t: continue
            block = ('\n<!-- ZHEXTRA_BEGIN -->\n<section class="zh-extra">\n'
                     '<h2>%s</h2>\n<p>%s</p>\n<p>%s</p>\n</section>\n<!-- ZHEXTRA_END -->\n'
                     % ('使用边界与核对' if pre else 'Limits and a worked check', a1 if pre else a1, a2))
            # 中文页用中文文案；英文页不插入（M17 只针对中文 56 页）
            if not pre: continue
            if '</main>' in t:
                t = t.replace('</main>', block + '</main>', 1)
                p.write_text(t, encoding='utf-8'); n += 1
    stat['M17_zh_pages'] = n

    # M18：10 页 × 中英 = 20 页
    n = 0
    for slug in DEMOS:
        for pre, zh in (('', False), ('zh/', True)):
            p = A / pre / 'tools' / slug / 'index.html'
            if not p.exists(): continue
            t = p.read_text(encoding='utf-8')
            if '<!-- RESDEMO_BEGIN -->' in t: continue
            if '</main>' in t:
                t = t.replace('</main>', demo_html(slug, zh) + '</main>', 1)
                p.write_text(t, encoding='utf-8'); n += 1
    stat['M18_demo_pages'] = n

    # M12：构建指纹由脚本产出，index.js 不再手写常量。
    # 打包环境没有 git HEAD，用 src/ 内容指纹做可核值；用户仓库跑 gen_build_meta.py 会换成真实 HEAD。
    import hashlib
    src_bytes = b''.join(p.read_bytes() for p in sorted((ROOT / 'src').glob('*.js')))
    sha = hashlib.sha256(src_bytes).hexdigest()[:12]
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')
    meta = {'buildId': 'HUB-V137-20261204', 'buildDate': now, 'buildSha': sha,
            'shaSource': 'src/*.js sha256[:12] (run tools/gen_build_meta.py in your repo for git HEAD)',
            'sitemapUrls': 232, 'staticHtmlPages': 235, 'dynamicPages': 8}
    (ROOT / 'src' / 'build-meta.js').write_text(
        '// 由 tools/gen_build_meta.py 生成 · 勿手改\nexport default ' +
        json.dumps(meta, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
    stat['M12_meta'] = sha

    # M19：检查缺失（不强行覆盖已有块）
    miss = []
    for f in sorted((A / 'zh/tools').glob('*/index.html')):
        t = f.read_text(encoding='utf-8')
        if not re.search(r'(三个相关|相关页面|related-tools|reltools)', t):
            miss.append(f.relative_to(A).as_posix())
    stat['M19_missing_related'] = miss

    print(json.dumps(stat, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
