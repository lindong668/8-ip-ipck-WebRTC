

function saM(){
  var m=document.getElementById('saM').value;
  document.getElementById('saA').style.display=m==='h2a'?'':'none';
  document.getElementById('saB').style.display=m==='a2h'?'':'none';
  saRun();
}
function saRun(){
  var m=document.getElementById('saM').value;
  var hourly,annual;
  if(m==='h2a'){
    hourly=parseFloat(document.getElementById('saH').value)||0;
    var hw=parseFloat(document.getElementById('saHw').value)||40;
    var wk=parseFloat(document.getElementById('saWk').value)||52;
    annual=hourly*hw*wk;
  }else{
    annual=parseFloat(document.getElementById('saAmt').value)||0;
    var hw2=parseFloat(document.getElementById('saHw2').value)||40;
    var wk2=parseFloat(document.getElementById('saWk2').value)||52;
    hourly=annual/(hw2*wk2);
  }
  document.getElementById('saHo').textContent='¥'+hourly.toFixed(2);
  document.getElementById('saMo').textContent='¥'+Math.round(annual/12).toLocaleString('zh-CN');
  document.getElementById('saAn').textContent='¥'+Math.round(annual).toLocaleString('zh-CN');
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('saM'==='grInit'){grAdd();grAdd();grAdd();}
    else if('saM'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('saM'&&typeof window['saM']==='function'){window['saM']();}
  }catch(e){console.warn(e);}
});

try{saRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){saM();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){saRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
