

function fMoney(x){return '¥'+x.toLocaleString('zh-CN',{minimumFractionDigits:2,maximumFractionDigits:2});}
function tSet(v){document.getElementById('tPct').value=v;tRun();}
function tRun(){
  var b=parseFloat(document.getElementById('tBill').value)||0;
  var p=parseFloat(document.getElementById('tPct').value)||0;
  var n=parseInt(document.getElementById('tPpl').value,10)||1;
  if(n<1)n=1;
  var tip=b*p/100, tot=b+tip, per=tot/n;
  document.getElementById('tTip').textContent=fMoney(tip);
  document.getElementById('tTot').textContent=fMoney(tot);
  document.getElementById('tPer').textContent=fMoney(per);
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('tRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('tRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('tRun'&&typeof window['tRun']==='function'){window['tRun']();}
  }catch(e){console.warn(e);}
});

try{tRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){tSet(15);});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){tSet(18);});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){tSet(20);});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){tSet(0);});}
el=document.querySelector('[data-h01="4"]');if(el){el.addEventListener('click',function(e){tRun();});}
el=document.querySelector('[data-h01="5"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
