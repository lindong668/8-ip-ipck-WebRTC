#!/usr/bin/env python3
# 复现 v1.27 外置运行时：从 _VERIFY/v127_baseline/ 的 8 份真实渲染输出里
# 逐字节提取内联 CSS / JS，重新生成 assets/assets/network.css 与
# assets/assets/network-runtime/*.js。跑完 git diff 应为空。
# 用法：python3 tools/v127_extract_runtime.py
import re, hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / '_VERIFY' / 'v127_baseline'
OUT = ROOT / 'assets' / 'assets' / 'network-runtime'
OUT.mkdir(parents=True, exist_ok=True)
FILES = {
 'base__network_.html': 'en-overview', 'base__network_ip_.html': 'en-ip',
 'base__network_webrtc_.html': 'en-rtc', 'base__zh_network_.html': 'zh-overview',
 'base__zh_network_ip_.html': 'zh-ip', 'base__zh_network_webrtc_.html': 'zh-rtc',
}
css_seen = set(); report = []
for fn, name in FILES.items():
    s = (BASE / fn).read_text(encoding='utf-8')
    styles = re.findall(r'<style[^>]*nonce="[^"]*"[^>]*>([\s\S]*?)</style>', s)
    assert len(styles) == 1, (fn, len(styles)); css_seen.add(styles[0])
    scripts = [m.group(3) for m in re.finditer(
        r'(<script)([^>]*nonce="[^"]*"[^>]*>)([\s\S]*?)(</script>)', s)
        if 'application/ld+json' not in m.group(2)]
    assert len(scripts) == 7, (fn, len(scripts))
    js = '\n;\n'.join(scripts) + '\n'
    t = OUT / (name + '.js'); t.write_text(js, encoding='utf-8')
    report.append({'file': str(t.relative_to(ROOT)), 'bytes': len(js.encode()),
                   'sha256': hashlib.sha256(js.encode()).hexdigest()[:16]})
assert len(css_seen) == 1
css = css_seen.pop()
f = ROOT / 'assets' / 'assets' / 'network.css'; f.write_text(css, encoding='utf-8')
report.append({'file': str(f.relative_to(ROOT)), 'bytes': len(css.encode()),
               'sha256': hashlib.sha256(css.encode()).hexdigest()[:16]})
print(json.dumps({'regenerated': report,
                  'note': 'git diff 为空即证明包内文件与基线渲染输出逐字节一致'},
                 ensure_ascii=False, indent=2))
