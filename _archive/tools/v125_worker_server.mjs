import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const ROOT=path.resolve(__dirname,'..','assets');
const MIME={'.html':'text/html; charset=utf-8','.svg':'image/svg+xml','.json':'application/json','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.png':'image/png','.csv':'text/csv; charset=utf-8','.txt':'text/plain; charset=utf-8'};
function readFile(u){let f=path.join(ROOT,decodeURIComponent(u.pathname));if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');if(!fs.existsSync(f))return null;return {b:fs.readFileSync(f),f};}
const ASSETS={fetch:async(req)=>{
  const u=new URL(req.url); const r=readFile(u);
  if(r) return new Response(r.b,{status:200,headers:{'Content-Type':MIME[path.extname(r.f)]||'application/octet-stream','Cache-Control':'public, max-age=3600'}});
  // emulate CF assets not_found_handling="404-page": serve /404.html with status 404
  const nf=readFile(new URL('/404.html',u.origin));
  if(nf) return new Response(nf.b,{status:404,headers:{'Content-Type':'text/html; charset=utf-8'}});
  return new Response('Not found',{status:404});
}};
const env={ASSETS,...ASSETS,SITE_NAME:'Doviren',DEFAULT_LANG:'en',APP_VERSION:'hub-v1',PUBLIC_MODE:'true'};
const {default:W}=await import('file://'+(process.env.HUB_WORKER||'/tmp/hub_worker.mjs')+'?v='+Date.now());
http.createServer(async(req,res)=>{
  try{
    const r=await W.fetch(new Request('https://hub.piccalc.com'+req.url,{method:req.method,headers:req.headers}),env,{});
    const b=Buffer.from(await r.arrayBuffer());
    res.writeHead(r.status,Object.fromEntries(r.headers));res.end(b);
  }catch(e){res.writeHead(500);res.end(String(e));}
}).listen(8901,'127.0.0.1',()=>console.log('server on 8901'));
