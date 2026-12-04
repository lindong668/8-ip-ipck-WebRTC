# -*- coding: utf-8 -*-
"""M12 · 在你的 git 仓库里运行，生成 src/build-meta.js。

部署前跑一次：
    python3 tools/gen_build_meta.py
会用当前 git HEAD 短 SHA 与构建时刻替换打包时的内容指纹，
/version.txt 的 BUILD_SHA 就能和仓库 commit 对上。

打包环境没有 .git，交付包里的 buildSha 是 src/*.js 的 sha256[:12]（可核、非伪造），
shaSource 字段会写明来源，不会假装是 git SHA。
"""
import json, re, subprocess, datetime, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'

try:
    sha = subprocess.check_output(
        ['git', 'rev-parse', '--short', 'HEAD'], cwd=str(ROOT),
        stderr=subprocess.DEVNULL, timeout=5,
    ).decode().strip()
    source = 'git rev-parse --short HEAD'
except Exception:
    blob = b''.join(p.read_bytes() for p in sorted(SRC.glob('*.js')) if p.name != 'build-meta.js')
    sha = hashlib.sha256(blob).hexdigest()[:12]
    source = 'src/*.js sha256[:12] (no git metadata in this checkout)'

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')
meta = {
    'buildId': 'HUB-V144-20261204',
    'buildDate': now,
    'buildSha': sha,
    'shaSource': source,
    'sitemapUrls': len(re.findall(r'<loc>', (ROOT/'assets'/'sitemap.xml').read_text(encoding='utf-8'))),
    'staticHtmlPages': len(list((ROOT/'assets').rglob('index.html'))),
    'dynamicPages': 8,
    'matrixPages': len(list((ROOT/'assets').glob('lab/slices/*/index.html'))) + len(list((ROOT/'assets').glob('zh/lab/slices/*/index.html'))),
    'answersPages': len(list((ROOT/'assets').glob('answers/*/index.html'))) + len(list((ROOT/'assets').glob('zh/answers/*/index.html'))),
}
(SRC / 'build-meta.js').write_text(
    '// 由 tools/gen_build_meta.py 生成 · 勿手改\nexport default ' +
    json.dumps(meta, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
print('BUILD_SHA =', sha, '|', source)
