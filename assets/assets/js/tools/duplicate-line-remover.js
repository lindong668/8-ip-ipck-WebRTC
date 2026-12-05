

function dlRun(){
  var raw=document.getElementById('dlIn').value.split('\n');
  var trim=document.getElementById('dlTrim').checked;
  var drop=document.getElementById('dlBlank').checked;
  var sort=document.getElementById('dlSort').checked;
  var cs=document.getElementById('dlCase').checked;
  var seen={},out=[];
  for(var i=0;i<raw.length;i++){
    var l=trim?raw[i].trim():raw[i];
    if(drop&&!l)continue;
    var k=cs?l:l.toLowerCase();
    if(seen[k])continue;
    seen[k]=1;out.push(l);
  }
  if(sort)out.sort();
  document.getElementById('dlIn2').textContent=raw.length;
  document.getElementById('dlOut2').textContent=out.length;
  document.getElementById('dlRm').textContent=raw.length-out.length;
  document.getElementById('dlRes').value=out.join('\n');
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('dlRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('dlRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('dlRun'&&typeof window['dlRun']==='function'){window['dlRun']();}
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){dlRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
})();
