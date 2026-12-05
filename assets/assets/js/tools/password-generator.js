

function pwRun(){
  var len=Math.min(128,Math.max(4,parseInt(document.getElementById('pwLen').value,10)||20));
  var n=Math.min(50,Math.max(1,parseInt(document.getElementById('pwN').value,10)||1));
  var U='ABCDEFGHIJKLMNOPQRSTUVWXYZ',L='abcdefghijklmnopqrstuvwxyz',D='0123456789',S='!@#$%^&*()-_=+[]{};:,.<>?';
  var cs='';
  if(document.getElementById('pwU').checked)cs+=U;
  if(document.getElementById('pwL').checked)cs+=L;
  if(document.getElementById('pwD').checked)cs+=D;
  if(document.getElementById('pwS').checked)cs+=S;
  if(!cs){document.getElementById('pwOut').value='Select at least one character set.';return;}
  if(document.getElementById('pwA').checked)cs=cs.replace(/[0OIl1]/g,'');
  if(!cs){document.getElementById('pwOut').value='Nothing left after removing look-alikes.';return;}
  var req=[];
  if(document.getElementById('pwU').checked)req.push(U);
  if(document.getElementById('pwL').checked)req.push(L);
  if(document.getElementById('pwD').checked)req.push(D);
  if(document.getElementById('pwS').checked)req.push(S);
  if(document.getElementById('pwA').checked)req=req.map(function(x){return x.replace(/[0OIl1]/g,'');}).filter(function(x){return x.length;});
  var arr=new Uint32Array(len);
  var out=[];
  for(var k=0;k<n;k++){
    crypto.getRandomValues(arr);
    var s='';
    for(var i=0;i<len;i++)s+=cs[arr[i]%cs.length];
    /* guarantee at least one char from every ticked set (U-01) */
    for(var q=0;q<req.length;q++){
      var set=req[q],ok=false;
      for(var z=0;z<s.length;z++)if(set.indexOf(s.charAt(z))>=0){ok=true;break;}
      if(!ok&&set.length){
        var pos=arr[(k+1)%len]%len;
        s=s.substring(0,pos)+set.charAt(arr[(q+3)%len]%set.length)+s.substring(pos+1);
      }
    }
    out.push(s);
  }
  document.getElementById('pwOut').value=out.join('\n');
  var bits=len*Math.log2(cs.length);
  document.getElementById('pwE').textContent=Math.round(bits)+' bits';
  document.getElementById('pwC').textContent=cs.length+' chars';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('pwRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('pwRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('pwRun'&&typeof window['pwRun']==='function'){window['pwRun']();}
  }catch(e){console.warn(e);}
});

try{pwRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){pwRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('change',function(e){pwRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('change',function(e){pwRun();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('change',function(e){pwRun();});}
el=document.querySelector('[data-h01="4"]');if(el){el.addEventListener('change',function(e){pwRun();});}
el=document.querySelector('[data-h01="5"]');if(el){el.addEventListener('click',function(e){pwRun();});}
el=document.querySelector('[data-h01="6"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
})();
