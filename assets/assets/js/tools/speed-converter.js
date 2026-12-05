

var SP={mps:1,'km/h':1/3.6,mph:0.44704,kn:0.5144444444,'ft/s':0.3048,'min/km':'p','min/mi':'p'};
(function(){
  var f=document.getElementById('spF');
  f.innerHTML=Object.keys(SP).map(function(x){return '<option value="'+x+'"'+(x==='km/h'?' selected':'')+'>'+x+'</option>';}).join('');
  spRun();
})();
function spRun(){
  var v=parseFloat(document.getElementById('spV').value);
  var f=document.getElementById('spF').value;
  if(isNaN(v)||!(v>0)){document.getElementById('spAll').innerHTML='<p class="note">Enter a positive number.</p>';return;}
  var mps=v*(SP[f]===1?1:(f==='km/h'?1/3.6:(f==='mph'?0.44704:(f==='kn'?0.5144444444:0.3048))));
  var h='';
  Object.keys(SP).forEach(function(k){
    var x;
    if(k==='min/km'){x=(mps>0)?Math.floor(1000/mps/60)+':'+('0'+Math.round(1000/mps%60)).slice(-2)+' /km':'—';}
    else if(k==='min/mi'){x=(mps>0)?Math.floor(1609.344/mps/60)+':'+('0'+Math.round(1609.344/mps%60)).slice(-2)+' /mi':'—';}
    else{
      var f2=(k==='mps'?1:(k==='km/h'?1/3.6:(k==='mph'?0.44704:(k==='kn'?0.5144444444:0.3048))));
      x=mps/f2;
      x=(Math.abs(x)<1e-4||Math.abs(x)>=1e6)?x.toExponential(4):parseFloat(x.toPrecision(8)).toString();
    }
    h+='<div style="display:flex;justify-content:space-between;padding:7px 0;border-bottom:1px solid var(--border-soft);font-size:13.5px"><span style="color:var(--muted)">'+k+'</span><b>'+x+'</b></div>';
  });
  document.getElementById('spAll').innerHTML=h;
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('spRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('spRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('spRun'&&typeof window['spRun']==='function'){window['spRun']();}
  }catch(e){console.warn(e);}
});

try{spRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){spRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){spRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
