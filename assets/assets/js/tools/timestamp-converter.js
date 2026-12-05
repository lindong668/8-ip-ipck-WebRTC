/* [v1.61 H01] UX_LOCALE moved here from the old head inline script: it is read by the page logic below (Intl.DateTimeFormat), not dead. */
var UX_LOCALE='en-US';


(function(){var d=new Date();document.getElementById('tsV').value=Math.floor(d.getTime()/1000);
 var p=document.getElementById('tsD');if(p){var t=new Date(d.getTime()-d.getTimezoneOffset()*60000);p.value=t.toISOString().slice(0,16);}tsRun();tsBack();})();
function tsNow(){
  var d=new Date();
  document.getElementById('tsV').value=document.getElementById('tsU').value==='ms'?d.getTime():Math.floor(d.getTime()/1000);
  tsRun();
}
function tsRun(){
  var v=parseFloat(document.getElementById('tsV').value);
  if(isNaN(v)){return;}
  var ms=document.getElementById('tsU').value==='ms'?v:v*1000;
  var d=new Date(ms);
  if(isNaN(d.getTime())){document.getElementById('tsUtc').textContent='Invalid';return;}
  document.getElementById('tsUtc').textContent=new Intl.DateTimeFormat(UX_LOCALE,{timeZone:'UTC',year:'numeric',month:'short',day:'numeric',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).format(d)+' UTC';
  document.getElementById('tsLoc').textContent=new Intl.DateTimeFormat(UX_LOCALE,{year:'numeric',month:'short',day:'numeric',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).format(d);
  document.getElementById('tsIso').textContent=d.toISOString();
  var diff=(d-new Date())/1000;
  var a=Math.abs(diff);
  var s;
  if(a<60)s=Math.round(diff)+' s';
  else if(a<3600)s=Math.round(diff/60)+' min';
  else if(a<86400)s=Math.round(diff/3600)+' h';
  else if(a<2592000)s=Math.round(diff/86400)+' days';
  else s=Math.round(diff/2592000)+' months';
  document.getElementById('tsRel').textContent=(diff>=0?'in ':'')+s+(diff<0?' ago':'');
  try{tsBack();}catch(e){}
}
function tsBack(){
  var v=document.getElementById('tsD').value;
  if(!v){document.getElementById('tsBack').textContent='—';return;}
  var d=new Date(v);
  document.getElementById('tsBack').textContent=Math.floor(d.getTime()/1000)+' s · '+d.getTime()+' ms';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('tsRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('tsRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('tsRun'&&typeof window['tsRun']==='function'){window['tsRun']();}
  }catch(e){console.warn(e);}
});

try{tsRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){tsRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){tsNow();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){tsRun();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
