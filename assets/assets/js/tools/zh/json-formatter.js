

function jSet(t,c){var m=document.getElementById('jMsg');m.innerHTML='<div class="'+(c?'ok-t':'err-t')+'">'+t+'</div>';}
function jFmt(){
  var v=document.getElementById('jIn').value.trim();
  if(!v){jSet('请先粘贴 JSON。',false);return;}
  try{
    var o=JSON.parse(v);
    var ind=document.getElementById('jIndent').value;
    var sp=ind==='tab'?'\t':parseInt(ind,10);
    document.getElementById('jOut').value=JSON.stringify(o,null,sp);
    jSet('JSON 有效 —— 已格式化。',true);
  }catch(e){jSet('无效的 JSON：'+"请检查语法后重试。",false);}
}
function jMin(){
  var v=document.getElementById('jIn').value.trim();
  if(!v){jSet('请先粘贴 JSON。',false);return;}
  try{document.getElementById('jOut').value=JSON.stringify(JSON.parse(v));jSet('JSON 有效 —— 已压缩。',true);}
  catch(e){jSet('无效的 JSON：'+"请检查语法后重试。",false);}
}
function jClr(){document.getElementById('jIn').value='';document.getElementById('jOut').value='';document.getElementById('jMsg').innerHTML='';}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('jFmt'==='grInit'){grAdd();grAdd();grAdd();}
    else if('jFmt'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    /* 首屏不预跑：空输入只会显示报错/假结果，等用户输入后由按钮触发 */
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){jFmt();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){jMin();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){jClr();});}
})();
