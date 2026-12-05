

function cfRun(){
  var n=Math.min(1000,Math.max(1,parseInt(document.getElementById('cfN').value,10)||1));
  var w=document.getElementById('cfB').value==='w';
  var arr=new Uint32Array(n);crypto.getRandomValues(arr);
  var h=0,t=0,seq='';
  for(var i=0;i<n;i++){
    var head=w?(arr[i]%100<60):(arr[i]%2===0);
    if(head){h++;seq+='H';}else{t++;seq+='T';}
    if(i<n-1&&(i+1)%50===0)seq+='\n';
  }
  if(n===1)document.getElementById('cfLast').textContent=seq==='H'?'Heads':'Tails';
  else document.getElementById('cfLast').textContent=n+' flips';
  document.getElementById('cfH').textContent=h;
  document.getElementById('cfT').textContent=t;
  document.getElementById('cfP').textContent=(h/n*100).toFixed(1)+'%';
  document.getElementById('cfSeq').value=seq;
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
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){cfRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
