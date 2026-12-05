

function bMsg(t,ok){document.getElementById('bMsg').innerHTML='<div class="'+(ok?'ok-t':'err-t')+'">'+t+'</div>';}
function bEnc(){
  var v=document.getElementById('bIn').value;
  if(!v){bMsg('请输入要编码的内容。',false);return;}
  try{document.getElementById('bOut').value=btoa(unescape(encodeURIComponent(v)));bMsg('已编码。',true);}
  catch(e){bMsg('错误：'+"请检查输入内容后重试。",false);}
}
function bDec(){
  var v=document.getElementById('bIn').value.trim();
  if(!v){bMsg('请粘贴 Base64 再解码。',false);return;}
  try{document.getElementById('bOut').value=decodeURIComponent(escape(atob(v.replace(/\s/g,''))));bMsg('Decoded.',true);}
  catch(e){bMsg('Base64 无效：'+"请检查输入内容后重试。",false);}
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('bEnc'==='grInit'){grAdd();grAdd();grAdd();}
    else if('bEnc'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    /* 首屏不预跑：空输入只会显示报错/假结果，等用户输入后由按钮触发 */
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){bEnc();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){bDec();});}
})();
