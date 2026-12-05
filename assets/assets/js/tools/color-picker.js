

function cpH2R(h,s,l){
  s/=100;l/=100;
  var k=function(n){return (n+h/30)%12;};
  var a=s*Math.min(l,1-l);
  var f=function(n){return l-a*Math.max(-1,Math.min(k(n)-3,Math.min(9-k(n),1)));};
  return [Math.round(f(0)*255),Math.round(f(8)*255),Math.round(f(4)*255)];
}
function cpR2H(r,g,b){
  r/=255;g/=255;b/=255;
  var mx=Math.max(r,g,b),mn=Math.min(r,g,b),d=mx-mn,h=0,s=0,l=(mx+mn)/2;
  if(d){
    s=l>0.5?d/(2-mx-mn):d/(mx+mn);
    if(mx===r)h=((g-b)/d+(g<b?6:0));
    else if(mx===g)h=(b-r)/d+2;
    else h=(r-g)/d+4;
    h*=60;
  }
  return [Math.round(h),Math.round(s*100),Math.round(l*100)];
}
function cpLum(r,g,b){
  var f=function(c){c/=255;return c<=0.03928?c/12.92:Math.pow((c+0.055)/1.055,2.4);};
  return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b);
}
function cpRatio(l1,l2){var a=Math.max(l1,l2),b=Math.min(l1,l2);return (a+0.05)/(b+0.05);}
function cpFromHsl(){
  var h=parseInt(document.getElementById('cpH').value,10);
  var s=parseInt(document.getElementById('cpS').value,10);
  var l=parseInt(document.getElementById('cpL').value,10);
  var rgb=cpH2R(h,s,l);
  document.getElementById('cpC').value='#'+rgb.map(function(x){return ('0'+x.toString(16)).slice(-2);}).join('');
  cpShow(rgb[0],rgb[1],rgb[2]);
}
function cpRun(){
  var v=document.getElementById('cpC').value;
  var r=parseInt(v.slice(1,3),16),g=parseInt(v.slice(3,5),16),b=parseInt(v.slice(5,7),16);
  var hsl=cpR2H(r,g,b);
  document.getElementById('cpH').value=hsl[0];
  document.getElementById('cpS').value=hsl[1];
  document.getElementById('cpL').value=hsl[2];
  cpShow(r,g,b);
}
function cpShow(r,g,b){
  document.getElementById('cpSw').style.background='rgb('+r+','+g+','+b+')';
  document.getElementById('cpHex').textContent='#'+[r,g,b].map(function(x){return ('0'+x.toString(16)).slice(-2);}).join('').toUpperCase();
  document.getElementById('cpRgb').textContent='rgb('+r+', '+g+', '+b+')';
  var hsl=cpR2H(r,g,b);
  document.getElementById('cpHsl').textContent='hsl('+hsl[0]+', '+hsl[1]+'%, '+hsl[2]+'%)';
  var L=cpLum(r,g,b);
  document.getElementById('cpLum').textContent=L.toFixed(3);
  var cb=cpRatio(L,0),cw=cpRatio(L,1);
  document.getElementById('cpB').textContent=cb.toFixed(2)+':1';
  document.getElementById('cpW').textContent=cw.toFixed(2)+':1';
  var best=cb>cw?'black':'white';
  document.getElementById('cpTxt').textContent=best+' ('+Math.max(cb,cw).toFixed(1)+':1)';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('cpRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('cpRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('cpRun'&&typeof window['cpRun']==='function'){window['cpRun']();}
  }catch(e){console.warn(e);}
});

try{cpFromHsl();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){cpFromHsl();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
