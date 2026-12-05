

function dRun(){
  var a=document.getElementById('dA').value, b=document.getElementById('dB').value;
  var U={"orig": "Original text", "changed": "Changed text", "title": "Character-level diff", "add": "Added", "dele": "Removed", "same": "Unchanged", "unit": "characters", "hint": "Red = removed from the original, green = added in the changed version."};
  var A=Array.from(a), B=Array.from(b);
  var n=A.length,m=B.length;
  /* O(n*m) LCS; cap length to avoid freezing */
  var LIM=4000;
  var ops=[];
  if(n*m>LIM*LIM){
    ops=[{t:'del',v:a},{t:'add',v:b}];
  }else{
    var dp=new Array(n+1);
    for(var i=0;i<=n;i++){dp[i]=new Uint16Array(m+1);}
    for(var i=n-1;i>=0;i--){
      for(var j=m-1;j>=0;j--){
        dp[i][j]=A[i]===B[j]?dp[i+1][j+1]+1:Math.max(dp[i+1][j],dp[i][j+1]);
      }
    }
    var i=0,j=0,cur=null;
    function push(t,ch){
      if(cur&&cur.t===t)cur.v+=ch; else {cur={t:t,v:ch};ops.push(cur);}
    }
    while(i<n&&j<m){
      if(A[i]===B[j]){push('same',A[i]);i++;j++;}
      else if(dp[i+1][j]>=dp[i][j+1]){push('del',A[i]);i++;}
      else{push('add',B[j]);j++;}
    }
    while(i<n){push('del',A[i]);i++;}
    while(j<m){push('add',B[j]);j++;}
  }
  var add=0,del=0,same=0;
  ops.forEach(function(o){if(o.t==='add')add+=Array.from(o.v).length;
    else if(o.t==='del')del+=Array.from(o.v).length; else same+=Array.from(o.v).length;});
  function esc(s){return (s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
  function block(title,titleCls,ops,keep,mark){
    var h='<div style="margin-bottom:14px"><div class="panel-t" style="'+titleCls+'">'+title+'</div>';
    h+='<div style="font-family:var(--mono);font-size:13px;line-height:1.9;white-space:pre-wrap;word-break:break-word;padding:10px 12px;border:1px solid var(--bd,rgba(127,127,127,.25));border-radius:9px">';
    ops.forEach(function(o){
      var v=esc(o.v);
      if(o.t==='same')h+=v;
      else if(o.t===keep)h+=mark(v);
    });
    h+='</div></div>';
    return h;
  }
  var red=function(v){return '<del style="background:rgba(239,68,68,.28);color:inherit;text-decoration:line-through;border-radius:3px;padding:0 2px">'+v+'</del>';};
  var green=function(v){return '<ins style="background:rgba(16,185,129,.30);color:inherit;text-decoration:none;border-radius:3px;padding:0 2px;font-weight:700">'+v+'</ins>';};
  var h='<div class="panel"><div class="panel-t">'+U.title+'</div>';
  h+=block(U.orig,'',ops,'del',red);
  h+=block(U.changed,'',ops,'add',green);
  h+='<div class="res-grid" style="margin-top:14px">'
   +'<div class="res-cell"><div class="k">'+U.add+'</div><div class="v" style="color:var(--ok)">'+add+' '+U.unit+'</div></div>'
   +'<div class="res-cell"><div class="k">'+U.dele+'</div><div class="v" style="color:var(--err)">'+del+' '+U.unit+'</div></div>'
   +'<div class="res-cell"><div class="k">'+U.same+'</div><div class="v">'+same+' '+U.unit+'</div></div></div>';
  h+='<p class="note">'+U.hint+'</p></div>';
  document.getElementById('dOut').innerHTML=h;
}
function esc2(s){return (s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
document.addEventListener('DOMContentLoaded',function(){try{dRun();}catch(e){}});


/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){dRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy((document.getElementById(e.currentTarget.dataset.target)||{}).innerText||'' , e.currentTarget);});}
})();
