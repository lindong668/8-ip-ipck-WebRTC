

function rRun(){
  var p=document.getElementById('rPat').value;
  var f=document.getElementById('rFlags').value;
  var t=document.getElementById('rTxt').value;
  var box=document.getElementById('rOut');
  var re;
  try{re=new RegExp(p,f);}catch(e){box.innerHTML='<div class="err-t">Invalid pattern: '+e.message+'</div>';return;}
  var g=f.indexOf('g')>=0;
  var ms=[],m,cnt=0;
  if(g){while((m=re.exec(t))!==null&&cnt<500){ms.push(m);cnt++;if(m[0]==='')re.lastIndex++;}}
  else{m=re.exec(t);if(m)ms.push(m);}
  if(!ms.length){box.innerHTML='<div class="err-t">No matches.</div>';return;}
  var h='<div class="panel"><div class="panel-t">'+ms.length+' match'+(ms.length>1?'es':'')+'</div>';
  ms.slice(0,60).forEach(function(mm,i){
    var s=mm[0].replace(/&/g,'&amp;').replace(/</g,'&lt;');
    h+='<div style="border-bottom:1px solid var(--border-soft);padding:8px 0;font-family:var(--mono);font-size:13px">'
     +'<span style="color:var(--muted)">'+i+'</span>&nbsp; <b>'+s+'</b>'
     +'<span style="color:var(--muted);font-size:12px"> @'+mm.index+'</span>';
    if(mm.length>1){
      h+='<div style="font-size:12px;color:var(--text-2);margin-top:3px">groups: ';
      for(var k=1;k<mm.length;k++)h+='<span style="background:var(--card-2);padding:1px 6px;border-radius:4px;margin-right:4px">$'+k+'='+(mm[k]===undefined?'—':mm[k])+'</span>';
      h+='</div>';
    }
    h+='</div>';
  });
  var hl=t.replace(/&/g,'&amp;').replace(/</g,'&lt;');
  var re2=new RegExp(p,f.indexOf('g')>=0?f:f+'g');
  try{hl=hl.replace(re2,function(x){return '<mark style="background:rgba(99,102,241,.28);padding:0 2px;border-radius:3px">'+x+'</mark>';});}catch(e){}
  h+='<div class="panel-t" style="margin:16px 0 8px">Highlighted text</div><div style="font-family:var(--mono);font-size:13px;background:var(--card-2);padding:12px;border-radius:var(--r-sm);white-space:pre-wrap;word-break:break-word">'+hl+'</div>';
  h+='</div>';
  box.innerHTML=h;
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('rRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('rRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    /* 首屏不预跑：空输入只会显示报错/假结果，等用户输入后由按钮触发 */
  }catch(e){console.warn(e);}
});

try{rRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){rRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){var t=document.getElementById(e.currentTarget.dataset.target);utilixoCopy((t&&(t.innerText||t.value))||'',e.currentTarget);});}
})();
