import fs from 'node:fs';
const R='C:/Users/Administrator/Desktop/8-ip-ipck-WebRTC/assets';
for(const f of fs.readdirSync(R+'/zh/lab')){
  const p = f==='index.html'? R+'/zh/lab/index.html': R+'/zh/lab/'+f+'/index.html';
  if(!fs.existsSync(p)) continue;
  const h=fs.readFileSync(p,'utf8');
  const m=h.match(/<h2[^>]*>[^<]*<\/h2>[\s\S]*?<\/section>/i);
  const t=h.replace(/<script[\s\S]*?<\/script>/g,' ').match(/<main[\s\S]*?<\/main>/i)[0].replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
  const idx=t.indexOf('批')>=0? Math.max(0,t.indexOf('批')-120):0;
  console.log('\n## '+p.replace(R,'')); console.log(t.slice(0,300));
}
