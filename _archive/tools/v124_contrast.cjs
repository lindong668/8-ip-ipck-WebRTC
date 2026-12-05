const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const sm = fs.readFileSync(require('path').join(__dirname,'..','assets','sitemap.xml'),'utf8');
  const locs = [...sm.matchAll(/<loc>https:\/\/hub\.piccalc\.com(\/[^<]*)<\/loc>/g)].map(m=>m[1]);
  const b = await chromium.launch({headless:true, executablePath:'/usr/bin/google-chrome', args:['--no-sandbox']});
  const ctx = await b.newContext({viewport:{width:1280,height:800}});
  const out=[];
  for (const loc of locs) {
    const p = await ctx.newPage();
    await p.goto('http://127.0.0.1:8899'+loc,{waitUntil:'load'});
    const r = await p.evaluate(() => {
      const c = document.querySelector('pre.labcode code'); if(!c) return null;
      const s=getComputedStyle(c), ps=getComputedStyle(c.parentElement);
      const parse=x=>String(x).match(/[0-9.]+/g).slice(0,3).map(Number);
      const lum=x=>{const v=parse(x).map(n=>{n/=255;return n<=.03928?n/12.92:Math.pow((n+.055)/1.055,2.4)});return .2126*v[0]+.7152*v[1]+.0722*v[2]};
      const ratio=(a,b)=>{const l1=lum(a),l2=lum(b);return (Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05)};
      return {fg:s.color, ownBg:s.backgroundColor, preBg:ps.backgroundColor,
              contrast:+ratio(s.color,ps.backgroundColor).toFixed(2),
              chars:c.textContent.trim().length, fontSize:s.fontSize};
    });
    if(r) out.push({loc,...r});
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out,null,2));
  console.log('pages with code:',out.length,'min contrast:',Math.min(...out.map(x=>x.contrast)));
})();
