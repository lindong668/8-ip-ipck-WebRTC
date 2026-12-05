

function wCount(){
  var t=document.getElementById('wIn').value;
  var words=t.trim()?t.trim().split(/\s+/).length:0;
  var chars=t.length;
  var nos=t.replace(/\s/g,'').length;
  var sents=(t.match(/[.!?]+(?:\s|$)/g)||[]).length;
  if(t.trim()&&sents===0)sents=1;
  var paras=(t.split(/\n\s*\n/).filter(function(x){return x.trim();}).length)||(t.trim()?1:0);
  var mins=words/200;
  var rt=mins<1?'不足 1 分钟':Math.round(mins)+' 分钟';
  document.getElementById('wW').textContent=words;
  document.getElementById('wC').textContent=chars;
  document.getElementById('wNs').textContent=nos;
  document.getElementById('wS').textContent=sents;
  document.getElementById('wP').textContent=paras;
  document.getElementById('wR').textContent=rt;
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('wCount'==='grInit'){grAdd();grAdd();grAdd();}
    else if('wCount'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('wCount'&&typeof window['wCount']==='function'){window['wCount']();}
  }catch(e){console.warn(e);}
});

try{wCount();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){wCount();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
