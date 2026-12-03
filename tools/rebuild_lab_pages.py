# -*- coding: utf-8 -*-
"""Regenerate the 16 measurement-lab pages from the newest data batch only.
Does not touch the homepage, /about/, sitemap or wrangler.toml (those are idempotent
but have their own anchors). Run from repo root: python3 tools/rebuild_lab_pages.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_lab, lab_content
F = lab_content.derive()
n = 0
for pg in lab_content.build_pages(F):
    for lang in ('en', 'zh'):
        c = pg[lang]
        build_lab.shell(lang, pg['slug'], c['title'], c['desc'], c['answer'],
                        c['sections'], pg['ld'], F)
        n += 1
print('rebuilt %d lab pages from %s (egress %s)' % (n, F['date'], F['egress']))
