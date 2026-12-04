# -*- coding: utf-8 -*-
"""独立全库模板化核查 · 不依赖任何发版闸门、不写 PASS/FAIL 结论，只输出原始数字。

重点：字面唯一不等于不模板。本脚本把 title/H1/desc 里的参数（数字、日期、
哈希、长 token）归一化后比较「骨架」，再算整句复用与 10-gram 跨页共享。

运行：python3 tools/audit_templates.py
"""
import re, json, collections
from pathlib import Path

A = Path(__file__).resolve().parent.parent / 'assets'
HOST = 'https://hub.piccalc.com'
WS = re.compile(r'\s+')
TAG = re.compile(r'<[^>]+>')


def meta(t, key):
    for pat in (r'<meta[^>]*?(?:name|property)="%s"[^>]*?content="([^"]*)"' % re.escape(key),
                r'<meta[^>]*?content="([^"]*)"[^>]*?(?:name|property)="%s"' % re.escape(key)):
        m = re.search(pat, t, re.S)
        if m:
            return m.group(1)
    return ''


def prose(t):
    """main 内自然正文；表格、导航、列表、脚本、章节标题都算 UI 骨架，排除。"""
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', t)
    s = m.group(1) if m else ''
    s = re.sub(r'<(?:script|style|table|ul|ol|nav|details)[\s\S]*?</(?:script|style|table|ul|ol|nav|details)>', ' ', s)
    s = re.sub(r'<h[1-6][^>]*>[\s\S]*?</h[1-6]>', ' ', s)
    return WS.sub('', TAG.sub(' ', s))


def paragraphs(t):
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', t)
    s = m.group(1) if m else ''
    return [WS.sub(' ', TAG.sub(' ', x)).strip()
            for x in re.findall(r'<p[^>]*>([\s\S]*?)</p>', s)]


def skeleton(s):
    """参数归一化：日期、数字、十六进制哈希、长 token 全部换成 #，品牌去掉。"""
    s = s.replace(' | Doviren', '')
    s = re.sub(r'\d{4}-\d{2}-\d{2}', '#', s)
    s = re.sub(r'\b[0-9a-f]{6,}\b', '#', s)
    s = re.sub(r'\d+(?:\.\d+)?', '#', s)
    s = re.sub(r'[A-Za-z0-9_%./:=+-]{8,}', '#', s)
    return WS.sub(' ', s).strip().lower()


def lang_of(rel):
    return 'zh' if rel.startswith('zh/') else 'en'


def group_repeat(counter, min_n=2):
    return {'groups': sum(1 for v in counter.values() if v >= min_n),
            'max_group': max(counter.values(), default=0),
            'pages_in_groups': sum(v for v in counter.values() if v >= min_n)}


def main():
    files = sorted(A.rglob('index.html'))
    answers = [f for f in files if '/answers/' in f.as_posix()]
    slices = [f for f in files if '/lab/slices/' in f.as_posix()]
    out = {'total_pages': len(files), 'answers_pages': len(answers), 'slice_pages': len(slices)}

    rec = {}
    for f in files:
        rel = f.relative_to(A).as_posix()
        t = f.read_text(encoding='utf-8', errors='replace')
        title = (re.search(r'<title>([\s\S]*?)</title>', t) or [None, ''])[1]
        h1 = (re.search(r'<h1[^>]*>([\s\S]*?)</h1>', t, re.S) or [None, ''])[1]
        rec[rel] = dict(
            lang=lang_of(rel), title=title, h1=TAG.sub('', h1).strip(),
            desc=meta(t, 'description'), body=prose(t), ps=paragraphs(t),
            h2=tuple(WS.sub(' ', TAG.sub(' ', x)).strip()
                     for x in re.findall(r'<h2[^>]*>([\s\S]*?)</h2>', t)),
            h3=tuple(WS.sub(' ', TAG.sub(' ', x)).strip()
                     for x in re.findall(r'<h3[^>]*>([\s\S]*?)</h3>', t)),
            is_answer=(rel.startswith('answers/') or '/answers/' in rel), is_slice='/lab/slices/' in rel,
        )

    # A. 骨架重复（按语言分开）
    for name, key in (('title', 'title'), ('h1', 'h1')):
        for lang in ('en', 'zh'):
            c = collections.Counter(skeleton(v[key]) for v in rec.values()
                                    if v['lang'] == lang and v['is_answer'])
            out['%s_skeleton_%s' % (name, lang)] = group_repeat(c)

    # B. desc 前 24 字符重复 + 半词截断
    for lang in ('en', 'zh'):
        c = collections.Counter(v['desc'][:24] for v in rec.values()
                                if v['lang'] == lang and v['is_answer'] and v['desc'])
        out['desc_prefix24_%s' % lang] = group_repeat(c)
    tails = collections.Counter()
    truncated = []
    for rel, v in rec.items():
        if not v['is_answer'] or not v['desc']:
            continue
        d = v['desc'].rstrip()
        tails[d[-14:]] += 1
        if v['lang'] == 'en' and re.search(r'\b(with|and|or|for|of|to|a|an|the|by|from|plus|no|not|is|are)$', d, re.I):
            truncated.append(rel)
        if v['lang'] == 'zh' and d and d[-1] in '与和或为以对并的是配附把将从到在用按给':
            truncated.append(rel)
    out['desc_weak_tail_pages'] = len(truncated)
    out['desc_tail14_top5'] = tails.most_common(5)

    # C. 中文页英文标签残留
    zh_mixed = [r for r, v in rec.items() if v['is_answer'] and v['lang'] == 'zh'
                and re.search(r'\b(birth|answer|input|value|compare|inverse|sens|edge|on)\b', v['h1'] + v['title'])]
    out['zh_english_label_pages'] = len(zh_mixed)
    out['zh_english_label_samples'] = zh_mixed[:3]

    # D. 整句跨页复用（answers 内部，按语言）
    for lang in ('en', 'zh'):
        sent = collections.defaultdict(set)
        for rel, v in rec.items():
            if not (v['is_answer'] and v['lang'] == lang):
                continue
            for p in v['ps']:
                for s in re.split(r'[。！？]|(?<!\d)\.(?!\d)|[!?]', p):
                    s = s.strip()
                    if len(s) >= 25:
                        sent[s].add(rel)
        dup = {s: len(p) for s, p in sent.items() if len(p) > 3}
        out['sentences_gt3pages_%s' % lang] = {
            'count': len(dup), 'max_pages': max(dup.values(), default=0),
            'top': sorted(dup.items(), key=lambda x: -x[1])[:3]}

    # E. 10 字符 shingle 跨页共享率（answers 内部 + answers 对全库）
    for lang in ('en', 'zh'):
        sh = collections.defaultdict(set)
        subset = [r for r, v in rec.items() if v['is_answer'] and v['lang'] == lang]
        for rel in subset:
            b = rec[rel]['body']
            for g in {b[i:i + 10] for i in range(max(0, len(b) - 9))}:
                sh[g].add(rel)
        over = {g: len(p) for g, p in sh.items() if len(p) > 3}
        out['shingle10_%s' % lang] = {
            'pages': len(subset), 'shingles': len(sh),
            'shared_gt3': len(over),
            'rate_pct': round(len(over) / max(1, len(sh)) * 100, 3),
            'max_pages': max(over.values(), default=0),
            'top': [(g, n) for g, n in sorted(over.items(), key=lambda x: -x[1])[:3]]}

    # F. H2/H3 序列重复
    for key in ('h2', 'h3'):
        c = collections.Counter(v[key] for v in rec.values() if v['is_answer'] and v[key])
        out['%s_sequence' % key] = group_repeat(c)
        out['%s_sequence_top' % key] = [list(k) for k, n in c.most_common(2)]

    # G. 每页独立数值：至少一个数值 token 只出现在 <=2 个 answers 页
    numpage = collections.defaultdict(set)
    for rel, v in rec.items():
        if not v['is_answer']:
            continue
        for n in set(re.findall(r'\d+(?:\.\d+)?', v['body'])):
            if len(n) >= 3:
                numpage[n].add(rel)
    no_unique = [r for r, v in rec.items() if v['is_answer'] and not any(
        len(numpage[n]) <= 2 for n in set(re.findall(r'\d+(?:\.\d+)?', v['body'])) if len(n) >= 3)]
    out['answers_without_unique_number'] = len(no_unique)

    # H. 正文量
    for lang in ('en', 'zh'):
        lens = sorted(len(v['body']) for v in rec.values() if v['is_answer'] and v['lang'] == lang)
        out['body_chars_%s' % lang] = {'min': lens[0] if lens else 0,
                                        'median': lens[len(lens) // 2] if lens else 0,
                                        'max': lens[-1] if lens else 0}

    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
