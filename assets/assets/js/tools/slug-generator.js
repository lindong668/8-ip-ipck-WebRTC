

function sRun(){
  var v=document.getElementById('sIn').value;
  var sep=document.getElementById('sSep').value;
  var c=document.getElementById('sCase').value;
  var s=v.trim();
  if(c==='lower')s=s.toLowerCase();
  s=s.replace(/[''`"]/g,'')
     .normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^\p{L}\p{N}\s_-]/gu,'')
     .replace(/\s+/g,sep)
     .replace(new RegExp('['+sep+']{2,}','g'),sep)
     .replace(new RegExp('^'+sep+'+|'+sep+'+$','g'),'');
  document.getElementById('sOut').textContent=s;
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('sRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('sRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('sRun'&&typeof window['sRun']==='function'){window['sRun']();}
  }catch(e){console.warn(e);}
});

try{sRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){sRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('change',function(e){sRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){sRun();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
