const { chromium } = require('playwright');
const BASE='http://127.0.0.1:8901';
(async()=>{
 const b=await chromium.launch({headless:true,executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const out=[]; const log=(n,v)=>{out.push([n,v]);};
 const errs=[];
 // 1) 404 EN
 let p=await b.newPage({viewport:{width:1280,height:800}});
 let r=await p.goto(BASE+'/zz-404-xxxxx',{waitUntil:'load'});
 log('404_en_status',r.status()); log('404_en_has_html',await p.locator('#en404 h1').textContent());
 log('404_en_body_bytes',(await p.content()).length);
 await p.close();
 // 2) 404 ZH
 p=await b.newPage({viewport:{width:1280,height:800}});
 r=await p.goto(BASE+'/zh/zzz-404',{waitUntil:'load'});
 await p.waitForTimeout(150);
 log('404_zh_status',r.status()); log('404_zh_visible',await p.locator('#zh404').isVisible());
 log('404_zh_title',await p.title()); await p.close();
 // 3) network/ip desktop + click
 p=await b.newPage({viewport:{width:1280,height:800}});
 p.on('pageerror',e=>errs.push('network:'+String(e).slice(0,120)));
 r=await p.goto(BASE+'/network/ip/',{waitUntil:'load'});
 log('network_status',r.status()); log('network_html_bytes',(await p.content()).length);
 log('network_nav_count',await p.locator('.hubnav a').count());
 log('network_has_lab_link',await p.locator('.hubnav a[href="/lab/"]').count());
 log('network_flags_inline',(await p.content()).indexOf('IPCK_FLAGS')>=0 ? 1 : 0);
 const btn=p.locator('button').filter({hasText:/开始检测|Start|Run|检测/}).first();
 if(await btn.count()){await btn.click();await p.waitForTimeout(3500);}
 const imgs=await p.evaluate(()=>Array.from(document.querySelectorAll('img[src^="/flags/"]')).map(i=>({src:i.getAttribute('src'),w:i.naturalWidth})));
 log('network_flag_imgs',JSON.stringify(imgs));
 log('network_flag_all_loaded',imgs.length?imgs.every(x=>x.w>0):'no-flags-in-this-run');
 const flagLoad=await p.evaluate(()=>new Promise(r=>{const i=document.createElement('img');i.src='/flags/us.svg';i.onload=()=>r(i.naturalWidth);i.onerror=()=>r(-1);document.body.appendChild(i);}));
 log('network_flag_asset_load',flagLoad);
 log('network_js_errors',errs.length);
 await p.close();
 // 4) dns page
 errs.length=0;
 p=await b.newPage({viewport:{width:1280,height:800}});
 p.on('pageerror',e=>errs.push('dns:'+String(e).slice(0,120)));
 r=await p.goto(BASE+'/dns/',{waitUntil:'load'});
 log('dns_status',r.status());
 log('dns_lab_block',await p.getByText('We measured this — see the raw data').count());
 log('dns_lab_links',await p.locator('a[href^="/lab/"]').count());
 log('dns_nav_count',await p.locator('.hubnav a').count());
 const inp=p.locator('input[type="text"], input:not([type])').first();
 if(await inp.count()){await inp.fill('example.com');}
 const qbtn=p.locator('button').filter({hasText:/查询|Lookup|Query|Search/}).first();
 if(await qbtn.count()){await qbtn.click();await p.waitForTimeout(2500);}
 log('dns_js_errors',errs.length);
 await p.close();
 // 4b) DNS API geo.flag path
 p=await b.newPage(); r=await p.goto(BASE+'/api/dns?name=example.com&type=A',{waitUntil:'load'});
 let j=null; try{j=JSON.parse(await p.textContent('body'));}catch(e){}
 log('api_dns_status',r.status()); log('api_dns_geo_flag',j&&j.geo?j.geo.flag:'no-geo');
 await p.close();
 // 5) 375 overflow across key pages
 const ctx=await b.newContext({viewport:{width:375,height:812}});
 for(const loc of ['/','/network/ip/','/dns/','/zh/','/zh/lab/','/zh/lab/ttl-cache/','/lab/type-mismatch/']){
   const pg=await ctx.newPage(); await pg.goto(BASE+loc,{waitUntil:'load'});
   const d=await pg.evaluate(()=>({sw:document.documentElement.scrollWidth,w:window.innerWidth,
     nav:document.querySelectorAll('.hubnav a').length,
     codeCs:(()=>{const c=document.querySelector('pre.labcode code');if(!c)return null;const s=getComputedStyle(c);return {fg:s.color,bg:s.backgroundColor,preBg:getComputedStyle(c.parentElement).backgroundColor};})()}));
   log('375_'+loc, JSON.stringify(d)); await pg.close();
 }
 await ctx.close();
 // 6) code block contrast
 p=await b.newPage({viewport:{width:1280,height:800}});
 await p.goto(BASE+'/zh/lab/type-mismatch/',{waitUntil:'load'});
 const cr=await p.evaluate(()=>{const c=document.querySelector('pre.labcode code');const s=getComputedStyle(c),ps=getComputedStyle(c.parentElement);
  const lum=x=>{const v=x.match(/[0-9.]+/g).slice(0,3).map(Number).map(n=>{n/=255;return n<=.03928?n/12.92:Math.pow((n+.055)/1.055,2.4)});return .2126*v[0]+.7152*v[1]+.0722*v[2]};
  const l1=lum(s.color),l2=lum(ps.backgroundColor);return +((Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05)).toFixed(2);});
 log('code_contrast',cr); await p.close();
 await b.close();
 for(const [k,v] of out) console.log(k+' = '+v);
})();
