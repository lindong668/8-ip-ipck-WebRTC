// hub.piccalc.com · 统一入口 v1.4
// 静态页由 ASSETS 提供；/network/* 走 8 号原 handler（IP 查询 / WebRTC 原页面）；
// /api/* 走 8 号原接口；/dns/* 走 DNS 原 handler。站内任何跳转都不出现第二个域名。
import ipck from './ipck-handler.js';
import dns from './dns-handler.js';
import { DYNAMIC_SEO, ldFor } from './seo.js';
import BUILD from './build-meta.js';

const DNS_PREFIX = /^\/(zh\/)?dns(\/|$)/;
const NET_PREFIX = /^\/(zh\/)?network(\/|$)/;

// 合并站路径 → 8 号原站路径
function ipckPath(p) {
  // 8 号原站真实路径：/en/、/en/ip-lookup/、/en/webrtc-leak/、/zh/、/zh/ip-lookup/…
  const zh = p.startsWith('/zh/');
  let rest = p.replace(/^\/zh\/network/, '').replace(/^\/network/, '');
  const map = { '/': '', '/ip/': 'ip-lookup', '/webrtc/': 'webrtc-leak' };
  const slug = map[rest] !== undefined ? map[rest] : rest.replace(/^\/+|\/+$/g, '');
  return (zh ? '/zh/' : '/en/') + (slug ? slug + '/' : '');
}

// 把 8 号渲染出来的页面里所有站内链接，前缀到 /network/（中文 /zh/network/）下。
// /api/*、静态资源、外链、锚点一律不动 —— 前端脚本 fetch('/api/...') 用的是单引号，不受影响。
function rewriteIpck(txt, isZh) {
  const skip = /^\/(api|assets|geo|favicon|sitemap|robots|version|ads|__)/;
  const short = { '/ip-lookup/': '/ip/', '/webrtc-leak/': '/webrtc/' };
  const legal = /^\/(about|privacy|terms|data-rights|contact|sources|disclaimer)\/?$/;
  const fix = (h) => {
    if (!h || h.startsWith('http') || h.startsWith('//') || h.startsWith('#') ||
        h.startsWith('mailto:') || h.startsWith('data:') || skip.test(h)) return h;
    let q = h.split('?')[0].split('#')[0];
    if (!q.startsWith('/')) return h;
    const zhLink = q.startsWith('/zh/') || q === '/zh';
    if (q.startsWith('/en/')) q = '/' + q.slice(4);
    else if (q.startsWith('/zh/')) q = '/' + q.slice(4);
    else if (q === '/en' || q === '/zh') q = '/';
    q = short[q] || q;
    // 法律页指向全站统一页，不再落到 8 号自带的法律页
    if (legal.test(q)) return (zhLink ? '/zh' : '') + q;
    const base = zhLink ? '/zh/network' : '/network';
    if (q === '/') return base + '/';
    return base + q;
  };
  let out = txt.replace(/(href|content|action)="(\/[^""]*)"/g,
                        (m, a, h) => a + '="' + fix(h) + '"');
  out = out.replace(/(href|content)="https:\/\/hub\.piccalc\.com(\/[^""]*)"/g,
                    (m, a, h) => a + '="https://hub.piccalc.com' + fix(h) + '"');
  // v1.22：JSON-LD 里的 item/url 是 JSON 字符串，不走 href 替换；单独把旧站绝对路径
  // 映射到合并站规范路径，避免结构化数据指向 /en/* 这类不存在的 URL。
  out = out.replace(/(<script[^>]*application\/ld\+json[^>]*>)([\s\S]*?)(<\/script>)/g,
    (m, a, b, c) => a + b.replace(/https:\/\/hub\.piccalc\.com(\/[^"\s]*)/g,
      (mm, h) => 'https://hub.piccalc.com' + fix(h)) + c);
  return out.replace(/\/network\/\//g, '/network/').replace(/\/zh\/network\/\//g, '/zh/network/');
}



// ---------------- v1.8 统一 UI ----------------
const HUB_ICONS = '<link rel="icon" href="/favicon.svg?v=211" type="image/svg+xml">'
  + '<link rel="icon" href="/favicon.ico?v=211" sizes="any">'
  + '<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=211">';
const HUB_CSS_LINK = '<link rel="stylesheet" href="/assets/hub-unify.css">';

// 8 号 handler 返回 nonce-based CSP：style-src 'nonce-xxx'。
// 注入的样式表必须带同一个 nonce，否则浏览器直接不解析（v1.8 第一版就栽在这）。
function cspNonce(res) {
  const c = res.headers.get('content-security-policy') || '';
  const m = c.match(/style-src[^;]*'nonce-([^']+)'/);
  return m ? m[1] : '';
}

// v1.20：动态模块顶栏改成和静态页完全一样的 .hubbar —— 左上角站名、四个模块、
// 右上角语言下拉一个字都不变，点进 IP / DNS 不再像换了套导航。
function hubBar(zh, mod, path) {
  const home = zh ? '/zh/' : '/';
  const items = zh
    ? [['在线工具','/zh/tools/'],['导航目录','/zh/nav/'],['IP 查询','/zh/network/'],['域名解析查询','/zh/dns/'],['实测实验室','/zh/lab/']]
    : [['Tools','/tools/'],['Directory','/nav/'],['IP Lookup','/network/'],['DNS','/dns/'],['Lab','/lab/']];
  let enUrl, zhUrl;
  if (mod === 'network') {
    const rest = path.replace(/^\/zh\/network/, '').replace(/^\/network/, '');
    enUrl = '/network' + rest; zhUrl = '/zh/network' + rest;
  } else { enUrl = '/dns/'; zhUrl = '/zh/dns/'; }
  const cur = zh ? '中文' : 'English';
  const links = items.map(x => '<a href="' + x[1] + '">' + x[0] + '</a>').join('');
  return '<div class="hubbar"><a class="brand" href="' + home + '">Doviren</a>'
    + '<nav class="hubnav">' + links + '</nav>'
    + '<details class="lang"><summary>' + cur + ' ▾</summary><div class="langmenu">'
    + '<a href="' + enUrl + '" lang="en">English</a><a href="' + zhUrl + '" lang="zh-CN">中文</a>'
    + '</div></details></div>';
}

// 模块头放在顶栏下面、页面内容区顶部：大标题 + 返回主页 + 本模块自己的子页入口。
// 不再占用网站顶栏，也不会和「在线工具 / 导航目录」那排混在一起。
function hubMod(zh, mod, path) {
  const home = zh ? '/zh/' : '/';
  const title = mod === 'network'
    ? (zh ? 'IP 查询 · 个人网络状态与安全排查' : 'IP Lookup · Network Status & Security Check')
    : (zh ? '域名解析查询' : 'DNS Lookup');
  let sub;
  if (mod === 'network') {
    sub = zh
      ? [['总览','/zh/network/'],['IP 归属','/zh/network/ip/'],['WebRTC 泄露','/zh/network/webrtc/']]
      : [['Overview','/network/'],['IP Lookup','/network/ip/'],['WebRTC Leak','/network/webrtc/']];
  } else {
    sub = zh
      ? [['域名解析查询','/zh/dns/'],['使用指南','/zh/guides/dns/']]
      : [['DNS Lookup','/dns/'],['Guide','/guides/dns/']];
  }
  const links = sub.map(x => {
    const active = path === x[1] || (x[1].endsWith('/') && path.startsWith(x[1]) && x[1] !== (zh ? '/zh/network/' : '/network/') && x[1] !== (zh ? '/zh/dns/' : '/dns/'));
    return '<a href="' + x[1] + '"' + (active ? ' class="is-active"' : '') + '>' + x[0] + '</a>';
  }).join('');
  return '<div class="hub-mod"><div class="hub-mod-title">' + title + '</div>'
    + '<a class="hub-mod-home" href="' + home + '">← ' + (zh ? '返回主页' : 'Home') + '</a>'
    + '<nav class="hub-mod-sub">' + links + '</nav></div>';
}

function hubFoot(zh) {
  const p = zh ? '/zh' : '';
  const L = zh
    ? {home:'首页',about:'关于',privacy:'隐私',terms:'条款',sources:'数据来源',contact:'联系',
       tiny:'工具运算在浏览器本地完成。',cookie:'隐私与 Cookie',rights:'数据权利'}
    : {home:'Home',about:'About',privacy:'Privacy',terms:'Terms',sources:'Sources',contact:'Contact',
       tiny:'Tools run locally in your browser.',cookie:'Privacy & Cookies',rights:'Data rights'};
  return '<footer class="hubfoot homecenter"><span>© Doviren · <a href="' + p + '/">' + L.home + '</a></span>'
    + '<span><a href="' + p + '/about/">' + L.about + '</a> · '
    + '<a href="' + p + '/privacy/">' + L.privacy + '</a> · '
    + '<a href="' + p + '/terms/">' + L.terms + '</a> · '
    + '<a href="' + p + '/sources/">' + L.sources + '</a> · '
    + '<a href="' + p + '/contact/">' + L.contact + '</a></span>'
    + '<span class="tiny">' + L.tiny + (zh ? '' : ' ') + '<a href="' + p + '/privacy/">' + L.cookie + '</a> · '
    + '<a href="' + p + '/data-rights/">' + L.rights + '</a>。</span></footer>';
}

// 收敛 DNS 页：34 条未发布语种 hreflang、footer 旧 /en/ 与 /zh/dns/ 路径全部清掉，
// 中英 canonical / hreflang 各自正确指向。
function cleanDns(html, zh) {
  const HOST = 'https://hub.piccalc.com';
  html = html.replace(/<link[^>]*rel="alternate"[^>]*hreflang="[^"]*"[^>]*>\s*/gi, '');
  const tags = '<link rel="alternate" hreflang="en" href="' + HOST + '/dns/">\n'
    + '<link rel="alternate" hreflang="zh-CN" href="' + HOST + '/zh/dns/">\n'
    + '<link rel="alternate" hreflang="x-default" href="' + HOST + '/dns/">\n';
  html = html.replace('</head>', tags + '</head>');
  html = html.replace(/<link rel="canonical" href="[^"]*">/i,
                      '<link rel="canonical" href="' + HOST + (zh ? '/zh/dns/' : '/dns/') + '">');
  html = html.replace(/(<meta[^>]*property="og:url"[^>]*content=")[^"]*(")/i,
                      '$1' + HOST + (zh ? '/zh/dns/' : '/dns/') + '$2');
  const mapEn = {'/en/guide/':'/guides/dns/','/en/about/':'/about/','/en/privacy/':'/privacy/','/en/terms/':'/terms/','/en/contact/':'/contact/'};
  const mapZh = {'/zh/dns/guide/':'/zh/guides/dns/','/zh/dns/about/':'/zh/about/','/zh/dns/privacy/':'/zh/privacy/','/zh/dns/terms/':'/zh/terms/','/zh/dns/contact/':'/zh/contact/'};
  const map = zh ? mapZh : mapEn;
  for (const [from, to] of Object.entries(map)) {
    html = html.split(HOST + from).join(HOST + to);
    html = html.split('"' + from + '"').join('"' + to + '"');
  }
  return html;
}

function unify(html, zh, mod, path, nonce) {
  if (!html || html.indexOf('<body') < 0) return html;
  // 左上角/标签页不再出现品牌自称：标题与 og 里的 "· Doviren" 去掉，og:site_name 用模块名
  if (mod === 'network') {
    html = html.replace(/\s*·\s*Doviren/g, '');
    html = html.replace(/(property="og:site_name" content=")Doviren(")/g,
                        '$1' + (zh ? 'IP 查询' : 'IP Lookup') + '$2');
    // 原站自带的两处旧合规入口彻底删掉：页脚 legalbar（关于本站/隐私政策…）和
    // 「本页相关」里混进去的合规链接。工具入口已移到模块头，整站合规页统一走 hubfoot。
    html = html.replace(/<footer class="ipck-legalbar">[\s\S]*?<\/footer>/gi, '');
    html = html.replace(/<nav class="ipck-sc-related"[\s\S]*?<\/nav>/gi, '');
  } else {
    // DNS 原站页脚有两套重复的合规链接（legalbar + fnav）和一条独立语言链接。
    // 删掉链接，只留「免费 DNS 解析查询…」与 flag-icons / DB-IP 的许可署名文字；
    // 合规页统一走 hubfoot，语言统一走顶栏下拉。
    html = html.replace(/<div class="legalbar"[^>]*>[\s\S]*?<\/div>/gi, '');
    html = html.replace(/<div class="fnav"[^>]*>[\s\S]*?<\/div>/gi, '');
  }
  html = html.replace(/<link[^>]*rel=["'](?:icon|apple-touch-icon|shortcut icon)["'][^>]*>/gi, '');
  const cssLink = nonce
    ? '<link rel="stylesheet" href="/assets/hub-unify.css" nonce="' + nonce + '">'
    : HUB_CSS_LINK;
  html = html.replace('</head>', HUB_ICONS + cssLink + '</head>');
  html = html.replace(/<body([^>]*)>/i,
                      (m, a) => '<body' + a + '>' + hubBar(zh, mod, path) + hubMod(zh, mod, path));
  html = html.replace(/<\/body>/i, hubFoot(zh) + '</body>');
  return html;
}


// ---------------- v1.27 · 动态页真实输出整改 ----------------
// 关键顺序：unify() 会把 network 页 title 里的「· Doviren」剥掉，
// 所以 SEO 覆盖必须放在 unify() 之后，否则写了又被删。
function escHtml(v) {
  return String(v).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

// 8 个动态页逐页独立的 title / desc / JSON-LD / og:image。
// 原 8 号 handler 的字典与渲染逻辑一个字不动，只在统一收敛层覆盖最终 HTML。
function seoOverride(html, path, nonce) {
  const seo = DYNAMIC_SEO[path];
  if (!seo) return html;
  const H = 'https://hub.piccalc.com';
  const t = escHtml(seo.title), d = escHtml(seo.desc);
  // ld+json 是非执行数据块，不受 script-src 拦截；Report-Only 实测 0 上报。
  // 第 244 行的 nonce 属防御性保留：LD 内联仍带上同一个 nonce。
  const LN = nonce ? ' nonce="' + nonce + '"' : '';
  html = html.replace(/<title>[\s\S]*?<\/title>/, '<title>' + t + '</title>');
  html = html.replace(/<meta name="description" content="[^"]*">/,
                      '<meta name="description" content="' + d + '">');
  html = html.replace(/(<meta property="og:title" content=")[^"]*(")/, '$1' + t + '$2');
  html = html.replace(/(<meta property="og:description" content=")[^"]*(")/, '$1' + d + '$2');
  html = html.replace(/(<meta name="twitter:title" content=")[^"]*(")/, '$1' + t + '$2');
  html = html.replace(/(<meta name="twitter:description" content=")[^"]*(")/, '$1' + d + '$2');
  // [F07 v1.56] 有 ogImage 的页用自己的分享图，其余动态页仍用默认 /og.png。
  const ogImg = H + (seo.ogImage || '/og.png');
  // [H03 v1.61] 分享图尺寸与替代文字：8 页的图片磁盘实测均为 1200×630 PNG
  // （8 张专属图 network-{,ip-,webrtc-}{en,zh}.png + dns-{en,zh}.png；默认 /og.png
  // 已无动态页使用），alt 用各页 title
  // （与 og:title / twitter:title 同一文本，已在上方由 escHtml 转义）。
  const ogW = '1200', ogH = '630';
  const ogSizeMeta = '<meta property="og:image:width" content="' + ogW + '">\n'
    + '<meta property="og:image:height" content="' + ogH + '">\n'
    + '<meta property="og:image:alt" content="' + t + '">';
  const twSizeMeta = '<meta name="twitter:image:width" content="' + ogW + '">\n'
    + '<meta name="twitter:image:height" content="' + ogH + '">';
  if (html.indexOf('og:image') < 0) {
    // network 三页×中英：模板里没有 og:image / twitter:image，一并补上。
    html = html.replace('</head>', '<meta property="og:image" content="' + ogImg + '">\n'
      + ogSizeMeta + '\n'
      + '<meta name="twitter:image" content="' + ogImg + '">\n' + twSizeMeta + '\n</head>');
  } else if (html.indexOf('twitter:image') < 0) {
    // dns 两页：dns-handler 模板自带 og:image（无 twitter:image），
    // 把模板硬编码的 /og.png 换成专属图，再在 og:image 后补尺寸与 alt，补 twitter:image 及其尺寸。
    // [J04 v1.63] 原先这里只补尺寸不换图，seo.js 加了 ogImage 也换不掉 dns 页的 og:image。
    html = html.replace(/(<meta property="og:image" content=")[^"]*(">)/,
                        '$1' + ogImg + '$2\n' + ogSizeMeta);
    html = html.replace('</head>', '<meta name="twitter:image" content="' + ogImg + '">\n'
      + twSizeMeta + '\n</head>');
  }
  // 整段替换：原站 LD 的 @id / url / isPartOf / 面包屑在 rewriteIpck 后全部塌成
  // 同一个 /network/ URL，且带 FAQPage。这里给出与页面一致的 WebApplication +
  // BreadcrumbList，URL 全部等于 canonical（带尾斜杠），不带 FAQPage。
  html = html.replace(/<script[^>]*application\/ld\+json[^>]*>[\s\S]*?<\/script>/,
    '<script type="application/ld+json"' + LN + '>' + ldFor(path, seo) + '</script>');
  return html;
}

// 把 8 号原站 7 段内联脚本 + 1 段内联 CSS 换成带同一 nonce 的静态外链。
// nonce 由原响应 CSP 提供，script-src / style-src 都认带 nonce 的外链（CSP3）。
// 静态文件由 tools/extract_runtime.py 从真实渲染输出逐字节提取，不是重写模块。
const RUNTIME_FILES = {
  '/network/': 'en-overview', '/network/ip/': 'en-ip', '/network/webrtc/': 'en-rtc',
  '/zh/network/': 'zh-overview', '/zh/network/ip/': 'zh-ip', '/zh/network/webrtc/': 'zh-rtc',
};
function externalizeRuntime(html, path, nonce) {
  const file = RUNTIME_FILES[path];
  if (!file) return html;
  const N = nonce ? ' nonce="' + nonce + '"' : '';
  html = html.replace(/<style[^>]*nonce="[^"]*"[^>]*>[\s\S]*?<\/style>/,
                      '<link rel="stylesheet" href="/assets/network.css"' + N + '>');
  html = html.replace(/(<script)([^>]*nonce="[^"]*"[^>]*>)([\s\S]*?)(<\/script>)/g,
    function (m, a, b, c, z) {
      if (/application\/ld\+json/.test(b)) return m;   // LD 保留内联
      return '';                                       // 运行时移走
    });
  html = html.replace('</body>',
    '<script' + N + ' src="/assets/network-runtime/' + file + '.js"></script>\n</body>');
  return html;
}


// ---------------- v1.47 · CSP 报告收集（Report-Only 试运行） ----------------
// 试运行只记录、不拦截，对访客零影响。报告由浏览器 POST 到 /api/csp-report，
// 每条 1 次 KV 写（30 天过期）。免费版 KV 全账号一天 1,000 写，本站自带软上限
// 500 次/天（计数放 Worker 内存、按 UTC 日期归零——isolate 重启会丢计数，
// 属于软上限，超一点无妨；账号级 1,000 写是最后防线）。
// 超限 / 超大 / 非法体一律回 204 直接丢弃；KV 异常回 500（仅上报通道受影响，
// 页面照常打开）。绑定缺失时 env.CSP_REPORTS 为 undefined，同样回 500。
// [v1.48] 去重：同一天内“页面路径 + 指令 + 被拦截来源 + 来源文件 + 行号”
// 相同的报告只存第一条，其余回 204 丢弃（不计入 500 上限）。去重标记 key 带
// 当天日期、2 天过期，每天约 10 个不同组合，多花的写可忽略。
// [v1.48] 试点策略的 style-src 放宽为 'self' 'unsafe-inline'：站内 206 页
// 都在用行内 style，本来也不打算去掉——实测 BMI 页每访问 45 条报告里 42 条
// 是 style 噪声，放宽后只剩 3 条脚本类报告，500 条上限才够观察用。
// script-src 保持严格，那几段内联脚本正是以后要处理的。
const CSP_DAILY_CAP = 500;
const CSP_MAX_BYTES = 16384;
const CSP_TTL_SECONDS = 2592000; // 30 天
const CSP_DEDUP_TTL_SECONDS = 172800; // 2 天
const cspCount = { date: '', n: 0 };

function cspToday() {
  return new Date().toISOString().slice(0, 10); // UTC 日期，与免费额度重置口径一致
}

// FNV-1a 32 位 hash（同步、无依赖），只用于去重 key 的定长化。
function fnv1aHex(str) {
  let h = 0x811c9dc5;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return (h >>> 0).toString(16).padStart(8, '0');
}

// 去重 key：页面路径 + 生效指令（无则用违规指令）+ 被拦截来源 + 来源文件 + 行号。
// document-uri 只取 pathname，避免同一页带不同 query 被当成不同组合。
function cspDedupKey(rep) {
  let path = '';
  try {
    path = new URL(rep['document-uri'] || '').pathname;
  } catch (_) {
    path = String(rep['document-uri'] || '');
  }
  const dir = rep['effective-directive'] || rep['violated-directive'] || '';
  const blocked = rep['blocked-uri'] || '';
  const file = rep['source-file'] || '';
  const line = rep['line-number'] != null ? String(rep['line-number']) : '';
  return 'csp:seen:' + cspToday() + ':' +
    fnv1aHex([path, dir, blocked, file, line].join('|'));
}

async function handleCspReport(req, env) {
  if (req.method !== 'POST') {
    return new Response('Method Not Allowed', { status: 405, headers: { 'Cache-Control': 'no-store' } });
  }
  let raw = '';
  try {
    raw = await req.text();
  } catch (_) {
    return new Response(null, { status: 204 });
  }
  if (!raw || raw.length > CSP_MAX_BYTES) return new Response(null, { status: 204 });
  let body;
  try {
    body = JSON.parse(raw);
  } catch (_) {
    return new Response(null, { status: 204 });
  }
  if (!body || typeof body !== 'object' || !body['csp-report']) {
    return new Response(null, { status: 204 });
  }
  if (!env || !env.CSP_REPORTS) return new Response('KV binding missing', { status: 500 });
  const today = cspToday();
  if (cspCount.date !== today) { cspCount.date = today; cspCount.n = 0; }
  if (cspCount.n >= CSP_DAILY_CAP) return new Response(null, { status: 204 });
  // [v1.48] 去重：今天已存过同一组合 → 204 丢弃，不计入上限。
  // get 失败时按“未见过”处理继续写（put 失败自会回 500），避免读抖动丢报告。
  const rep = body['csp-report'];
  const seenKey = cspDedupKey(rep);
  let seen = false;
  try {
    seen = (await env.CSP_REPORTS.get(seenKey)) != null;
  } catch (_) {
    seen = false;
  }
  if (seen) return new Response(null, { status: 204 });
  const key = 'csp:' + new Date().toISOString() + ':' +
    Math.random().toString(16).slice(2, 10);
  try {
    await env.CSP_REPORTS.put(key, JSON.stringify(body).slice(0, 8192),
                              { expirationTtl: CSP_TTL_SECONDS });
    await env.CSP_REPORTS.put(seenKey, '1',
                              { expirationTtl: CSP_DEDUP_TTL_SECONDS });
  } catch (_) {
    return new Response('KV write failed', { status: 500 });
  }
  cspCount.n += 1;
  return new Response(null, { status: 204, headers: { 'Cache-Control': 'no-store' } });
}

// [v1.64] 全站 CSP 强制策略：script-src 严格 'self'（行内脚本已全部外链化）；
// img-src 补 blob:——图片压缩工具预览用 Image.src = blob:URL；
// style-src 仍放宽 'unsafe-inline'（行内 style 不打算去掉）。
// network 页自带 nonce 策略，wrapper 里跳过不叠加。
const CSP_POLICY = "default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self' 'unsafe-inline'; "
  + "img-src 'self' data: https: blob:; font-src 'self' data:; connect-src 'self' https:; "
  + "frame-src 'none'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'; "
  + "report-uri /api/csp-report";

// [v1.65] 全局 CSP 每响应 nonce：Cloudflare 边缘注入的行内脚本（__CF$cv$params，
// JavaScript Detections / Bot Fight Mode 之类）在免费版后台无开关可关（BFM 本就
// 是关的，JSD 后台根本不存在），关不掉；CSP 带 nonce 时 CF 会把 nonce 打到自
// 己注入的脚本上使其放行、不再违规——network 页 6 页带 nonce、KV 16 条违规
// 无一条来自 /network/，已证明这条路走得通。nonce 每响应新鲜生成，16 字节
// 随机 → base64（去 = 填充，只含 base64 字符，合法）；除 script-src 加 nonce
// 外策略其余部分与 CSP_POLICY 一字不差。
function makeNonce() {
  const a = new Uint8Array(16);
  crypto.getRandomValues(a);
  let raw = '';
  for (let i = 0; i < a.length; i++) raw += String.fromCharCode(a[i]);
  return btoa(raw).replace(/=/g, '');
}
function cspPolicy(nonce) {
  return CSP_POLICY.replace("script-src 'self'",
    "script-src 'self' 'nonce-" + nonce + "'");
}


// [v1.74] 页脚 /disclaimer/ 链接统一注入（方案 B）：全站页脚没有共享来源
// （258 个静态文件各自内联、动态页由 hubFoot() 生成），逐文件改必然漂移，
// 故在 wrapper 层对 served HTML 统一注入。注意：该链接不在任何静态文件里，
// 只存在于线上/本地 Worker 的 served HTML——审计时以渲染输出为准，
// 不要拿磁盘 grep 结果当线上状态。
// 已有链接检查必须限定在页脚块内、绝不能对整页检查：38 个页面正文里
// 本来就有指向 /disclaimer/ 的链接但页脚没有，整页检查会把这 38 页
// 全部误判为“已有”而跳过，页脚将永远缺链。
function injectFooterDisclaimer(html) {
  // 目标块选择：动态页有 handler 自己的 <footer>（dns 页脚 / network 的
  // ipck-sourcebar）在 hubFoot 之前，直接取第一个 <footer> 会注错块。
  // 故在所有页脚块里选第一个含 Sources 链接的块（全站 hubFoot 与全部
  // 静态页脚都有 Sources 链）；一个都没有时才退回第一个页脚块走 fallback。
  const blocks = [...html.matchAll(/<footer\b[^>]*>[\s\S]*?<\/footer>/gi)];
  if (!blocks.length) return html; // 无页脚（16 个 answers 页）→ 原样不动
  const m = blocks.find(b => /href="(\/zh)?\/sources\/"/.test(b[0])) || blocks[0];
  let foot = m[0];
  const hasDisclaimer = /href="(\/zh)?\/disclaimer\/"/i.test(foot);
  const hasPicCalc = foot.includes('href="https://piccalc.com');
  if (hasDisclaimer && hasPicCalc) return html;
  // 语言按页脚块内容判定（不依赖 URL）：页脚含 /zh/ 链接即中文页脚
  const zh = foot.includes('href="/zh/');
  const pre = zh ? '/zh' : '';
  const parts = [];
  if (!hasDisclaimer) parts.push('<a href="' + pre + '/disclaimer/">' + (zh ? '免责声明' : 'Disclaimer') + '</a>');
  if (!hasPicCalc) parts.push('<a href="https://piccalc.com' + (zh ? '/zh/' : '/') + '">' + (zh ? 'PicCalc 图片工具' : 'PicCalc image tools') + '</a>');
  const link = parts.join(' · ');
  // 主锚点：页脚块内 Sources 链接起始标签之前插入，并原样复用锚点前的
  // 分隔符（多行页是 " ·\n"、单行页是 " · "），使产出与首页页脚逐字同式。
  const srcTag = '<a href="' + pre + '/sources/">';
  const i = foot.indexOf(srcTag);
  if (i >= 0) {
    const sepMatch = foot.slice(0, i).match(/ ·(\s*)$/);
    const sep = sepMatch ? sepMatch[1] : ' ';
    foot = foot.slice(0, i) + link + ' ·' + sep + foot.slice(i);
  } else {
    // 防御性 fallback：当前语料触发 0 次；留可观测标记，绝不静默跳过。
    console.warn('[footer-inject] footer without Sources anchor; fell back to </footer> insertion');
    foot = foot.replace(/<\/footer>/i, link + '</footer>');
  }
  return html.slice(0, m.index) + foot + html.slice(m.index + m[0].length);
}

// [v2.00] 左上角品牌统一注入：ARMOR 切角 D 标 + DOVIREN 双色字标（用户选定图）。
// 静态页 258 个文件各自内联 brand 锚点，逐文件改必然漂移，故与页脚注入
// 同理在 wrapper 层统一替换；只匹配 class="brand" 的 Doviren 锚点。
const BRAND_HTML = '<svg class="brand-mark" width="38" height="38" viewBox="0 0 40 40" aria-hidden="true" focusable="false">'
  + '<path d="M4 4h21l11 11v21H15L4 25Z" fill="none" stroke="#ffc61a" stroke-width="2.4" stroke-linejoin="round"/>'
  + '<path d="M14.5 10.5h6.2A9.5 9.5 0 0 1 20.7 29.5h-6.2Z" fill="#ffc61a"/>'
  + '<path d="M19 15.8h1.6a4.2 4.2 0 0 1 0 8.4H19Z" fill="#080a0e"/></svg>'
  + '<span><span class="brand-word">DOVI<em>REN</em></span>'
  + '<span class="brand-sub">TOOLS // ARMOR // LAB</span></span>';
function injectBrand(html) {
  return html.replace(/<a class="brand" href="([^"]*)">Doviren<\/a>/g,
    '<a class="brand" href="$1">' + BRAND_HTML + '</a>');
}

// [v1.83] 手机端导航布局：品牌左上、语言右上、菜单整排在下。
// hub.css 有 1 天缓存，关键布局内联注入，避免用户手机一天内看不到新版。
// [v2.10] 手机端五大类改两行大按钮：第一行在线工具/IP查询/域名解析查询，
// 第二行导航目录/实测实验室；17px 加粗、48px 高。只有当前选中页黄框黄字，
// 其余白字中性边框（用户 2026-12-31 定版，IP/DNS 不常驻高亮）。
const NAV_MOBILE_CSS = '@media(max-width:680px){'
  + '.hubbar{gap:10px!important;padding:8px 14px 12px!important}'
  + '.hubbar .brand{order:1}.hubbar .brand-word{font-size:19px}.hubbar .brand-mark{width:32px;height:32px}.hubbar .brand-sub{font-size:7.5px}.alltools{display:none!important}.hubbar .lang{order:2;margin-left:auto!important}'
  + '.hubnav{order:3!important;flex:1 1 100%!important;display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr));gap:6px!important;overflow:visible!important}'
  + '.hubnav a{display:flex!important;align-items:center;justify-content:center;min-height:38px;padding:4px 3px;box-sizing:border-box;text-align:center;line-height:1.25;font-size:14px!important;letter-spacing:0!important;font-weight:800!important;color:#fff!important;background:#39434f;border:none;border-radius:0;text-decoration:none;white-space:normal!important;overflow-wrap:anywhere;position:relative;isolation:isolate;clip-path:polygon(0 0,calc(100% - 10px) 0,100% 10px,100% 100%,10px 100%,0 calc(100% - 10px))}'
  + '.hubnav a:nth-child(1){order:1;grid-column:span 2}.hubnav a:nth-child(3){order:2;grid-column:span 2}.hubnav a:nth-child(4){order:3;grid-column:span 2}'
  + '.hubnav a:nth-child(2){order:4;grid-column:span 3}.hubnav a:nth-child(5){order:5;grid-column:span 3}'
  + '.hubnav a:nth-child(4){font-size:13px!important}'
  + '.hubnav a::before{content:"";position:absolute;inset:1px;z-index:-1;background:#10141b;clip-path:polygon(0 0,calc(100% - 9px) 0,100% 9px,100% 100%,9px 100%,0 calc(100% - 9px))}'
  + '.hubnav a.is-active{color:#ffc61a!important;background:#ffc61a!important}'
  + '.hubnav a.is-active::before{inset:2px;background:#1a1608;clip-path:polygon(0 0,calc(100% - 8px) 0,100% 8px,100% 100%,8px 100%,0 calc(100% - 8px))}'
  + '}';
const NAV_MOBILE_STYLE = '<style>' + NAV_MOBILE_CSS + '</style>';
// 当前页所属大类：给对应导航链接打 is-active（黄框只给选中页）。
function markNavActive(html, pathname) {
  const p = pathname || '/';
  const zh = p === '/zh/' || p.startsWith('/zh/');
  const base = zh ? '/zh' : '';
  let active = null;
  if (p.startsWith(base + '/tools/')) active = base + '/tools/';
  else if (p.startsWith(base + '/nav/')) active = base + '/nav/';
  else if (p.startsWith(base + '/network/')) active = base + '/network/';
  else if (p.startsWith(base + '/dns/') || p.startsWith(base + '/guides/dns/')) active = base + '/dns/';
  else if (p.startsWith(base + '/lab/')) active = base + '/lab/';
  if (!active) return html;
  return html.replace('<nav class="hubnav">', '<nav class="hubnav">')
    .replace('<a href="' + active + '">', '<a href="' + active + '" class="is-active" aria-current="page">');
}
function injectNavStyle(html, csp, pathname) {
  html = markNavActive(html, pathname);
  // [v2.00] CSS 文件名无哈希、有一天缓存：统一给样式表链接打版本，
  // 否则用户一天内看到的是旧皮新骨。只改 href 查询串，不改 URL 结构。
  html = html.replace(/\/(favicon\.(?:svg|ico)|apple-touch-icon\.png)(?:\?v=\d+)?"/g, '/$1?v=211"');
  html = html.replace(/\/assets\/(hub|hub-unify|network)\.css(?:\?v=\d+)?"/g, '/assets/$1.css?v=211"')
             .replace(/\/assets\/css\/(style-(?:en|zh))\.css(?:\?v=\d+)?"/g, '/assets/css/$1.css?v=211"');
  // [v2.06] 站内截图/OG 图同名换新后浏览器还缓存旧图（max-age 一天）：
  // 全部 shots/ 与 og.png 引用打版本串强制取新图，页面对应关系不变。
  html = html.replace(/((?:https:\/\/hub\.piccalc\.com)?\/(?:shots\/[^"?]+\.(?:png|webp|jpg)|og\.png))(?:\?v=\d+)?"/g, '$1?v=211"');
  if (!html.includes('class="hubbar"')) return html;
  // [v2.00] 顶栏右侧黄按钮（选定图 ALL 56 TOOLS），与语言框同排；
  // 静态页 258 个文件各自内联顶栏，统一在 wrapper 层注入防漂移。
  if (!html.includes('class="alltools"')) {
    const zhBar = html.includes('<a class="brand"') && /class="brand"[^>]*href="\/zh\//.test(html);
    const btn = zhBar
      ? '<a class="alltools" href="/zh/tools/">全部 56 工具 ▸</a>'
      : '<a class="alltools" href="/tools/">ALL 56 TOOLS ▸</a>';
    html = html.replace(/(<details class="lang">[\s\S]*?<\/details>)(\s*<\/div>)/,
                        (m, a, b) => a + btn + b);
  }
  // network 页 CSP 只认 nonce 样式，无 nonce 的内联 <style> 会被浏览器拦下
  // （IP 页菜单一直是旧样式的根因）；从响应 CSP 头取 nonce 补上。
  const m = /'nonce-([A-Za-z0-9+/=_-]+)'/.exec(csp || '');
  const style = m ? NAV_MOBILE_STYLE.replace('<style>', '<style nonce="' + m[1] + '">') : NAV_MOBILE_STYLE;
  if (html.includes(style)) return html;
  return html.replace(/<\/head>/i, style + '</head>');
}

export default {
  async fetch(req, env, ctx) {
    const res = await handleFetch(req, env, ctx);
    // [v1.74] 页脚注入：只对 GET + text/html + 200/404 才读 body 注入；
    // /api/* JSON、sitemap.xml、version.txt、robots.txt、CSS/JS/图片、
    // GSC 验证文件等非 HTML 响应在读 body 前就被 Content-Type 门拦截。
    let body = res.body;
    let injectedChanged = false;
    if (req.method === 'GET' && (res.status === 200 || res.status === 404)) {
      const ct0 = res.headers.get('Content-Type') || '';
      if (ct0.startsWith('text/html')) {
        const html0 = await res.text();
        body = html0.includes('<body') ? injectNavStyle(injectBrand(injectFooterDisclaimer(html0)), res.headers.get('Content-Security-Policy'), new URL(req.url).pathname) : html0;
        injectedChanged = body !== html0;
      }
    }
    const h = new Headers(res.headers);
    // 注入后 body 变长：上游（ASSETS）的 Content-Length 已失效，必须删掉，
    // 否则响应会按旧长度被截断（本地实测页尾被切掉、</footer> 丢失）。
    if (injectedChanged) h.delete('Content-Length');
    const ctNow = h.get('Content-Type') || '';
    if (ctNow.startsWith('text/html') && !ctNow.includes('charset')) h.set('Content-Type', 'text/html; charset=utf-8');
    if (!h.has('X-Content-Type-Options')) h.set('X-Content-Type-Options', 'nosniff');
    if (!h.has('Referrer-Policy')) h.set('Referrer-Policy', 'strict-origin-when-cross-origin');
    if (!h.has('X-Frame-Options')) h.set('X-Frame-Options', 'SAMEORIGIN');
    // [v1.64] 全站 CSP 转强制：200 / 404 的 HTML 响应统一加 CSP_POLICY。
    // 跳过：/network/（自带 nonce 头，双头取交集会丢 stun:）、/api/、
    // 已带 CSP 头的响应、非 200/404 状态、非 text/html 内容。
    const wp = new URL(req.url).pathname;
    if (!h.has('Content-Security-Policy') && (res.status === 200 || res.status === 404)
        && ctNow.startsWith('text/html')
        && !wp.startsWith('/network/') && !wp.startsWith('/api/')) {
      h.set('Content-Security-Policy', cspPolicy(makeNonce()));
    }
    return new Response(body, { status: res.status, statusText: res.statusText, headers: h });
  },
  async scheduled(event, env, ctx) {
    if (ipck.scheduled) return ipck.scheduled(event, env, ctx);
  },
};

async function handleFetch(req, env, ctx) {
    const u = new URL(req.url);
    const p = u.pathname;

    // [v1.36b] www.hub.piccalc.com 是二级子域，Universal SSL 的 *.piccalc.com 盖不到，
    // 需在本项目「自定义域和路由」把它作为精确主机名绑定，CF 会为它单独签证书。
    // 绑定后请求进本 Worker：一律 301 回规范主机，避免 www / 非 www 两套 200 重复收录。
    // 后台未绑定时这段代码完全不生效。
    if (u.hostname === 'www.hub.piccalc.com' && (req.method === 'GET' || req.method === 'HEAD')) {
      return new Response('', { status: 301, headers: {
        'Location': 'https://hub.piccalc.com' + p.replace(/^\/+/, '/') + u.search,
        'Cache-Control': 'public, max-age=3600',
      } });
    }

    // [v1.46] 通用非规范 host 301：除 hub.piccalc.com 外的任何主机（workers.dev
    // 预览域、旧域、误绑域）上的页面请求一律 301 到规范主机。只收 GET/HEAD；
    // /api/* 除外（便于预览调试）；开关语义沿用 ipck-handler 0c：PUBLIC_MODE=false
    // 或 CANON_REDIRECT=false 时关闭（仅调试用，默认开启）。
    if (u.hostname !== 'hub.piccalc.com' && (req.method === 'GET' || req.method === 'HEAD')
        && !p.startsWith('/api/')
        && String((env && env.PUBLIC_MODE) || '').toLowerCase() !== 'false'
        && String((env && env.CANON_REDIRECT) || '').toLowerCase() !== 'false') {
      return new Response('', { status: 301, headers: {
        'Location': 'https://hub.piccalc.com' + p.replace(/^\/+/, '/') + u.search,
        'Cache-Control': 'public, max-age=3600',
      } });
    }

    // [v1.36] 折叠重复斜杠路径：//tools/ → /tools/。CF 边缘对 // 路径默认回 307，
    // 归一到 301 后与其它无斜杠变体口径一致；放在最前，不影响 /api、/geo 等分支。
    if (/^\/{2,}/.test(p) && (req.method === 'GET' || req.method === 'HEAD')) {
      return new Response('', { status: 301, headers: {
        'Location': u.origin + '/' + p.replace(/^\/+/, '') + u.search,
        'Cache-Control': 'public, max-age=3600',
      } });
    }

    // [v1.33] 尾斜杠归一：探测制，不依赖 Accept 头。
    // v1.31/v1.32 用 includes('text/html') 判定，导致 Accept:*/* 的社交卡片抓取、
    // Twitterbot、部分 CLI 直接落到 404 或 200 不归一（/network/ip、/dns 尤其明显）。
    // 改为只看「GET/HEAD + 无扩展名 + 目标目录有静态壳」，任何客户端都走同一条 301。
    // 放在 DNS/NET 分支之前，动态页也能命中；/api、/version.txt、/robots.txt 排除。
    if ((req.method === 'GET' || req.method === 'HEAD')
        && p !== '/' && !p.endsWith('/') && !/\.[a-z0-9]+$/i.test(p)
        && !p.startsWith('/api/') && p !== '/version.txt' && p !== '/robots.txt') {
      const probe = await env.ASSETS.fetch(new Request(u.origin + p + '/' + u.search));
      if (probe.status === 200) {
        return new Response('', { status: 301, headers: {
          'Location': u.origin + p + '/' + u.search,
          'Cache-Control': 'public, max-age=3600',
          'Vary': 'Accept',
        } });
      }
    }

    // [v1.33] N11 · /index.html 变体归一到规范目录（只在该目录静态壳存在时 301）。
    // /dns/index.html、/network/index.html 没有静态壳，保持 404，不制造新 URL。
    if ((req.method === 'GET' || req.method === 'HEAD') && p.endsWith('/index.html')) {
      const dir = p.slice(0, -'index.html'.length);
      const ip = await env.ASSETS.fetch(new Request(u.origin + dir + u.search));
      if (ip.status === 200) {
        return new Response('', { status: 301, headers: {
          'Location': u.origin + dir + u.search,
          'Cache-Control': 'public, max-age=3600',
        } });
      }
    }

    // [v1.33] N10 · /404/ 与 /zh/404/ 是错误页的实体，不该作为可索引 200 页面。
    // 用对应语言的 404 内容回 404 状态；/404.html 本身是 CF 约定文件，保持原样。
    if (p === '/404/' || p === '/zh/404/') {
      const zh404 = p.startsWith('/zh/');
      const nfp = zh404 ? '/zh/404/index.html' : '/404.html';
      const nf = await env.ASSETS.fetch(new Request(new URL(nfp, u.origin)));
      if (nf.status === 200) {
        const nh = new Headers(nf.headers);
        nh.set('Cache-Control', 'no-store');
        nh.set('X-Robots-Tag', 'noindex, nofollow');
        return new Response(nf.body, { status: 404, headers: nh });
      }
      return new Response('Not found', { status: 404, headers: { 'Cache-Control': 'no-store' } });
    }

    // ---- DNS 模块 ----
    if (DNS_PREFIX.test(p) || p === '/api/dns') {
      let sub = p.replace(/^\/dns/, '').replace(/^\/zh\/dns/, '');
      let mapped = sub || '/';
      if (p.startsWith('/zh/')) mapped = '/zh-CN' + (sub === '/' ? '/' : sub);
      if (p === '/api/dns') mapped = '/api/dns';
      // 关键修复：保留 query string。之前 new URL(mapped, origin) 把 ?name=...&type=... 丢了，
      // DNS 前端 fetch('/api/dns?name=...') 收到空参数，页面显示「未查询到解析记录」。
      const u2 = new URL(mapped + u.search, u.origin);
      const res = await dns.fetch(new Request(u2.toString(), req), env, ctx);
      const ct = (res.headers.get('content-type') || '');
      if (!ct.includes('text/html')) return res;   // /api/dns 直接原样返回
      // DNS 站把 canonical / og:url 按「请求 URL 的 origin + /」生成，会指到 hub 根域。
      // 收敛到 /dns/ 或 /zh/dns/，避免全站 canonical 串味。
      const pref = p.startsWith('/zh/') ? '/zh/dns/' : '/dns/';
      let b = await res.text();
      b = b.replace(/(href|content)="https:\/\/hub\.piccalc\.com\/"/g,
                    '$1="https://hub.piccalc.com' + pref + '"');
      // 中文 DNS 站的 canonical / og:url 写的是 /zh-CN/，收敛成 /zh/dns/
      b = b.replace(/https:\/\/hub\.piccalc\.com\/zh-CN\//g,
                    'https://hub.piccalc.com/zh/dns/');
      b = b.replace(/(href)="\/zh-CN\//g, '$1="/zh/dns/');
      b = b.replace(/(href|content)="\/"/g, '$1="' + pref + '"');
      // DNS 自带合规链接是裸路径 /about /privacy /terms /contact，
      // 指到全站统一合规页（带尾斜杠），避免落到不存在的静态页或 DNS 自己的旧页。
      for (const k of ['about','privacy','terms','contact','disclaimer','sources','data-rights']) {
        const re2 = new RegExp('(href)="/' + k + '"', 'g');
        b = b.replace(re2, '$1="/' + k + '/"');
      }
      const dnsZh = p.startsWith('/zh/');
      b = cleanDns(b, dnsZh);
      // [v1.25] The DNS tool is the highest-traffic entry point; give the measurement
      // data a real internal link here instead of leaving /lab/ reachable only from home.
      const labPre = dnsZh ? '/zh' : '';
      const labBlock = dnsZh
        ? '<section class="prose" style="margin-top:18px"><h2>这组数字我们真的测过</h2>' +
          '<p>本页查的是一次解析结果；<a href="' + labPre + '/lab/">实测实验室</a>公开的是另一类东西：向 8 个公共解析器发出 560 次明文 UDP/53 查询，逐行 CSV 与完整 JSON 都可下载。解析器的时延中位数、同一条记录在不同解析器上的剩余 TTL、以及应答段里没有所查类型的那些行，都在里面。</p>' +
          '<p><a class="btnlink" href="' + labPre + '/lab/public-resolvers/">八个解析器实测 →</a> · ' +
          '<a class="btnlink" href="' + labPre + '/lab/ttl-cache/">为什么 TTL 会不一样 →</a> · ' +
          '<a class="btnlink" href="' + labPre + '/lab/type-mismatch/">那些反常的行 →</a></p></section>'
        : '<section class="prose" style="margin-top:18px"><h2>We measured this — see the raw data</h2>' +
          '<p>This page answers one lookup. The <a href="' + labPre + '/lab/">measurement lab</a> publishes something else: 560 plain UDP/53 queries against eight public resolvers, with the per-query CSV and full JSON available to download. Resolver latency medians, differing remaining TTLs for the same record, and the rows whose answer section did not contain the requested type are all there.</p>' +
          '<p><a class="btnlink" href="' + labPre + '/lab/public-resolvers/">Eight resolvers, measured →</a> · ' +
          '<a class="btnlink" href="' + labPre + '/lab/ttl-cache/">Why TTLs disagree →</a> · ' +
          '<a class="btnlink" href="' + labPre + '/lab/type-mismatch/">The odd rows, published →</a></p></section>';
      // [v1.95] DNS 页补记录类型/TTL/排查说明（中文页静态可见文本此前仅约1188字）
      const guideBlock = dnsZh ? "<section class=\"prose v195-extra\" style=\"margin:26px 0 0;line-height:1.8\"><h2 style=\"font-size:1.3rem;margin:24px 0 12px\">域名解析结果怎么读：记录类型、TTL 与查不到时怎么办</h2><p>查一个域名，本质是问解析器「这个名字现在指向哪里、这份答案还能缓存多久」。先按类型分清：A 记录是 IPv4 地址，如 93.184.216.34，浏览器连的就是它；AAAA 是 IPv6 地址，一串冒号分隔的十六进制；CNAME 是别名，指向另一个域名而不是 IP，常见于 www 指向主站或 CDN 给的地址，根域名（@）因为同时挂着 NS 等记录，通常不能再放 CNAME；MX 是收邮件的服务器，前面带优先级数字，数字越小越先投递，比如 10 比 20 优先，它和网站打开的 IP 没有关系；TXT 是自由文本，放 SPF、DKIM 和站点验证字符串，查不到验证记录时先确认是不是查错了主机名，很多验证记录挂在 _dmarc、selector._domainkey 这类子域名下；NS 则是这个域名交给哪几台权威服务器管，改解析不生效时先看 NS 是不是还指着旧服务商。</p><p>每条结果后面的 TTL 是缓存秒数：300 就是 5 分钟，3600 是 1 小时，86400 是整整 24 小时。TTL 显示的往往不是你设置的值，而是这台解析器缓存里剩下的倒计时，所以不同解析器查同一条记录，TTL 差几百秒很正常。计划换服务器时，应提前至少一个旧 TTL 的时间把 TTL 调小到 300，等旧缓存过期再改指向，这样切换后最多约 5 分钟就能收敛；直接改一条 TTL=86400 的记录，最坏要等一天。还要留意多条同名记录：一个域名可以同时有两条 A 记录做分担，解析器轮换返回顺序，只看到其中一个 IP 不代表另一条不存在；AAAA 同理。MX 也常有两条以上，优先级 10 的先收、连不上才轮到 20，只查到一条时先怀疑是不是查错了域名。</p><p>查不到时按顺序排查：先分清是「域名不存在」还是「这个类型没有记录」——有 A 没 AAAA 只是没配 IPv6，不算故障；再核对主机名，@、www 和子域名是三条不同的记录；然后看 NS 是否已委托到你改记录的那家；最后等一等，刚改的记录要等各处缓存按 TTL 过期，期间新旧答案并存是正常现象。另外，刚在服务商后台改完记录就立刻查，查到的仍可能是旧值，这不等于没保存成功——先看返回的 TTL 还剩多少，倒计时走完再查才算数；如果 TTL 已经很小却长期不变，再去核对 NS 委托和记录主机名。本页是实时查询，问的是公共解析器此刻的答案；<a href=\"/zh/lab/\">实测实验室</a>则不同，它公布的是固定时点对 8 个解析器批量探测的原始数据，用来比较解析器之间的差异，不是查你自己域名的工具。想确认自己当前出口 IP 用 <a href=\"/zh/network/ip/\">IP 查询</a>，想系统了解记录字段的含义看 <a href=\"/zh/guides/dns/\">DNS 指南</a>。</p></section>" : "<section class=\"prose v195-extra\" style=\"margin:26px 0 0;line-height:1.8\"><h2 style=\"font-size:1.3rem;margin:24px 0 12px\">Reading a lookup during a server migration</h2><p>Moving a site? Note the A record's TTL first: 86400 lets resolvers cache the old address up to 24 hours, so lower it to 300 (five minutes) at least a day ahead, then change the address. Afterwards, the new IP with a small counting-down TTL means caches are updating; a stubborn old address usually means that resolver still holds pre-change cache, not a failed edit.</p><p>Each type controls something different: A/AAAA send browsers to IPv4/IPv6 addresses, CNAME aliases a name (www to a CDN hostname), MX with its priority routes mail and is untouched by a web move, TXT carries SPF and verification strings, and NS names the authoritative provider — if NS still points at the old host, edits elsewhere are never seen. No AAAA answer just means no IPv6. For measured resolver comparisons see the <a href=\"/lab/\">network measurement lab</a>; your own connection's address is at <a href=\"/network/ip/\">IP lookup</a>, field-by-field detail is in the <a href=\"/guides/dns/\">DNS guide</a> goes deeper.</p></section>";
      if (b.indexOf('</main>') >= 0) b = b.replace('</main>', guideBlock + '</main>', 1);
      if (b.indexOf('</main>') >= 0) b = b.replace('</main>', labBlock + '</main>', 1);
      // [v1.31] 核心网络子页入链过少：DNS 结果页再补 3 条 network 链接（中英各一套）
      const netBlock = dnsZh
        ? '<section class="prose" style="margin-top:14px"><h2>同一次连接还能查什么</h2>' +
          '<p>解析结果之外，<a href="/zh/network/ip/">查本机 IP 与归属</a>能显示这个出口的国家和 ASN；' +
          '<a href="/zh/network/webrtc/">WebRTC 泄露自查</a>检查浏览器暴露的地址是否与出口一致；' +
          '<a href="/zh/network/">网络总览</a>把三者放在一起看。</p></section>'
        : '<section class="prose" style="margin-top:14px"><h2>What else this connection can tell you</h2>' +
          '<p>Beyond the answer section, <a href="/network/ip/">IP lookup</a> shows the country and ASN of this exit, ' +
          '<a href="/network/webrtc/">WebRTC leak test</a> checks whether the browser exposes a different public address, ' +
          'and the <a href="/network/">network overview</a> puts all three together.</p></section>';
      if (b.indexOf('</main>') >= 0) b = b.replace('</main>', netBlock + '</main>', 1);
      // v1.22 dns ld url：原站 WebApplication.url 用内部首页路径，合并后应为 /dns/ 或 /zh/dns/
      const dnsCanon = (b.match(/<link rel="canonical" href="([^"]+)"/) || [])[1];
      if (dnsCanon) b = b.replace(/"url"\s*:\s*"https:\/\/hub\.piccalc\.com\/(?:zh-CN\/|zh\/)?"(\s*[,}])/g,
                                  '"url":' + JSON.stringify(dnsCanon) + '$1');
      const dnsNonce = cspNonce(res);
      b = unify(b, dnsZh, 'dns', p, dnsNonce);
      b = seoOverride(b, p, dnsNonce);
      const dh = new Headers(res.headers);
      dh.set('Cache-Control', 'public, max-age=0, must-revalidate');
      return new Response(b, { status: res.status, headers: dh });
    }

    // [v1.28] 8 号原站遗留在 /network/ 下的法务页不再可达：
    // ipckPath() 会把 /network/about/ 映射到旧 About（含合并残留），
    // 统一 301 到 hub 自己的合规页，避免第二套可索引文本。
    const LEGACY_LEGAL = /^\/(zh\/)?network\/(about|privacy|terms|contact|sources|disclaimer|data-rights)\/?$/;
    const legalHit = p.match(LEGACY_LEGAL);
    if (legalHit) {
      const pre = legalHit[1] || '';
      return new Response('', { status: 301, headers: {
        'Location': 'https://hub.piccalc.com/' + pre + legalHit[2] + '/',
        'Cache-Control': 'public, max-age=3600',
      } });
    }

    // ---- 网络模块：8 号原站完整页面（IP 归属 / WebRTC 自查）----
    if (NET_PREFIX.test(p)) {
      const zh = p.startsWith('/zh/');
      const mapped = ipckPath(p);
      const u2 = new URL(mapped + u.search, u.origin);
      const res = await ipck.fetch(new Request(u2.toString(), req), env, ctx);
      const ct = (res.headers.get('content-type') || '');
      if (!ct.includes('text/html')) return res;
      const raw = rewriteIpck(await res.text(), zh);
      const netNonce = cspNonce(res);
      let body = unify(raw, zh, 'network', p, netNonce);
      body = externalizeRuntime(body, p, netNonce);
      body = seoOverride(body, p, netNonce);
      const nh = new Headers(res.headers);
      // 页面外壳不含访客 IP，可缓存；/api/* 仍由 8 号 handler 返回 no-store。
      nh.set('Cache-Control', 'public, max-age=0, must-revalidate');
      return new Response(body, { status: res.status, headers: nh });
    }

    // [v1.47] CSP 报告上报口：必须放在 /api/ 委托之前，否则落到 ipck handler。
    if (p === '/api/csp-report') return handleCspReport(req, env);

    // ---- 8 号原有接口 ----
    if (p.startsWith('/api/')) return ipck.fetch(req, env, ctx);

    // [v1.53 自查 SA-P0-1] GSC 所有权验证文件：与 /version.txt 同款事故——
    // 该分支只在 ipck-handler 里定义过，但 index.js 只把 /network/* 与 /api/*
    // 交给 ipck，根目录 .html 请求到不了，线上实测 404。这里在 ASSETS 分支前直出。
    // 文件名/内容可用 GSC_VERIFY_FILE / GSC_VERIFY_CONTENT 覆盖，未配置时走历史默认值。
    // 不 301、不加 noindex（Google 复核要直接取到 200 正文）。
    {
      const gscFile = String((env && env.GSC_VERIFY_FILE) || 'google6474e28bb6098302.html').replace(/^\/+/, '');
      if (gscFile && p === '/' + gscFile) {
        const gscBody = String((env && env.GSC_VERIFY_CONTENT) || ('google-site-verification: ' + gscFile));
        return new Response(gscBody + '\n', { status: 200, headers: {
          'Content-Type': 'text/plain; charset=utf-8',
          'Cache-Control': 'no-store',
        } });
      }
    }

    // [v1.28] 部署自检口：原先只在子 handler 里定义、index.js 不路由，线上实测 404。
    // 这里直出，数字与当前仓库一致（248 个 URL / 274 个 HTML）。
    if (p === '/version.txt') {
      let geoV = 'unknown', geoRows = 'unknown';
      try {
        const gm = await env.ASSETS.fetch(new Request(u.origin + '/geo/meta.json'));
        if (gm.ok) { const j = await gm.json(); geoV = j.version || 'unknown'; geoRows = j.rowCount || 'unknown'; }
      } catch (_) { /* 库未随包部署时如实报 unknown，不编值 */ }
      const v = [
        'BUILD_ID=' + BUILD.buildId,
        'BUILD_DATE=' + BUILD.buildDate,
        'BUILD_SHA=' + BUILD.buildSha,
        'SHA_SOURCE=' + BUILD.shaSource,
        'GEO_VERSION=' + geoV,
        'GEO_ROWS=' + geoRows,
        'SITE=Doviren / hub.piccalc.com',
        'SITEMAP_URLS=' + BUILD.sitemapUrls,
        'STATIC_HTML_PAGES=' + BUILD.staticHtmlPages,
        'DYNAMIC_PAGES=' + BUILD.dynamicPages,
        '',
      ].join('\n');
      return new Response(v, { status: 200, headers: {
        'Content-Type': 'text/plain; charset=utf-8',
        'Cache-Control': 'no-store',
        'X-Robots-Tag': 'noindex, nofollow',
      } });
    }

    // 其余全部静态资源（尾斜杠归一已在 handleFetch 入口统一处理）
    // [v1.31] 数据资产不再对匿名公开。geodb.js 走 env.ASSETS 内部绑定读取，
    // 不经过本路由；公开访问一律 404，避免 360 MB 库被整包镜像 / 刷出网。
    if (p.startsWith('/geo/')) {
      return new Response('Not found', { status: 404, headers: { 'Cache-Control': 'no-store' } });
    }
    let assetRes = await env.ASSETS.fetch(req);
    // [v1.31] /geo/ 公开路由已 404；内部 env.ASSETS 读取不走这里，无需长缓存包装。
    // [v1.29] CF Workers Assets 默认给静态文件 max-age=0，浏览器每次进站都要
    // 对 CSS / JS 发一次条件请求，v1.27 外置出去的 90 KB runtime 等于白拆。
    // 文件名不带内容哈希，所以不用 immutable（改版会拿到旧文件），用一天 +
    // must-revalidate：重复访问走缓存，发版后一天内自动收敛。
    if (assetRes.status === 200 && !p.endsWith('.html') && !p.endsWith('.xml') && !p.endsWith('.txt')
        && (p.startsWith('/assets/') || /\.(?:css|js|svg|png|ico|webp|jpe?g|gif|woff2?)$/i.test(p))) {
      const ah = new Headers(assetRes.headers);
      ah.set('Cache-Control', 'public, max-age=86400, must-revalidate');
      assetRes = new Response(assetRes.body, { status: 200, headers: ah });
    }
    // [v1.25] Explicit 404 fallback. With run_worker_first=true the Worker is the
    // last hop, so relying only on assets.not_found_handling is not enough: serve
    // /404.html ourselves for navigation requests that found no asset.
    if (assetRes.status === 404 && (req.headers.get('accept') || '').indexOf('text/html') >= 0) {
      const nf = await env.ASSETS.fetch(new Request(new URL('/404.html', u.origin)));
      if (nf.status === 200) {
        const h = new Headers(nf.headers); h.set('Cache-Control', 'no-store');
        h.set('X-Robots-Tag', 'noindex, nofollow');
        return new Response(nf.body, { status: 404, headers: h });
      }
    }
    return assetRes;
}
