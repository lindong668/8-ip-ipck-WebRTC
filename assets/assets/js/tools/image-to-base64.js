

function ibSize(n){return n<1024?n+' B':(n<1048576?(n/1024).toFixed(1)+' KB':(n/1048576).toFixed(2)+' MB');}
function ibRun(){
  var f=document.getElementById('ibF').files[0];
  if(!f){if(typeof toast==='function')toast("Choose an image first");return;}
  var r=new FileReader();
  r.onload=function(e){
    var uri=e.target.result;
    document.getElementById('ibOut').value=uri;
    document.getElementById('ibS1').textContent=ibSize(f.size);
    document.getElementById('ibS2').textContent=ibSize(uri.length);
    document.getElementById('ibT').textContent=f.type||'unknown';
    document.getElementById('ibPrev').innerHTML='<img src="'+uri+'" alt="" style="max-width:200px;max-height:160px;border-radius:var(--r-sm);border:1px solid var(--border)">';
  };
  r.readAsDataURL(f);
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
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){ibRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){ibRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
})();
