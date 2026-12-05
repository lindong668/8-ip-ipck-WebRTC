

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
    if(inv===0){o.textContent='—';s.textContent='投资额不能为零。';return;}
    var roi=(ret-inv)/inv*100;
    o.textContent=(roi>=0?'+':'')+roi.toFixed(2)+'%';
    s.textContent=(ret>=inv?'收益 ':'亏损 ')+fMoney(Math.abs(ret-inv));
  }else{
    var fix=parseFloat(document.getElementById('rFix').value)||0;
    var pr=parseFloat(document.getElementById('rPrice').value)||0;
    var vc=parseFloat(document.getElementById('rVar').value)||0;
    var cm=pr-vc;
    if(cm<=0){o.textContent='—';s.textContent='单价必须高于单位变动成本，否则每卖一笔都亏钱。';return;}
    var u=fix/cm;
    o.textContent=Math.ceil(u)+' 件';
    s.textContent='边际贡献 '+fMoney(cm)+' 每件 · 盈亏平衡收入 '+fMoney(Math.ceil(u)*pr);
  }
}
function fMoney(x){return '¥'+x.toLocaleString('zh-CN',{minimumFractionDigits:2,maximumFractionDigits:2});}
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
