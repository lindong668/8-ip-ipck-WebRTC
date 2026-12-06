/* Utilixo Tools — 全局：主题、搜索过滤、复制 */
(function(){
  var K='utilixo-theme';
  /* 主题只认「用户手动选择」：默认浅色，系统深浅色与语言均不参与 */
  try{
    var s=localStorage.getItem(K);
    document.documentElement.setAttribute('data-theme',s==='dark'?'dark':'light');
  }catch(e){document.documentElement.setAttribute('data-theme','light');}
  window.utilixoToggle=function(){
    var cur=document.documentElement.getAttribute('data-theme')||'light';
    var nx=cur==='dark'?'light':'dark';
    document.documentElement.setAttribute('data-theme',nx);
    try{localStorage.setItem(K,nx);}catch(e){}
    var b=document.getElementById('themeBtn');
    if(b)b.textContent=nx==='dark'?'☀':'☾';
  };
  /* 复制成功提示：按页面语言显示，不再固定英文 */
  var COPY_TXT={en:'Copied!',zh:'已复制',ja:'コピーしました',de:'Kopiert!',
                fr:'Copié !',es:'¡Copiado!',pt:'Copiado!'};
  var EMPTY_TXT={en:'Nothing to copy',zh:'暂无可复制内容',ja:'コピーする内容がありません',
                 de:'Nichts zum Kopieren',fr:'Rien à copier',es:'Nada que copiar',pt:'Nada para copiar'};
  var FAIL_TXT={en:'Copy failed',zh:'复制失败',ja:'コピーに失敗',de:'Kopieren fehlgeschlagen',
                fr:'Échec de la copie',es:'Error al copiar',pt:'Falha ao copiar'};
  function langKey(){
    var L=(document.documentElement.lang||'en').toLowerCase().slice(0,2);
    return COPY_TXT[L]?L:'en';
  }
  /* 屏幕中央的提示条，比只改按钮文字明显得多 */
  window.toast=function(m){toast(m);};
  function toast(msg){
    var old=document.getElementById('uxToast');if(old)old.remove();
    var d=document.createElement('div');d.id='uxToast';d.textContent=msg;
    d.style.cssText='position:fixed;left:50%;bottom:34px;transform:translateX(-50%);'+
      'z-index:9999;padding:11px 22px;border-radius:11px;font-size:14px;font-weight:700;'+
      'background:#0F172A;color:#fff;box-shadow:0 10px 30px rgba(0,0,0,.35);'+
      'opacity:0;transition:opacity .18s,transform .18s;pointer-events:none;max-width:90vw;text-align:center';
    document.body.appendChild(d);
    requestAnimationFrame(function(){d.style.opacity='1';d.style.transform='translateX(-50%) translateY(-6px)';});
    setTimeout(function(){d.style.opacity='0';setTimeout(function(){if(d.parentNode)d.remove();},220);},1500);
  }
  /* 通用提示条，开放给各工具页调用（按页面语言显示） */
  var UX_TXT={
    updated:{en:'List updated',zh:'名单已更新',ja:'リストを更新しました',
             de:'Liste aktualisiert',fr:'Liste mise à jour',
             es:'Lista actualizada',pt:'Lista atualizada'},
    empty:{en:'Please enter at least one name',zh:'请先输入至少一个名字',
           ja:'名前を1つ以上入力してください',de:'Bitte mindestens einen Namen eingeben',
           fr:'Veuillez saisir au moins un nom',es:'Introduce al menos un nombre',
           pt:'Digite pelo menos um nome'},
    needUpdate:{en:'Click "Update list" to apply changes',
                zh:'改完名字请点「更新名单」生效',
                ja:'変更後は「リストを更新」をクリックしてください',
                de:'Klicken Sie auf „Liste aktualisieren“, um zu übernehmen',
                fr:'Cliquez sur « Mettre à jour la liste » pour appliquer',
                es:'Haz clic en «Actualizar lista» para aplicar',
                pt:'Clique em «Atualizar lista» para aplicar'}
  };
  window.utilixoTxt=function(k){
    var m=UX_TXT[k];if(!m)return '';
    var L=langKey();return m[L]||m.en;
  };
  window.utilixoToast=toast;
  window.utilixoCopy=function(txt,btn){
    var L=langKey();
    if(txt===null||txt===undefined)txt='';
    txt=String(txt);
    /* 结果为空时不谎报成功：明确告诉用户没有可复制的内容 */
    if(!txt.trim()||txt.trim()==='—'||txt.trim()==='-'){
      if(btn){var ob=btn.getAttribute('data-ot')||btn.textContent;if(!btn.getAttribute('data-ot'))btn.setAttribute('data-ot',ob);btn.textContent=EMPTY_TXT[L];setTimeout(function(){btn.textContent=ob;},1500);}
      toast(EMPTY_TXT[L]);return;
    }
    var done=function(){
      if(btn){
        var o=btn.getAttribute('data-ot')||btn.textContent;
        if(!btn.getAttribute('data-ot'))btn.setAttribute('data-ot',o);
        btn.textContent=COPY_TXT[L];
        setTimeout(function(){btn.textContent=o;},1500);
      }
      toast(COPY_TXT[L]);
    };
    var fail=function(){
      if(btn){var o=btn.getAttribute('data-ot')||btn.textContent;btn.textContent=FAIL_TXT[L];
        setTimeout(function(){btn.textContent=o;},1500);}
      toast(FAIL_TXT[L]+' — '+txt.slice(0,0));
    };
    /* 优先用现代剪贴板接口；失败或不存在时回退到 execCommand */
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(txt).then(function(){done();},function(){legacy();});
    }else{legacy();}
    function legacy(){
      var ta=document.createElement('textarea');
      ta.value=txt;
      /* 必须可见才能被选中：放在视口内且仅透明，不能用 display:none */
      ta.style.cssText='position:fixed;top:10px;left:10px;width:1px;height:1px;opacity:0;padding:0;border:0;';
      ta.setAttribute('readonly','');
      document.body.appendChild(ta);
      ta.focus();ta.select();ta.setSelectionRange(0,txt.length);
      var ok=false;
      try{ok=document.execCommand('copy');}catch(e){ok=false;}
      document.body.removeChild(ta);
      if(ok)done();else fail();
    }
  };
  /* 搜索过滤：首页与分类页共用 */
  window.utilixoFilter=function(q){
    q=(q||'').trim().toLowerCase();
    var cards=document.querySelectorAll('.card[data-search]');
    var shown=0;
    for(var i=0;i<cards.length;i++){
      var c=cards[i];
      var hit=!q||(c.getAttribute('data-search')||'').indexOf(q)>=0;
      c.classList.toggle('hide',!hit);
      if(hit)shown++;
    }
    var secs=document.querySelectorAll('.sec[data-cat]');
    for(var j=0;j<secs.length;j++){
      var vis=secs[j].querySelectorAll('.card:not(.hide)').length;
      secs[j].style.display=vis?'':'none';
    }
    var em=document.getElementById('noResult');
    if(em)em.style.display=(q&&shown===0)?'block':'none';
  };
  document.addEventListener('DOMContentLoaded',function(){
    var b=document.getElementById('themeBtn');
    if(b)b.textContent=(document.documentElement.getAttribute('data-theme')==='dark')?'☀':'☾';
    var inputs=document.querySelectorAll('[data-filter]');
    for(var i=0;i<inputs.length;i++){
      (function(el){
        el.addEventListener('input',function(){window.utilixoFilter(el.value);});
      })(inputs[i]);
    }
  });

})();
