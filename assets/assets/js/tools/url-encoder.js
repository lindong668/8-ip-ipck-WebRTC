

function uEnc(){document.getElementById('uOut').value=encodeURI(document.getElementById('uIn').value);}
function uEncComp(){document.getElementById('uOut').value=encodeURIComponent(document.getElementById('uIn').value);}
function uDec(){try{document.getElementById('uOut').value=decodeURIComponent(document.getElementById('uIn').value.replace(/\+/g,' '));}catch(e){document.getElementById('uOut').value='Cannot decode: '+e.message;}}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('uEnc'==='grInit'){grAdd();grAdd();grAdd();}
    else if('uEnc'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('uEnc'&&typeof window['uEnc']==='function'){window['uEnc']();}
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){uEnc();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){uEncComp();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){uDec();});}
})();
