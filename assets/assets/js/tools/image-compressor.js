

var icImg=null;
function icSize(n){return n<1024?n+' B':(n<1048576?(n/1024).toFixed(1)+' KB':(n/1048576).toFixed(2)+' MB');}
function icLoad(){
  var f=document.getElementById('icF').files[0];
  if(!f)return;
  var url=URL.createObjectURL(f);
  icImg=new Image();
  icImg.onload=function(){
    document.getElementById('icS1').textContent=icSize(f.size);
    document.getElementById('icW').value=icImg.naturalWidth;
    icRun();
  };
  icImg.src=url;
}
function icRun(){
  if(!icImg)return;
  var q=parseInt(document.getElementById('icQ').value,10)/100;
  var mw=parseInt(document.getElementById('icW').value,10)||icImg.naturalWidth;
  var type=document.getElementById('icT').value;
  var w=icImg.naturalWidth,h=icImg.naturalHeight;
  if(mw<w){h=Math.round(h*mw/w);w=mw;}
  var c=document.createElement('canvas');
  c.width=w;c.height=h;
  var ctx=c.getContext('2d');
  if(type==='image/jpeg'){ctx.fillStyle='#fff';ctx.fillRect(0,0,w,h);}
  ctx.drawImage(icImg,0,0,w,h);
  c.toBlob(function(blob){
    if(!blob){document.getElementById('icMsg').innerHTML='<div class="err-t">This browser cannot export that format.</div>';return;}
    var orig=parseInt(document.getElementById('icS1').dataset.b||0,10);
    document.getElementById('icS2').textContent=icSize(blob.size);
    var o=icOrigSize();
    if(o){
      var saved=100-blob.size/o*100;
      document.getElementById('icS3').textContent=saved>0?saved.toFixed(0)+'% smaller':((blob.size/o-1)*100).toFixed(0)+'% larger';
    }
    var ext=type.split('/')[1];
    var url=URL.createObjectURL(blob);
    document.getElementById('icDl').innerHTML='<a class="btn" href="'+url+'" download="compressed.'+(ext==='jpeg'?'jpg':ext)+'">Download compressed image</a>'
      +'<p class="note">'+w+'×'+h+' px · '+icSize(blob.size)+'</p>';
    document.getElementById('icMsg').innerHTML='<div class="ok-t">Done.</div>';
  },type,q);
}
function icOrigSize(){
  var f=document.getElementById('icF').files[0];
  return f?f.size:0;
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if(''==='grInit'){grAdd();grAdd();grAdd();}
    else if(''==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if(''&&typeof window['']==='function'){window['']();}
  }catch(e){console.warn(e);}
});

try{icRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){icLoad();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('input',function(e){document.getElementById('icQv').textContent=e.currentTarget.value+'%';});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('change',function(e){icRun();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){icRun();});}
el=document.querySelector('[data-h01="4"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
