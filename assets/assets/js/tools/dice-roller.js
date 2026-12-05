

function diRoll(){
  var n=Math.min(20,Math.max(1,parseInt(document.getElementById('diN').value,10)||1));
  var s=parseInt(document.getElementById('diS').value,10)||6;
  var m=parseInt(document.getElementById('diM').value,10)||0;
  var arr=new Uint32Array(n);crypto.getRandomValues(arr);
  var rolls=[],sum=0;
  for(var i=0;i<n;i++){var r=arr[i]%s+1;rolls.push(r);sum+=r;}
  sum+=m;
  document.getElementById('diTot').textContent=sum;
  var h='';
  rolls.forEach(function(r){
    h+='<div style="width:52px;height:52px;border-radius:12px;background:linear-gradient(135deg,#0E7490,#2563EB);color:#fff;border:1px solid rgba(255,255,255,.3);text-shadow:0 1px 2px rgba(0,0,0,.28);user-select:none;-webkit-user-select:none;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:19px;box-shadow:0 4px 12px rgba(99,102,241,.3)">'+r+'</div>';
  });
  if(m)h+='<div style="width:52px;height:52px;border-radius:12px;background:var(--card-2);border:1px solid var(--border);color:var(--text-2);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:15px">'+(m>0?'+':'')+m+'</div>';
  document.getElementById('diDice').innerHTML=h;
  document.getElementById('diMin').textContent=n*1+m;
  document.getElementById('diMax').textContent=n*s+m;
  document.getElementById('diAvg').textContent=(n*(s+1)/2+m).toFixed(1);
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if(''==='grInit'){grAdd();grAdd();grAdd();}
    else if(''==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if(''&&typeof window['']==='function'){window['']();}
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){diRoll();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
