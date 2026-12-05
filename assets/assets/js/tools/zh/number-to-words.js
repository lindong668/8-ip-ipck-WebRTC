

var nD=['零','一','二','三','四','五','六','七','八','九'];
function nUnder(n){
  var s='';
  if(n>=1000){s+=nD[Math.floor(n/1000)]+'千';n%=1000;if(n&&n<100)s+='零';}
  if(n>=100){s+=nD[Math.floor(n/100)]+'百';n%=100;if(n&&n<10)s+='零';}
  if(n>=10){var t=Math.floor(n/10);s+=(t===1?'十':nD[t]+'十');n%=10;}
  if(n)s+=nD[n];
  return s;
}
function nWords(num){
  if(num===0)return '零';
  var neg=num<0;num=Math.abs(num);
  var parts=num.toString().split('.');
  var int=parseInt(parts[0],10);
  var s='';
  if(int===0)s='零';
  else{
    var yi=Math.floor(int/100000000);int%=100000000;
    var wan=Math.floor(int/10000);int%=10000;
    if(yi)s+=nUnder(yi)+'亿';
    if(wan)s+=(s&&int===0?'零':'')+nUnder(wan)+'万';
    if(int)s+=nUnder(int);
  }
  if(parts[1]){
    var dec=parts[1].slice(0,4);
    s+=' 点 '+dec.split('').map(function(d){return nD[parseInt(d,10)]||'零';}).join(' ');
  }
  return (neg?'负 ':'')+s;
}
function nRun(){
  var v=parseFloat(document.getElementById('nIn').value);
  var o=document.getElementById('nOut');
  if(isNaN(v)){o.textContent='—';return;}
  if(Math.abs(v)>=1e15){o.textContent='数字过大';return;}
  o.textContent=nWords(v);
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('nRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('nRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('nRun'&&typeof window['nRun']==='function'){window['nRun']();}
  }catch(e){console.warn(e);}
});

try{nRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){nRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
