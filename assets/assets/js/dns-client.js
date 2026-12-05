var I = JSON.parse(document.getElementById('dns-i18n').textContent), busy = false, seq = 0;
var $ = function(id){ return document.getElementById(id); };
function flagImg(iso, src){ if(!src) return ''; return '<img class="flag" alt="' + iso + '" width="20" height="15" src="' + src + '">'; }
function countryName(iso){ try { return new Intl.DisplayNames([document.documentElement.lang || 'en'], {type:'region'}).of(iso) || iso; } catch(e){ return iso; } }
function statusText(kind, n, t){ if(kind==='found') return I.statusFound.replace('{n}', n); if(kind==='nodata') return I.statusNodata.replace('{type}', t || curType()); return I.statusFail; }
function curType(){ var s=$('type').value; if(s==='CUSTOM'){ var c=$('custom').value.trim(); return c || 'CUSTOM'; } return s; }
function typeParam(){ var s=$('type').value; if(s==='CUSTOM'){ var c=$('custom').value.trim(); if(!c) return null; return c.toUpperCase(); } return s; }
function setBusy(b){ busy=b; var btn=$('go'); btn.disabled=b; btn.textContent=b?I.btnBusy:I.btn; }
function badge(kind, n, t){ var cls = kind==='found'?'ok':'muted'; return '<span class="badge '+cls+'">'+esc(statusText(kind,n,t))+'</span>'; }
function esc(s){ var d=document.createElement('div'); d.textContent=String(s==null?'':s); return d.innerHTML; }
function renderBlock(title, data){
  var h='<section class="rblock"><h3>'+esc(title)+'</h3>';
  if(data.upstreamFailed){ h += '<div class="state">'+badge('fail',0,data.type)+'</div></section>'; return h; }
  var rs=data.records||[];
  h += '<div class="state">'+badge(rs.length?'found':'nodata', rs.length, data.type)+'</div>';
  if(!rs.length){ h += '<p class="hint">'+esc(I.nodataHint)+'</p>'; }
  else { h += '<div class="reclist">';
    for(var i=0;i<rs.length;i++){ var r=rs[i];
      h += '<div class="rec"><div class="recval">'+esc(r.value)+'</div><div class="recmeta">';
      h += '<span class="tag">'+esc(r.type)+'</span>';
      if(r.ttl) h += '<span class="tag">'+esc(I.ttl)+' '+esc(r.ttl)+'</span>';
      if(r.geo){ h += '<span class="geo">'+flagImg(r.geo.iso,r.geo.flag)+' '+esc(countryName(r.geo.iso));
        if(r.geo.org) h += ' · '+esc(r.geo.org); if(r.geo.asn) h += ' · AS'+esc(r.geo.asn); h += '</span>'; }
      h += '<button class="copy" data-v="'+esc(r.value)+'">'+esc(I.copy)+'</button>';
      h += '</div></div>'; }
    h += '</div>'; }
  h += '</section>'; return h; }
async function run(list, titles){
  if(busy) return; var name=clean($('name').value); var tp=typeParam();
  if(!name || !/^(?=.{1,253}$)(?!-)[a-zA-Z0-9_-]+(?:\.(?!-)[a-zA-Z0-9_-]+)*\.?$/.test(name)){ $('out').innerHTML='<div class="err">'+esc(I.errInvalid)+'</div>'; return; }
  if(!tp){ $('out').innerHTML='<div class="err">'+esc(I.errType)+'</div>'; return; }
  setBusy(true); var my=++seq; $('out').innerHTML='<div class="loading"><span class="spin"></span>'+esc(I.btnBusy)+'</div>';
  try { var all=[];
    for(var i=0;i<list.length;i++){ var q=list[i];
      var url='/api/dns?name='+encodeURIComponent(q.name)+'&type='+encodeURIComponent(q.type);
      var d=await fetch(url).then(function(r){return r.json();}).catch(function(){return {ok:true,upstreamFailed:true};});
      all.push({title:titles[i], data:d}); }
    if(my!==seq) return;
    var h=''; for(var j=0;j<all.length;j++){ if(all[j].data.records && all[j].data.records.length) h+=renderBlock(all[j].title,all[j].data); }
    for(var k=0;k<all.length;k++){ if(!all[k].data.records || !all[k].data.records.length) h+=renderBlock(all[k].title,all[k].data); }
    $('out').innerHTML=h || '<div class="state"><span class="badge muted">'+esc(I.statusFail)+'</span></div>';
    var cs=$('out').querySelectorAll('.copy'); for(var z=0;z<cs.length;z++){ cs[z].addEventListener('click',function(ev){
      var b=ev.currentTarget, v=b.getAttribute('data-v');
      navigator.clipboard.writeText(v).then(function(){ b.textContent=I.copied; setTimeout(function(){b.textContent=I.copy;},1600); },function(){}); }); }
  } finally { if(my===seq) setBusy(false); }
}
function clean(s){ var v=String(s==null?'':s).trim().toLowerCase(); while(v.charAt(v.length-1)==='.') v=v.slice(0,-1); return v; }
document.addEventListener('DOMContentLoaded',function(){
  $('f').addEventListener('submit',function(e){ e.preventDefault(); run([{name:$('name').value,type:curType()}],[curType()]); });
  $('common').addEventListener('click',function(){ var n=$('name').value, a=[],t=[];
    for(var i=0;i<I.commonTypes.length;i++){ a.push({name:n,type:I.commonTypes[i]}); t.push(I.commonTypes[i]); } run(a,t); });
  $('verify').addEventListener('click',function(){ var base=clean($('name').value); if(!base) return; var a=[],t=[];
    for(var i=0;i<I.verifyNames.length;i++){ var nm=I.verifyNames[i]+'.'+base; a.push({name:nm,type:'TXT'}); t.push(nm+' · TXT'); } run(a,t); });
  $('type').addEventListener('change',function(){ $('custom').hidden = this.value!=='CUSTOM'; });
  var nm=$('name'), cl=$('clearName');
  function syncClear(){ if(cl) cl.hidden = !nm.value; }
  if(cl && nm){
    cl.addEventListener('click',function(e){ e.preventDefault(); e.stopPropagation(); nm.value=''; syncClear(); nm.focus(); });
    nm.addEventListener('input',syncClear); nm.addEventListener('change',syncClear);
    syncClear();
  }
});