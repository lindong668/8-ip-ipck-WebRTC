(function(){
  try {
    var lang=document.getElementById('langsel');
    if(lang) lang.addEventListener('change',function(){ if(this.value) location.href=this.value; });
  } catch(e){}
  try {
    var ck=document.getElementById('cookiebar'); if(!ck) return;
    function closeBar(){ if(ck && ck.parentNode) ck.parentNode.removeChild(ck); }
    function grant(v){
      try{ localStorage.setItem('dns-consent',v); }catch(e){}

      closeBar();
    }
    try{ if(localStorage.getItem('dns-consent')){ closeBar(); return; } }catch(e){}
    var acc=document.getElementById('caccept'), dec=document.getElementById('cdecline');
    if(acc) acc.addEventListener('click',function(e){ e.preventDefault(); grant('granted'); });
    if(dec) dec.addEventListener('click',function(e){ e.preventDefault(); grant('denied'); });
  } catch(e){}
})();