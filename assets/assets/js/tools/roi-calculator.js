

function roiM(){
  var m=document.getElementById('roiM').value;
  document.getElementById('roiA').style.display=m==='roi'?'':'none';
  document.getElementById('roiB').style.display=m==='be'?'':'none';
  roiRun();
}
function roiRun(){
  var m=document.getElementById('roiM').value;
  var o=document.getElementById('roiOut'),s=document.getElementById('roiSub');
  if(m==='roi'){
    var inv=parseFloat(document.getElementById('rInv').value)||0;
    var ret=parseFloat(document.getElementById('rRet').value)||0;
    if(inv===0){o.textContent='—';s.textContent='Investment cannot be zero.';return;}
    var roi=(ret-inv)/inv*100;
    o.textContent=(roi>=0?'+':'')+roi.toFixed(2)+'%';
    s.textContent=(ret>=inv?'Gain ':'Loss ')+fMoney(Math.abs(ret-inv));
  }else{
    var fix=parseFloat(document.getElementById('rFix').value)||0;
    var pr=parseFloat(document.getElementById('rPrice').value)||0;
    var vc=parseFloat(document.getElementById('rVar').value)||0;
    var cm=pr-vc;
    if(cm<=0){o.textContent='—';s.textContent='Unit price must exceed variable cost, otherwise every sale loses money.';return;}
    var u=fix/cm;
    o.textContent=Math.ceil(u)+' units';
    s.textContent='Contribution margin '+fMoney(cm)+' per unit · break-even revenue '+fMoney(Math.ceil(u)*pr);
  }
}
function fMoney(x){return '$'+x.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('roiM'==='grInit'){grAdd();grAdd();grAdd();}
    else if('roiM'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('roiM'&&typeof window['roiM']==='function'){window['roiM']();}
  }catch(e){console.warn(e);}
});

try{roiRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){roiM();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){roiRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
