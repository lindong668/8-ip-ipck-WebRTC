

function tcMin(t){var p=(t||'').split(':');return (parseInt(p[0],10)||0)*60+(parseInt(p[1],10)||0);}
function tcRun(){
  var a=tcMin(document.getElementById('tcIn').value);
  var b=tcMin(document.getElementById('tcOut').value);
  var brk=parseFloat(document.getElementById('tcBrk').value)||0;
  var days=parseFloat(document.getElementById('tcDays').value)||1;
  var rate=parseFloat(document.getElementById('tcRate').value)||0;
  var otThr=parseFloat(document.getElementById('tcOT').value)||8;
  var mul=parseFloat(document.getElementById('tcMul').value)||1.5;
  var perDay=b-a; if(perDay<0)perDay+=1440; /* Crosses midnight */
  perDay=Math.max(0,perDay-brk)/60;
  var reg=Math.min(perDay,otThr), ot=Math.max(0,perDay-otThr);
  var tReg=reg*days, tOt=ot*days;
  var gross=tReg*rate+tOt*rate*mul;
  document.getElementById('tcR').textContent=tReg.toFixed(2);
  document.getElementById('tcO').textContent=tOt.toFixed(2);
  document.getElementById('tcG').textContent='¥'+gross.toLocaleString('zh-CN',{minimumFractionDigits:2,maximumFractionDigits:2});
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('tcRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('tcRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('tcRun'&&typeof window['tcRun']==='function'){window['tcRun']();}
  }catch(e){console.warn(e);}
});

try{tcRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){tcRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
