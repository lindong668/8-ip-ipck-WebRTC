

(function(){
  var f=document.getElementById('dsF');
  f.innerHTML=['bit','Byte','KB','MB','GB','TB','PB'].map(function(x,i){return '<option value="'+x+'"'+(x==='GB'?' selected':'')+'>'+x+'</option>';}).join('');
  dsRun();
})();
function dsRun(){
  var v=parseFloat(document.getElementById('dsV').value);
  var f=document.getElementById('dsF').value;
  var base=parseFloat(document.getElementById('dsB').value);
  if(isNaN(v)){document.getElementById('dsAll').innerHTML='';return;}
  var bit;
  if(f==='bit')bit=v;
  else if(f==='Byte')bit=v*8;
  else{
    var idx=['KB','MB','GB','TB','PB'].indexOf(f);
    bit=v*8*Math.pow(base,idx+1);
  }
  var h='';
  function row(name,val){
    var s=(Math.abs(val)<1e-4||Math.abs(val)>=1e9)?val.toExponential(4):parseFloat(val.toPrecision(8)).toString();
    h+='<div style="display:flex;justify-content:space-between;padding:7px 0;border-bottom:1px solid var(--border-soft);font-size:13.5px"><span style="color:var(--muted)">'+name+'</span><b>'+s+'</b></div>';
  }
  row('bit',bit);
  row('Byte',bit/8);
  ['KB','MB','GB','TB','PB'].forEach(function(u,i){
    row(u,bit/8/Math.pow(base,i+1));
  });
  document.getElementById('dsAll').innerHTML=h;
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('dsRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('dsRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('dsRun'&&typeof window['dsRun']==='function'){window['dsRun']();}
  }catch(e){console.warn(e);}
});

try{dsRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){dsRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('change',function(e){dsRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){dsRun();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
