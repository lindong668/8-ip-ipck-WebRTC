# -*- coding: utf-8 -*-
"""v1.37 · M01/M02/M03 正文与图注修复器。

职责（写死，避免「删产物留生成器」再次发生）：
  - 8 个英文 lab 页 "Check your own connection" 段的完整正文（M02）
  - 43 条 figcaption 的逐页文案（M03）
  - 8 个 lab 页的中文顿号连接符（M05，仅在正文段内）

硬约束：
  - 本文件不含任何 slice / 截断 / 拼句逻辑；所有句子都是下面预写的常量。
  - 幂等：重复运行不会重复插入、不会把已修好的文案再改一遍。
  - 链接 href 与顺序保持 /dns/ → /network/ip/ → /network/webrtc/。

运行：python3 tools/fix_lab_copy.py   （从仓库根目录）
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'

LINKS = (
    '<a href="/dns/">DNS lookup</a>, '
    '<a href="/network/ip/">IP lookup</a> or '
    '<a href="/network/webrtc/">WebRTC leak test</a>'
)

# ---- M02：8 段完整正文，逐页独立，不带 slug、不带截断 ----
LAB_BODY = {
    'lab/index.html':
        'A reproducible measurement of eight public DNS resolvers across ten domains and seven '
        'record types, with the raw data published alongside every conclusion. Before applying '
        'these findings to your own network, run ' + LINKS + ' once each — none of the three '
        'uploads what you query.',
    'lab/aaaa-vs-a/index.html':
        'Measured A and AAAA coverage across ten domains and eight resolvers, plus how many '
        'distinct addresses a single name returned in this run. These rows come from plain '
        'UDP/53 queries. To check your own connection, run ' + LINKS + ' once each — none of '
        'them uploads what you query.',
    'lab/mx-lookup/index.html':
        'Real MX answers from a ten-domain measurement, what a null MX means, and why an MX '
        'hostname is unrelated to the IP a browser connects to. Your own egress may differ; '
        'check the same domain from your own network with the ' +
        '<a href="/dns/">DNS lookup page</a> before changing anything.',
    'lab/public-resolvers/index.html':
        'Real UDP/53 latency and success rates for eight public resolvers from one egress, '
        'with the per-query raw data published alongside. These rows come from plain UDP/53 '
        'queries. To check your own connection, run ' + LINKS + ' once each — none of them '
        'uploads what you query.',
    'lab/record-coverage/index.html':
        'Measured answer rates for A, AAAA, MX, TXT, NS, SOA and CNAME across ten domains and '
        'eight public resolvers. These rows come from plain UDP/53 queries. To check your own '
        'connection, run ' + LINKS + ' once each — none of them uploads what you query.',
    'lab/ttl-cache/index.html':
        'A measurement of how the remaining DNS TTL for one identical record varies between '
        'eight public resolvers. Before applying these findings to your own network, run ' +
        LINKS + ' once each — all three stay local.',
    'lab/txt-records/index.html':
        'Real TXT answers from a ten-domain measurement: SPF policies, site-verification '
        'tokens and other machine-readable strings. Before applying these findings, run ' +
        LINKS + ' once each — all three stay local.',
    'lab/type-mismatch/index.html':
        '24 measured responses whose answer section contained no record of the requested '
        'type, published with the raw rows. The measurement above used one exit, so it cannot '
        'separate server behaviour from a middlebox on the path. Check your own egress with ' +
        LINKS + ' before drawing a conclusion.',
}

CSV = '/lab/data/measurement-2026-12-02.csv'

# ---- M03：43 条 figcaption，逐页写「这张图实际画了什么」，无固定尾句 ----
CAPTIONS = {
    'lab/index.html': 'Chart · median A-query latency and answer rate for eight public resolvers, one egress, 2026-12-02. Source: ' + CSV + '.',
    'lab/aaaa-vs-a/index.html': 'Chart · A and AAAA answer rates across ten domains and eight resolvers. Source: ' + CSV + '.',
    'lab/mx-lookup/index.html': 'Chart · MX answer types across ten domains. Source: ' + CSV + '.',
    'lab/public-resolvers/index.html': 'Chart · median latency per resolver, 70 queries each, single egress. Source: ' + CSV + '.',
    'lab/record-coverage/index.html': 'Chart · answer rate by DNS record type across ten domains. Source: ' + CSV + '.',
    'lab/ttl-cache/index.html': 'Chart · remaining TTL for one identical NS record across eight resolvers. Source: ' + CSV + '.',
    'lab/txt-records/index.html': 'Chart · TXT answer shapes across ten domains. Source: ' + CSV + '.',
    'lab/type-mismatch/index.html': 'Chart · 24 responses whose answer section lacked the requested type. Source: ' + CSV + '.',

    'guides/ai-tools-for-content-creators/index.html': 'Chart · the tool categories compared for drafting, editing and publishing workflows. Source: the comparison table above.',
    'guides/best-free-background-removers/index.html': 'Chart · output size limits and sign-up requirements across five removers. Source: the comparison table above.',
    'guides/compress-images-without-losing-quality/index.html': 'Chart · file size against visual quality for three compression settings. Source: the comparison table above.',
    'guides/developer-tools-that-save-time/index.html': 'Chart · eight developer utilities grouped by the task each one removes. Source: the comparison table above.',
    'guides/free-photoshop-alternatives/index.html': 'Chart · layer, format and export support across browser editors. Source: the comparison table above.',
    'guides/online-pdf-tools-compared/index.html': 'Chart · free-tier limits for Smallpdf, iLovePDF and PDF24 by task. Source: the comparison table above.',
    'guides/dns/index.html': 'Chart · which record types a DNS lookup returns and what each field means. Source: the worked example above.',
    'guides/index.html': 'Chart · the five guide collections and the question each one answers. Source: the section list above.',
    'nav/index.html': 'Chart · the twenty reviewed tools grouped by the job they do. Source: the directory table above.',

    'nav/tools/base64-encode/index.html': 'Chart · encode and decode directions, plus padding behaviour. Source: the review table above.',
    'nav/tools/calchub/index.html': 'Chart · nine calculators and the formula shown under each result. Source: the review table above.',
    'nav/tools/chatpdf/index.html': 'Chart · document size limits and which question types the free plan allows. Source: the review table above.',
    'nav/tools/cloudconvert/index.html': 'Chart · input and output format coverage by family. Source: the review table above.',
    'nav/tools/convert-case/index.html': 'Chart · the casing rules this converter applies, with before and after examples. Source: the review table above.',
    'nav/tools/convertio/index.html': 'Chart · supported input formats against the free conversion quota. Source: the review table above.',
    'nav/tools/epoch-converter/index.html': 'Chart · Unix seconds, milliseconds and human-readable UTC side by side. Source: the review table above.',
    'nav/tools/favicon-io/index.html': 'Chart · the three generation routes and the icon sizes each one ships. Source: the review table above.',
    'nav/tools/firefly/index.html': 'Chart · credit costs, stock licensing and public-domain material. Source: the review table above.',
    'nav/tools/ilovepdf/index.html': 'Chart · merge, split, extract, unlock and encrypt against per-tool limits. Source: the review table above.',
    'nav/tools/jsonlint/index.html': 'Chart · parser behaviour on trailing commas, comments and deep nesting. Source: the review table above.',
    'nav/tools/paraphraser/index.html': 'Chart · rewrite modes and the length of text each mode accepts. Source: the review table above.',
    'nav/tools/pdf24/index.html': 'Chart · browser features against the offline Windows build. Source: the review table above.',
    'nav/tools/photopea/index.html': 'Chart · format support, free-plan limits and hands-on editing checks. Source: the review table above.',
    'nav/tools/piccalc/index.html': 'Chart · the image tasks handled locally, from cutouts to ID photos. Source: the review table above.',
    'nav/tools/regex101/index.html': 'Chart · regex engine flavours and where their matching differs. Source: the review table above.',
    'nav/tools/remove-bg/index.html': 'Chart · edge quality, preview resolution and credit tiers. Source: the review table above.',
    'nav/tools/smallpdf/index.html': 'Chart · the interface, task list and free daily allowance. Source: the review table above.',
    'nav/tools/tinypng/index.html': 'Chart · quantisation results across PNG and JPEG samples. Source: the review table above.',
    'nav/tools/uuid-generator/index.html': 'Chart · RFC 4122 versions and which bits carry the variant. Source: the review table above.',

    'tools/category/convert/index.html': 'Chart · the ten conversion tools and the units each one accepts. Source: the tool list above.',
    'tools/category/finance/index.html': 'Chart · the ten finance tools and the input each one needs. Source: the tool list above.',
    'tools/category/generate/index.html': 'Chart · the ten generators and what each one produces. Source: the tool list above.',
    'tools/category/health/index.html': 'Chart · the ten health and everyday tools with their measurement ranges. Source: the tool list above.',
    'tools/category/text/index.html': 'Chart · the ten text and code tools with their input formats. Source: the tool list above.',
    'tools/index.html': 'Chart · all 56 tools arranged under five categories. Source: the tool list above.',
}

BODY_RE = re.compile(r'(<h2>Check your own connection</h2>)\s*<p>[\s\S]*?</p>')
CAP_RE = re.compile(r'<figcaption[^>]*>[\s\S]*?</figcaption>')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def main():
    nbody = ncap = nton = 0
    for rel, text in LAB_BODY.items():
        p = A / rel
        t = p.read_text(encoding='utf-8')
        if 'For the ' not in t and 'Check your own connection</h2><p>' + text[:40] in t:
            pass  # already fixed
        new, n = BODY_RE.subn(lambda m: m.group(1) + '<p>' + text + '</p>', t, count=1)
        if n:
            p.write_text(new, encoding='utf-8')
            nbody += 1

    for rel, cap in CAPTIONS.items():
        p = A / rel
        t = p.read_text(encoding='utf-8')
        if '<figcaption>' + cap + '</figcaption>' in t:
            continue  # idempotent
        new, n = CAP_RE.subn('<figcaption>' + cap + '</figcaption>', t, count=1)
        if n:
            p.write_text(new, encoding='utf-8')
            ncap += 1

    # M05：英文 lab 页剩余顿号（正文段内），中文页与 JS 注释不动
    for rel in LAB_BODY:
        p = A / rel
        t = p.read_text(encoding='utf-8')
        if '、<a' in t:
            p.write_text(t.replace('、<a', ', <a'), encoding='utf-8')
            nton += 1

    print('M02 body rewritten :', nbody)
    print('M03 captions       :', ncap)
    print('M05 EN 、-> ,      :', nton)
    print('generator          : tools/fix_lab_copy.py (no slice / no truncation)')


if __name__ == '__main__':
    main()
