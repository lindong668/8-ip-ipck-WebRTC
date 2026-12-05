/* [v1.61 H01] UX_LOCALE moved here from the old head inline script: it is read by the page logic below (Intl.DateTimeFormat), not dead. */
var UX_LOCALE='en-US';


function duM(){
  var m=document.getElementById('duM').value;
  document.getElementById('duA').style.display=m==='lmp'?'':'none';
  document.getElementById('duB').style.display=m==='con'?'':'none';
  document.getElementById('duC').style.display=m==='us'?'':'none';
  duRun();
}
function duAdd(d,n){var x=new Date(d.getTime());x.setDate(x.getDate()+n);return x;}
function duRun(){
  var m=document.getElementById('duM').value,edd,start;
  var today=new Date();today.setHours(0,0,0,0);
  if(m==='lmp'){
    var v=document.getElementById('duD').value;if(!v)return;
    start=new Date(v+'T00:00:00');edd=duAdd(start,280);
  }else if(m==='con'){
    var v2=document.getElementById('duD2').value;if(!v2)return;
    start=new Date(v2+'T00:00:00');edd=duAdd(start,266);
  }else{
    var v3=document.getElementById('duD3').value;if(!v3)return;
    var w=parseFloat(document.getElementById('duW').value)||0;
    var d4=parseFloat(document.getElementById('duD4').value)||0;
    start=new Date(v3+'T00:00:00');
    edd=duAdd(start,280-(w*7+d4));
  }
  document.getElementById('duEDD').textContent=new Intl.DateTimeFormat(UX_LOCALE,{year:'numeric',month:'long',day:'numeric',weekday:'short'}).format(edd);
  var ga=Math.floor((today-start)/86400000);
  if(m==='con')ga+=14;
  var gw=Math.floor(ga/7),gd=ga%7;
  document.getElementById('duGA').textContent=(ga>=0&&ga<=320)?(gw+'w '+gd+'d'):'—';
  var tri=ga<0?'—':(ga<98?'1st':(ga<196?'2nd':'3rd'));
  document.getElementById('duTri').textContent=tri;
  var left=Math.round((edd-today)/86400000);
  document.getElementById('duLeft').textContent=left>=0?left+' days':'—';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('duM'==='grInit'){grAdd();grAdd();grAdd();}
    else if('duM'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('duM'&&typeof window['duM']==='function'){window['duM']();}
  }catch(e){console.warn(e);}
});

try{duRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){duM();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){duRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
