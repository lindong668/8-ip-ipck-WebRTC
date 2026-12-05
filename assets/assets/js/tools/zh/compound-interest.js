

function ciRun(){
  var P=parseFloat(document.getElementById('ciP').value)||0;
  var r=parseFloat(document.getElementById('ciR').value)/100||0;
  var y=parseFloat(document.getElementById('ciY').value)||0;
  var n=parseInt(document.getElementById('ciN').value,10)||12;
  var c=parseFloat(document.getElementById('ciC').value)||0;
  if(y<=0){document.getElementById('ciF').textContent='—';return;}
  var bal=P, contributed=P, rows=[];
  for(var yr=1;yr<=Math.round(y);yr++){
    for(var k=0;k<n;k++){
      bal=bal*(1+r/n);
      bal+=c*(12/n);
      contributed+=c*(12/n);
    }
    if(yr%Math.ceil(y/10)===0||yr===Math.round(y))rows.push({y:yr,bal:bal});
  }
  var interest=bal-contributed;
  document.getElementById('ciF').textContent=fMoney(bal);
  document.getElementById('ciC2').textContent=fMoney(contributed);
  document.getElementById('ciI').textContent=fMoney(interest);
  var h='<div class="panel"><div class="panel-t">逐年明细</div><table class="tbl"><thead><tr><th>年份</th><th>余额</th></tr></thead><tbody>';
  rows.forEach(function(x){h+='<tr><td>'+x.y+'</td><td>'+fMoney(x.bal)+'</td></tr>';});
  h+='</tbody></table><p class="note">每月追加投入按与余额相同的计息频率复利计算。</p></div>';
  document.getElementById('ciTbl').innerHTML=h;
}
function fMoney(x){return '¥'+x.toLocaleString('zh-CN',{minimumFractionDigits:2,maximumFractionDigits:2});}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('ciRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('ciRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('ciRun'&&typeof window['ciRun']==='function'){window['ciRun']();}
  }catch(e){console.warn(e);}
});

try{ciRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){ciRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){ciRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
