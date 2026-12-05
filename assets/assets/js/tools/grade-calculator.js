

var grN=0;
function grAdd(){
  var box=document.getElementById('grRows');
  var id='grr'+(grN++);
  var d=document.createElement('div');
  d.className='row';
  d.innerHTML='<div class="fld"><label>Score (%)</label><input type="number" value="85"></div>'
    +'<div class="fld"><label>Weight (%)</label><input type="number" value="25"></div>'
    +'<div class="fld" style="flex:0 0 auto;min-width:auto"><label>&nbsp;</label><button class="btn-o">✕</button></div>';
  var __h01Del=d.querySelector('button');if(__h01Del){__h01Del.addEventListener('click',function(e){e.currentTarget.closest('.row').remove();grRun();});}
  box.appendChild(d);
  grRun();
}
function grM(){
  var m=document.getElementById('grM').value;
  document.getElementById('grW').style.display=m==='w'?'':'none';
  document.getElementById('grF').style.display=m==='f'?'':'none';
  grRun();
}
function grRun(){
  var m=document.getElementById('grM').value;
  var o=document.getElementById('grOut'),s=document.getElementById('grSub');
  if(m==='w'){
    var rows=document.querySelectorAll('#grRows .row');
    var num=0,den=0;
    rows.forEach(function(r){
      var i=r.querySelectorAll('input');
      var sc=parseFloat(i[0].value)||0,wt=parseFloat(i[1].value)||0;
      num+=sc*wt;den+=wt;
    });
    if(!den){o.textContent='—';s.textContent='Add at least one row.';return;}
    var g=num/den;
    o.textContent=g.toFixed(2)+'%';
    s.textContent=den===100?'Weights total 100%.':'Weights total '+den+'% — result is normalised to 100%.';
  }else{
    var cur=parseFloat(document.getElementById('grCur').value)||0;
    var tg=parseFloat(document.getElementById('grTarget').value)||0;
    var wt=parseFloat(document.getElementById('grWt').value)||0;
    if(wt<=0||wt>100){o.textContent='—';s.textContent='Final weight must be between 1 and 100.';return;}
    var need=(tg-cur*(1-wt/100))/(wt/100);
    o.textContent=need.toFixed(2)+'%';
    if(need>100)s.textContent='That needs more than 100% — the target is out of reach.';
    else if(need<0)s.textContent='You have already secured the target even with a zero.';
    else s.textContent='Score needed on the final.';
  }
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('grInit'==='grInit'){grAdd();grAdd();grAdd();}
    else if('grInit'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('grInit'&&typeof window['grInit']==='function'){window['grInit']();}
  }catch(e){console.warn(e);}
});

try{grRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){grM();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){grAdd();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){grRun();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
