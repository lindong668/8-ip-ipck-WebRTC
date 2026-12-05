

var rnNames=[],rnAngle=0,rnSpinning=false;
var RN_PAL=['#6366F1','#A855F7','#EC4899','#F43F5E','#F59E0B','#10B981','#06B6D4','#3B82F6','#8B5CF6','#14B8A6','#F97316','#84CC16'];
function rnList(){
  return document.getElementById('rnIn').value.split('\n').map(function(x){return x.trim();}).filter(Boolean);
}
function rnDraw(){
  rnNames=rnList();
  var n=rnNames.length;
  var box=document.getElementById('rnSvg');
  if(!n){box.innerHTML='';document.getElementById('rnRes').textContent='—';return;}
  var R=140,cx=140,cy=140;
  var s='<svg viewBox="0 0 280 280" style="display:block">';
  var step=360/n;
  for(var i=0;i<n;i++){
    var a0=i*step*Math.PI/180,a1=(i+1)*step*Math.PI/180;
    var x0=cx+R*Math.sin(a0),y0=cy-R*Math.cos(a0);
    var x1=cx+R*Math.sin(a1),y1=cy-R*Math.cos(a1);
    var large=step>180?1:0;
    var col=RN_PAL[i%RN_PAL.length];
    if(n===1){
      s+='<circle cx="140" cy="140" r="140" fill="'+col+'"/>';
    }else{
      s+='<path d="M'+cx+' '+cy+' L'+x0.toFixed(2)+' '+y0.toFixed(2)+' A'+R+' '+R+' 0 '+large+' 1 '+x1.toFixed(2)+' '+y1.toFixed(2)+' Z" fill="'+col+'" stroke="rgba(255,255,255,.5)" stroke-width="1.5"/>';
    }
    var mid=(i+0.5)*step*Math.PI/180;
    var tx=cx+(R*0.62)*Math.sin(mid),ty=cy-(R*0.62)*Math.cos(mid);
    var label=rnNames[i].length>12?rnNames[i].slice(0,11)+'…':rnNames[i];
    var rot=(i+0.5)*step;
    s+='<text x="140" y="34" transform="rotate('+rot.toFixed(2)+' 140 140)" text-anchor="middle" fill="#fff" font-size="12" font-weight="700" font-family="system-ui,sans-serif">'+esc3(label)+'</text>';
  }
  s+='</svg>';
  box.innerHTML=s;
  box.firstChild.style.transform='rotate('+rnAngle+'deg)';
}
function esc3(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function rnSpin(){
  if(rnSpinning)return;
  rnNames=rnList();
  var n=rnNames.length;
  if(!n){document.getElementById('rnRes').textContent='Add at least one name.';return;}
  rnSpinning=true;
  /* Pick the result first, then compute the angle */
  var rnd=new Uint32Array(1);crypto.getRandomValues(rnd);
  var idx=rnd[0]%n;
  var step=360/n;
  var targetAngle=360*5+(360-(idx+0.5)*step); /* Pointer sits at the top */
  var cur=rnAngle%360;
  var delta=(targetAngle-rnAngle)%360;
  if(delta<0)delta+=360;
  rnAngle=rnAngle+360*5+delta;
  var dur=Math.min(10,Math.max(1,parseFloat(document.getElementById('rnSp').value)||4));
  var svg=document.querySelector('#rnSvg svg');
  if(svg){
    svg.style.transition='transform '+dur+'s cubic-bezier(.15,.85,.25,1)';
    svg.style.transform='rotate('+rnAngle+'deg)';
  }
  document.getElementById('rnRes').textContent='…';
  setTimeout(function(){
    rnSpinning=false;
    var winner=rnNames[idx];
    document.getElementById('rnRes').textContent=winner;
    if(document.getElementById('rnRm').checked){
      var lines=document.getElementById('rnIn').value.split('\n');
      var out=[],done=false;
      lines.forEach(function(l){
        if(!done&&l.trim()===winner){done=true;return;}
        out.push(l);
      });
      document.getElementById('rnIn').value=out.join('\n');
      rnAngle=0;
      setTimeout(rnDraw,50);
    }
  },dur*1000+80);
}

function rnApply(){
  rnDraw();
  var n=rnList().length;
  var T=window.utilixoTxt||function(k){return k==='empty'?'Please enter at least one name':'List updated';};
  if(window.utilixoToast){
    if(!n)window.utilixoToast(T('empty'));
    else window.utilixoToast(T('updated')+' \u00b7 '+n);
  }
}

function rnReset(){
  document.getElementById('rnIn').value='Ada\nGrace\nAlan\nKatherine\nLinus\nBarbara';
  rnAngle=0;rnDraw();
  document.getElementById('rnRes').textContent='—';
}
document.addEventListener('DOMContentLoaded',rnDraw);
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('rnDraw'==='grInit'){grAdd();grAdd();grAdd();}
    else if('rnDraw'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('rnDraw'&&typeof window['rnDraw']==='function'){window['rnDraw']();}
  }catch(e){console.warn(e);}
});


document.addEventListener('DOMContentLoaded',function(){
  var h=document.getElementById('rnHint');
  if(h&&window.utilixoTxt)h.textContent=window.utilixoTxt('needUpdate');
});

try{rnDraw();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){rnDraw();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){rnSpin();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){rnApply();});}
el=document.querySelector('[data-h01="4"]');if(el){el.addEventListener('click',function(e){rnReset();});}
})();
