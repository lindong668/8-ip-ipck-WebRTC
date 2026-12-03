// v1.24 real-browser check. Static pages only; Worker-rendered pages are unchanged this round.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const VER = path.join(ROOT, '_VERIFY');
const SM = path.join(ROOT, 'assets', 'sitemap.xml');
const BASE = 'http://127.0.0.1:8899';
const DYNAMIC = new Set(['/dns/','/zh/dns/','/network/','/network/ip/','/network/webrtc/',
  '/zh/network/','/zh/network/ip/','/zh/network/webrtc/']);

const xml = fs.readFileSync(SM, 'utf8');
const locs = [...xml.matchAll(/<loc>https:\/\/hub\.piccalc\.com(\/[^<]*)<\/loc>/g)].map(m => m[1]);

const rows = [];
let pass = 0, fail = 0;

async function checkOne(pool, loc, vp) {
  const page = await pool.newPage();
  const errs = [];
  page.on('pageerror', e => errs.push(String(e).slice(0, 120)));
  const label = vp.width === 375 ? 'mobile' : 'desktop';
  let status = 0;
  try {
    const r = await page.goto(BASE + loc, { waitUntil: 'load', timeout: 15000 });
    status = r ? r.status() : 0;
    const data = await page.evaluate(() => {
      const q = s => document.querySelector(s);
      const h1 = document.querySelectorAll('h1');
      const foot = q('.hubfoot');
      const ans = q('.lab-answer');
      const h1x = h1.length ? Math.round(h1[0].getBoundingClientRect().left) : -1;
      const ansx = ans ? Math.round(ans.getBoundingClientRect().left) : -1;
      const sc = q('.lab-scroll');
      const td = q('.labtable td');

      // v1.24: catch text that is technically present but invisible because its
      // foreground and effective background are nearly the same colour.
      const parse = c => { const m = String(c).match(/[0-9.]+/g); return m ? m.slice(0,3).map(Number) : [255,255,255]; };
      const lum = c => { const v = parse(c).map(x => { x/=255; return x<=0.03928 ? x/12.92 : Math.pow((x+0.055)/1.055,2.4); }); return .2126*v[0]+.7152*v[1]+.0722*v[2]; };
      const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05); };
      const effBg = el => { let e=el; while(e && e.nodeType===1){ const s=getComputedStyle(e);
        if (s.backgroundImage && s.backgroundImage.indexOf('gradient')>=0) return 'GRADIENT';
        const b=s.backgroundColor;
        if (b && b!=='rgba(0, 0, 0, 0)' && b!=='transparent') return b;
        e=e.parentElement; } return 'rgb(255, 255, 255)'; };
      const invisible = [];
      for (const el of document.querySelectorAll('main *, footer *, .heromark *')) {
        if (el.closest('script,style,svg,noscript')) continue;
        if (!Array.from(el.childNodes).some(n => n.nodeType===3 && n.textContent.trim().length>1)) continue;
        const s = getComputedStyle(el);
        if (s.display==='none' || s.visibility==='hidden' || parseFloat(s.opacity)===0) continue;
        if (parseFloat(s.fontSize) < 10) continue;
        const bg = effBg(el); if (bg==='GRADIENT') continue;
        const cr = ratio(s.color, bg);
        if (cr < 2.2) invisible.push({tag:el.tagName.toLowerCase(), cls:String(el.className||'').slice(0,36),
          fg:s.color, bg, cr:+cr.toFixed(2), text:el.textContent.trim().slice(0,36)});
      }
      const pc = q('pre.labcode code');
      let codeContrast = null;
      if (pc) { const s=getComputedStyle(pc), b=effBg(pc); codeContrast = b==='GRADIENT' ? null : +ratio(s.color,b).toFixed(2); }
      return {
        title: document.title || '',
        h1: h1.length,
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        footJustify: foot ? getComputedStyle(foot).justifyContent : '',
        footText: foot ? getComputedStyle(foot).textAlign : '',
        alignDiff: (ansx >= 0 && h1x >= 0) ? Math.abs(h1x - ansx) : 0,
        scrollable: sc ? (sc.scrollWidth > sc.clientWidth + 4) : null,
        tdHeight: td ? Math.round(td.getBoundingClientRect().height) : null,
        hero: !!q('.heromark'),
        cards: document.querySelectorAll('.hubcard').length,
        feat: document.querySelectorAll('.featgrid a').length,
        navCount: document.querySelectorAll('.hubnav a').length,
        labHref: (document.querySelector('.hubnav a[href="/lab/"]') ||
                  document.querySelector('.hubnav a[href="/zh/lab/"]')) ? 1 : 0,
        invisible, codeContrast,
      };
    });
    if (DYNAMIC.has(loc)) {
      rows.push([loc, label, status, data.title.slice(0,60), data.h1, data.overflow,
        errs.length, data.alignDiff, '', '', '', 'SKIP(worker-rendered)']);
      return null;
    }
    const isLab = loc.includes('/lab/');
    const isHome = loc === '/' || loc === '/zh/';
    const checks = [
      ['status200', status === 200],
      ['title', data.title.length > 8],
      ['h1', data.h1 >= 1],
      ['noOverflow', data.overflow <= 1],
      ['jsErrors', errs.length === 0],
      ['footerCenter', !data.footJustify || (data.footJustify === 'center' && data.footText === 'center')],
    ];
    if (isLab) checks.push(['labAlign', data.alignDiff <= 1]);
    if (isLab && vp.width === 375) checks.push(['tableNoVertical', data.tdHeight === null || data.tdHeight < 70]);
    if (isHome) checks.push(['hero', data.hero], ['cards4', data.cards === 4], ['featured3', data.feat === 3]);
    // v1.25: every static page carries the 5th nav item pointing at the measurement lab.
    checks.push(['nav5', data.navCount === 5], ['labLink', data.labHref === 1]);
    // lab pages and the two homepages must have zero invisible text; historical
    // pages are scanned and recorded but not counted as this round's failures.
    if (isLab || isHome) checks.push(['textVisible', data.invisible.length === 0]);
    if (data.codeContrast !== null) checks.push(['codeReadable', data.codeContrast >= 4.5]);
    const bad = checks.filter(c => !c[1]).map(c => c[0]);
    if (bad.length) fail++; else pass++;
    rows.push([loc, label, status, data.title.slice(0, 60), data.h1, data.overflow,
      errs.length, data.alignDiff, data.scrollable === null ? '' : data.scrollable,
      data.tdHeight === null ? '' : data.tdHeight,
      data.invisible.length ? JSON.stringify(data.invisible.slice(0,2)) : '', bad.join('|') || 'PASS']);
    return { loc, label, data, bad };
  } catch (e) {
    fail++;
    rows.push([loc, label, status, '', 0, '', errs.length, '', '', '', '', 'EXCEPTION ' + String(e).slice(0, 80)]);
    return null;
  } finally {
    await page.close();
  }
}

(async () => {
  const browser = await chromium.launch({ headless: true, executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const contexts = {};
  for (const vp of [{width:1280,height:800},{width:375,height:812}]) {
    contexts[vp.width] = await browser.newContext({ viewport: vp, deviceScaleFactor: 1 });
  }
  const vps = [{ width: 1280, height: 800 }, { width: 375, height: 812 }];
  const jobs = [];
  for (const vp of vps) for (const loc of locs) jobs.push([loc, vp]);
  const POOL = 5;
  let i = 0; const results = {};
  await Promise.all(Array.from({ length: POOL }, async () => {
    while (i < jobs.length) {
      const [loc, vp] = jobs[i++];
      const r = await checkOne(contexts[vp.width], loc, vp);
      if (r) results[loc + '|' + vp.width] = r;
    }
  }));
  await browser.close();

  fs.writeFileSync(path.join(VER, 'v124_点测明细.csv'),
    'url,viewport,status,title,h1,overflow,jsErrors,alignDiff,scrollable,tdHeight,invisible,result\n'
    + rows.map(r => r.map(x => '"' + String(x).replace(/"/g, '""') + '"').join(',')).join('\n') + '\n');
  const skipped = rows.filter(r => String(r[11]).startsWith('SKIP')).length;
  const summary = { urls: locs.length, checks: rows.length, checked: pass + fail, pass, fail, skipped,
                    failed: rows.filter(r => r[11] !== 'PASS' && !String(r[11]).startsWith('SKIP')).map(r => [r[0], r[1], r[11]]),
                    invisibleOnHistorical: rows.filter(r => r[10] && !String(r[11]).startsWith('SKIP')).length };
  fs.writeFileSync(path.join(VER, 'v124_点测结果.json'), JSON.stringify(summary, null, 2));
  console.log(JSON.stringify(summary, null, 2));

  // screenshots
  const b2 = await chromium.launch({ headless: true, executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const shots = [
    ['/', 1280, 800, 'v124_首页_EN_桌面.png'],
    ['/zh/', 375, 812, 'v124_首页_ZH_手机.png'],
    ['/lab/', 1280, 800, 'v124_实验室_EN_桌面.png'],
    ['/lab/public-resolvers/', 1280, 900, 'v124_解析器表_EN_桌面.png'],
    ['/zh/lab/ttl-cache/', 375, 812, 'v124_TTL表_ZH_手机.png'],
    ['/lab/type-mismatch/', 375, 812, 'v124_异常行_EN_手机.png'],
    ['/zh/lab/type-mismatch/', 1280, 800, 'v124_代码块修复_ZH_桌面.png', 'pre.labcode'],
  ];
  for (const [loc, w, h, name, sel] of shots) {
    const p = await b2.newPage({ viewport: { width: w, height: h } });
    await p.goto(BASE + loc, { waitUntil: 'networkidle', timeout: 20000 });
    if (sel) { await p.locator(sel).scrollIntoViewIfNeeded(); await p.waitForTimeout(150); }
    await p.screenshot({ path: path.join(VER, name), fullPage: false });
    await p.close();
    console.log('shot', name);
  }
  await b2.close();
})();
