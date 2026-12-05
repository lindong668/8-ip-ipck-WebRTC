

(function(){var d=new Date();var t=document.getElementById('agT');if(t)t.value=d.toISOString().slice(0,10);})();
function agRun(){
  var b=document.getElementById('agB').value,t=document.getElementById('agT').value;
  if(!b||!t){document.getElementById('agMain').textContent='—';return;}
  var bd=new Date(b+'T00:00:00'),td=new Date(t+'T00:00:00');
  if(td<bd){document.getElementById('agMain').textContent='The "as of" date is before the birth date.';return;}
  var y=td.getFullYear()-bd.getFullYear();
  var m=td.getMonth()-bd.getMonth();
  var dd=td.getDate()-bd.getDate();
  if(dd<0){
    m--;
    var pm=new Date(td.getFullYear(),td.getMonth(),0).getDate();
    dd+=pm;
  }
  if(m<0){y--;m+=12;}
  document.getElementById('agMain').textContent=y+' years, '+m+' months, '+dd+' days';
  var ms=td-bd;
  document.getElementById('agM').textContent=Math.floor(ms/2629800000);
  document.getElementById('agW').textContent=Math.floor(ms/604800000);
  document.getElementById('agD').textContent=Math.floor(ms/86400000);
  var nb=new Date(td.getFullYear(),bd.getMonth(),bd.getDate());
  if(nb<td)nb=new Date(td.getFullYear()+1,bd.getMonth(),bd.getDate());
  var left=Math.ceil((nb-td)/86400000);
  document.getElementById('agN').textContent=left+' days';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('agRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('agRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('agRun'&&typeof window['agRun']==='function'){window['agRun']();}
  }catch(e){console.warn(e);}
});

try{agRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){agRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
