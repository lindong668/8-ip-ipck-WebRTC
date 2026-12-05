

function dcRun(){
  var p=parseFloat(document.getElementById('dcP').value)||0;
  var d1=parseFloat(document.getElementById('dc1').value)||0;
  var d2=parseFloat(document.getElementById('dc2').value)||0;
  var tx=parseFloat(document.getElementById('dcTax').value)||0;
  var sale=p*(1-d1/100)*(1-d2/100);
  var save=p-sale;
  var tot=sale*(1+tx/100);
  document.getElementById('dcS').textContent=fMoney(save);
  document.getElementById('dcSp').textContent=fMoney(sale);
  document.getElementById('dcTot').textContent=fMoney(tot);
  if(d1&&d2){
    var eff=(1-(1-d1/100)*(1-d2/100))*100;
    document.getElementById('dcMsg').innerHTML='<p class="note">'+d1+'% then '+d2+'% is <b>'+eff.toFixed(1)+'%</b> off in total — not '+(d1+d2)+'%. Successive discounts multiply, they do not add.</p>';
  }else{document.getElementById('dcMsg').innerHTML='';}
}
function fMoney(x){return '$'+x.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('dcRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('dcRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('dcRun'&&typeof window['dcRun']==='function'){window['dcRun']();}
  }catch(e){console.warn(e);}
});

try{dcRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){dcRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
