

function jwB64(s){
  s=s.replace(/-/g,'+').replace(/_/g,'/');
  while(s.length%4)s+='=';
  return decodeURIComponent(escape(atob(s)));
}
function jwPretty(o){
  try{return JSON.stringify(JSON.parse(o),null,2);}catch(e){return o;}
}
function jwRun(){
  var v=document.getElementById('jwIn').value.trim();
  var box=document.getElementById('jwOut');
  var p=v.split('.');
  if(p.length<2){box.innerHTML='<div class="err-t">That does not look like a JWT — expected three parts separated by dots.</div>';return;}
  var h='';
  function blk(title,raw){
    var s='<div style="margin-bottom:16px"><div style="font-size:12px;font-weight:800;color:var(--muted);margin-bottom:5px">'+title+'</div>';
    try{
      s+='<pre style="font-family:var(--mono);font-size:12.5px;background:var(--card-2);padding:11px;border-radius:var(--r-sm);border:1px solid var(--border-soft);overflow:auto;white-space:pre-wrap;word-break:break-all">'
        +jwPretty(jwB64(raw)).replace(/</g,'&lt;')+'</pre>';
    }catch(e){
      s+='<div class="err-t">Could not decode this part: '+e.message+'</div>';
    }
    return s+'</div>';
  }
  h+=blk('Header',p[0]);
  h+=blk('Payload',p[1]);
  if(p[2])h+='<div><div style="font-size:12px;font-weight:800;color:var(--muted);margin-bottom:5px">Signature</div><div style="font-family:var(--mono);font-size:12px;background:var(--card-2);padding:11px;border-radius:var(--r-sm);border:1px solid var(--border-soft);word-break:break-all">'+p[2]+'</div><p class="note">Not verified — decoding reads the signature, it does not check it.</p></div>';
  box.innerHTML='<div class="panel">'+h+'</div>';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if(''==='grInit'){grAdd();grAdd();grAdd();}
    else if(''==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if(''&&typeof window['']==='function'){window['']();}
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){jwRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){var t=document.getElementById(e.currentTarget.dataset.target);utilixoCopy((t&&(t.innerText||t.value))||'',e.currentTarget);});}
})();
