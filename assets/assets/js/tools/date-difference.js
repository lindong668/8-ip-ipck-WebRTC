

(function(){var d=new Date();var b=document.getElementById('ddB');if(b)b.value=d.toISOString().slice(0,10);})();
function ddRun(){
  var a=document.getElementById('ddA').value,b=document.getElementById('ddB').value;
  if(!a||!b){return;}
  var da=new Date(a+'T00:00:00'),db=new Date(b+'T00:00:00');
  var inc=document.getElementById('ddInc').checked;
  var ms=db-da;
  var days=Math.floor(ms/86400000);
  var dur=days<0?-days:days;
  if(inc)dur+=1;
  document.getElementById('ddD').textContent=dur;
  document.getElementById('ddW').textContent=(dur/7).toFixed(1);
  var mo=(db.getFullYear()-da.getFullYear())*12+(db.getMonth()-da.getMonth());
  if(db.getDate()<da.getDate())mo--;
  document.getElementById('ddM').textContent=Math.abs(mo);
  document.getElementById('ddY').textContent=(dur/365.25).toFixed(2);
  var msg=days<0?'The end date is before the start date — showing absolute values.':'';
  document.getElementById('ddMsg').innerHTML=msg?'<p class="note">'+msg+'</p>':'';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('ddRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('ddRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('ddRun'&&typeof window['ddRun']==='function'){window['ddRun']();}
  }catch(e){console.warn(e);}
});

try{ddRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){ddRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){ddRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
