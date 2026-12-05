

function clRun(){
  var s=document.getElementById('clS').value;
  var a=parseFloat(document.getElementById('clA').value)||0;
  var h=parseFloat(document.getElementById('clH').value)||0;
  var w=parseFloat(document.getElementById('clW').value)||0;
  var act=parseFloat(document.getElementById('clAct').value)||1.2;
  if(!(a>0)||!(h>0)||!(w>0))return;
  var bmr=10*w+6.25*h-5*a+(s==='m'?5:-161);
  var tdee=bmr*act;
  function k(n){return Math.round(n).toLocaleString('en-US')+' kcal';}
  document.getElementById('clB').textContent=k(bmr);
  document.getElementById('clT').textContent=k(tdee);
  document.getElementById('clL').textContent=k(tdee-500);
  document.getElementById('clG').textContent=k(tdee+500);
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('clRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('clRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('clRun'&&typeof window['clRun']==='function'){window['clRun']();}
  }catch(e){console.warn(e);}
});

try{clRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){clRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('change',function(e){clRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){clRun();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
