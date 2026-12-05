

function pMode(){
  var m=document.getElementById('pMode').value;
  var l1=document.getElementById('pL1'),l2=document.getElementById('pL2');
  if(m==='1'){l1.textContent='X (%)';l2.textContent='Y';}
  else if(m==='2'){l1.textContent='X';l2.textContent='Y';}
  else {l1.textContent='From (A)';l2.textContent='To (B)';}
  pRun();
}
function pRun(){
  var m=document.getElementById('pMode').value;
  var a=parseFloat(document.getElementById('pA').value);
  var b=parseFloat(document.getElementById('pB').value);
  var o=document.getElementById('pOut'),s=document.getElementById('pSub');
  if(isNaN(a)||isNaN(b)){o.textContent='—';s.textContent='';return;}
  if(m==='1'){var r=a/100*b;o.textContent=r;s.textContent=a+'% of '+b+' = '+r;}
  else if(m==='2'){
    if(b===0){o.textContent='—';s.textContent='Y cannot be zero.';return;}
    var p=a/b*100;o.textContent=p.toFixed(4).replace(/\.?0+$/,'')+'%';s.textContent=a+' out of '+b;
  } else {
    if(a===0){o.textContent='—';s.textContent='Start value cannot be zero.';return;}
    var c=(b-a)/a*100;
    o.textContent=(c>=0?'+':'')+c.toFixed(2)+'%';
    s.textContent=c>=0?'increase':'decrease';
  }
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('pMode'==='grInit'){grAdd();grAdd();grAdd();}
    else if('pMode'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('pMode'&&typeof window['pMode']==='function'){window['pMode']();}
  }catch(e){console.warn(e);}
});

try{pRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){pMode();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){pRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
