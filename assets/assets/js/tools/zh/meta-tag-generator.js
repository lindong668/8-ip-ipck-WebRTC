

function mtEsc(s){return String(s||'').replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function mtRun(){
  var t=document.getElementById('mtT').value,d=document.getElementById('mtD').value;
  var u=document.getElementById('mtU').value,i=document.getElementById('mtI').value;
  var s=document.getElementById('mtS').value,tw=document.getElementById('mtTw').value;
  var th=document.getElementById('mtTh').value;
  var l=[];
  l.push('<title>'+mtEsc(t)+'</title>');
  l.push('');
  if(u)l.push('<link '+'rel="canonical" href="'+mtEsc(u)+'">');
  l.push('<meta name="theme-color" content="'+th+'">');
  l.push('');
  l.push('<!-- Open Graph -->');
  l.push('<meta property="og:type" content="website">');
  l.push('');
  l.push('<meta property="og:title" content="Meta 标签生成器 — 免费在线工具 | Doviren">');
  l.push('');
  if(s)l.push('<meta property="og:site_name" content="'+mtEsc(s)+'">');
  if(u)l.push('<meta '+'property="og:url" content="'+mtEsc(u)+'">');
  if(i){l.push('');l.push('<meta property="og:image:width" content="1200">');l.push('<meta property="og:image:height" content="630">');}
  l.push('');
  l.push('<!-- Twitter -->');
  l.push('<meta name="twitter:card" content="summary_large_image">');
  l.push('<meta '+'name="twitter:title" content="Meta 标签生成器 — 免费在线工具 | Doviren">');
  l.push('');
  if(i)l.push('');
  if(tw)l.push('<meta name="twitter:site" content="'+mtEsc(tw)+'">');
  var out=l.join('\n');
  document.getElementById('mtOut').value=out;
  var warn=[];
  if(t.length>60)warn.push('标题长度 '+t.length+' 个字符 —— 搜索结果通常在 60 字左右截断。');
  if(d.length>160)warn.push('描述长度 '+d.length+' 个字符 —— 建议不超过 155。');
  document.getElementById('mtMsg').innerHTML=warn.length?'<div class="err-t">'+warn.join(' ')+'</div>':'<div class="ok-t">长度合适。</div>';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('mtRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('mtRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('mtRun'&&typeof window['mtRun']==='function'){window['mtRun']();}
  }catch(e){console.warn(e);}
});

try{mtRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){mtRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
})();
