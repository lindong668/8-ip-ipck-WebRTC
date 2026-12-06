# -*- coding: utf-8 -*-
"""M12 · 在你的 git 仓库里运行，生成 src/build-meta.js。

部署前跑一次：
    python3 tools/gen_build_meta.py --version 1.45
会用当前 git HEAD 短 SHA 与构建时刻替换打包时的内容指纹，
/version.txt 的 BUILD_SHA 就能和仓库 commit 对上。

构建容器用法（L04 env-var 方案，v1.69 起）：
    python3 tools/gen_build_meta.py
裸命令，不带 --version：版本号从已提交 src/build-meta.js 的 buildId
（如 HUB-V169-20261206 → 1.69）解析；SHA 从构建容器注入的官方环境变量
WORKERS_CI_COMMIT_SHA（Workers Builds 自 2025-06-10 起默认注入，当前提交
的完整 SHA1）取前 7 位。构建容器不一定有 .git，所以不要赌 .git 存在。

版本号规则（v1.45 C04 防漏：V139 连漏 4 个版本就是硬编码 buildId 忘改）：
* 发版时可传 --version <新版本号>，如 --version 1.45；
* 不传时先从已提交 src/build-meta.js 的 buildId 解析（buildId 格式
  HUB-V<主><次>-<日期>，如 HUB-V169-20261206 → 1.69：第一位数字是主版本、
  其余是次版本），解析失败再从最新提交信息取（须以 vX.Y 开头，
  如 "v1.44 B01-B05 ..."）；
* 三者都没有时直接报错退出，绝不静默沿用旧版本号。
* 推送脚本 push_via_api.py 另有二次校验：提交信息里的 vX.Y 必须与
  build-meta.js 的 buildId 一致，否则拒绝推送。

SHA 取值优先级（v1.69 L04）：
* $WORKERS_CI_COMMIT_SHA[:7]（shaSource 写明是该环境变量，不假装是 git SHA）；
* git rev-parse --short HEAD；
* 打包环境没有 .git，交付包里的 buildSha 是 src/*.js + assets/**/index.html
  的 sha256[:12]（可核、非伪造），shaSource 字段会写明来源，不会假装是 git SHA。
"""
import argparse, json, os, re, subprocess, sys, datetime, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'

ap = argparse.ArgumentParser()
ap.add_argument('--version', help='本次发版版本号，如 1.45（发版前必传）')
args = ap.parse_args()

def version_from_committed_file():
    """从已提交 src/build-meta.js 的 buildId 解析版本号。

    buildId 格式 HUB-V<主><次>-<日期>，如 HUB-V169-20261206 → 1.69：
    第一位数字是主版本、其余是次版本。
    """
    try:
        text = (SRC / 'build-meta.js').read_text(encoding='utf-8')
    except Exception:
        return None
    m = re.search(r'HUB-V(\d)(\d+)-', text)
    return '%s.%s' % (m.group(1), m.group(2)) if m else None

def version_from_git():
    try:
        msg = subprocess.check_output(
            ['git', 'log', '-1', '--format=%s'], cwd=str(ROOT),
            stderr=subprocess.DEVNULL, timeout=5,
        ).decode().strip()
    except Exception:
        return None
    m = re.match(r'v(\d+\.\d+)\b', msg)
    return m.group(1) if m else None

today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
version = args.version or version_from_committed_file() or version_from_git()
if not version:
    sys.exit('ERROR: 无法确定版本号：请传 --version X.Y（如 --version 1.45），'
             '或确保已提交 src/build-meta.js 的 buildId 可解析，'
             '或确保最新提交信息以 vX.Y 开头。拒绝静默沿用旧 buildId。')
build_id = 'HUB-V%s-%s' % (version.replace('.', ''), today.strftime('%Y%m%d'))

env_sha = os.environ.get('WORKERS_CI_COMMIT_SHA', '').strip()
if env_sha:
    sha = env_sha[:7]
    source = 'WORKERS_CI_COMMIT_SHA[:7] (Workers Builds injected env var, not git)'
else:
    try:
        sha = subprocess.check_output(
            ['git', 'rev-parse', '--short', 'HEAD'], cwd=str(ROOT),
            stderr=subprocess.DEVNULL, timeout=5,
        ).decode().strip()
        source = 'git rev-parse --short HEAD'
    except Exception:
        files = ([p for p in sorted(SRC.glob('*.js')) if p.name != 'build-meta.js']
                 + sorted((ROOT / 'assets').rglob('index.html')))
        blob = b''.join(p.read_bytes() for p in files)
        sha = hashlib.sha256(blob).hexdigest()[:12]
        source = 'src/*.js + assets/**/index.html sha256[:12] (no git metadata in this checkout)'

now = today.isoformat(timespec='seconds')
meta = {
    'buildId': build_id,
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
print('BUILD_ID =', build_id)
print('BUILD_SHA =', sha, '|', source)
