

function bmU(){
  var i=document.getElementById('bmU').value==='i';
  document.getElementById('bmMetric').style.display=i?'none':'flex';
  document.getElementById('bmImp').style.display=i?'flex':'none';
  bmRun();
}
function bmRun(){
  var u=document.getElementById('bmU').value;
  var kg,inch;
  if(u==='m'){
    kg=parseFloat(document.getElementById('bmKg').value)||0;
    var cm=parseFloat(document.getElementById('bmCm').value)||0;
    inch=cm/2.54;
  }else{
    var lb=parseFloat(document.getElementById('bmLb').value)||0;
    var ft=parseFloat(document.getElementById('bmFt').value)||0;
    var inch2=parseFloat(document.getElementById('bmIn').value)||0;
    kg=lb*0.45359237; inch=ft*12+inch2;
  }
  if(!(kg>0)||!(inch>0)){document.getElementById('bmV').textContent='—';return;}
  var bmi=kg/Math.pow(inch*0.0254,2);
  document.getElementById('bmV').textContent=bmi.toFixed(1);
  var c,col;
  if(bmi<18.5){c='Underweight';col='var(--primary)';}
  else if(bmi<25){c='Normal range';col='var(--ok)';}
  else if(bmi<30){c='Overweight';col='var(--warn)';}
  else {c='Obese';col='var(--err)';}
  document.getElementById('bmC').innerHTML='<b style="color:'+col+'">'+c+'</b>';
  var hm=inch*0.0254;
  var lo=18.5*hm*hm, hi=24.9*hm*hm;
  var s=u==='m'?' kg':' lb';
  if(u!=='m'){lo=lo/0.45359237;hi=hi/0.45359237;}
  document.getElementById('bmR').innerHTML='<p class="note">Healthy range for this height: '+lo.toFixed(1)+' – '+hi.toFixed(1)+s+'.</p>';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('bmRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('bmRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('bmRun'&&typeof window['bmRun']==='function'){window['bmRun']();}
  }catch(e){console.warn(e);}
});

try{bmRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){bmU();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){bmRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
