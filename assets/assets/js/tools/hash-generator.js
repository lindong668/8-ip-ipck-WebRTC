

function yMd5(s){
  function toUtf8(str){return unescape(encodeURIComponent(str));}
  s=toUtf8(s);
  var K=[0xd76aa478,0xe8c7b756,0x242070db,0xc1bdceee,0xf57c0faf,0x4787c62a,0xa8304613,0xfd469501,
    0x698098d8,0x8b44f7af,0xffff5bb1,0x895cd7be,0x6b901122,0xfd987193,0xa679438e,0x49b40821,
    0xf61e2562,0xc040b340,0x265e5a51,0xe9b6c7aa,0xd62f105d,0x02441453,0xd8a1e681,0xe7d3fbc8,
    0x21e1cde6,0xc33707d6,0xf4d50d87,0x455a14ed,0xa9e3e905,0xfcefa3f8,0x676f02d9,0x8d2a4c8a,
    0xfffa3942,0x8771f681,0x6d9d6122,0xfde5380c,0xa4beea44,0x4bdecfa9,0xf6bb4b60,0xbebfbc70,
    0x289b7ec6,0xeaa127fa,0xd4ef3085,0x04881d05,0xd9d4d039,0xe6db99e5,0x1fa27cf8,0xc4ac5665,
    0xf4292244,0x432aff97,0xab9423a7,0xfc93a039,0x655b59c3,0x8f0ccc92,0xffeff47d,0x85845dd1,
    0x6fa87e4f,0xfe2ce6e0,0xa3014314,0x4e0811a1,0xf7537e82,0xbd3af235,0x2ad7d2bb,0xeb86d391];
  var S=[7,12,17,22,7,12,17,22,7,12,17,22,7,12,17,22,5,9,14,20,5,9,14,20,5,9,14,20,5,9,14,20,
    4,11,16,23,4,11,16,23,4,11,16,23,4,11,16,23,6,10,15,21,6,10,15,21,6,10,15,21,6,10,15,21];
  function rol(x,c){return (x<<c)|(x>>>(32-c));}
  function add(a,b){var l=(a&0xffff)+(b&0xffff);var m=(a>>16)+(b>>16)+(l>>16);return (m<<16)|(l&0xffff);}
  var n=s.length, bytes=new Array((( n+8)>>6)+1)*1; var words=[];
  var msgLen=n*8;
  var blkCount=((( n+8)>>6)+1);
  var m=[];
  for(var i=0;i<blkCount*16;i++)m[i]=0;
  for(i=0;i<n;i++)m[i>>2]|=(s.charCodeAt(i)&0xff)<<((i%4)*8);
  m[n>>2]|=0x80<<((n%4)*8);
  m[blkCount*16-2]=msgLen>>>0;
  m[blkCount*16-1]=Math.floor(msgLen/4294967296);
  var a0=0x67452301,b0=0xefcdab89,c0=0x98badcfe,d0=0x10325476;
  for(i=0;i<blkCount;i++){
    var A=a0,B=b0,C=c0,D=d0;
    for(var j=0;j<64;j++){
      var F,g;
      if(j<16){F=(B&C)|((~B)&D);g=j;}
      else if(j<32){F=(D&B)|((~D)&C);g=(5*j+1)%16;}
      else if(j<48){F=B^C^D;g=(3*j+5)%16;}
      else {F=C^(B|(~D));g=(7*j)%16;}
      F=add(F,add(A,add(K[j],m[i*16+g])));
      A=D;D=C;C=B;B=add(B,rol(F,S[j]));
    }
    a0=add(a0,A);b0=add(b0,B);c0=add(c0,C);d0=add(d0,D);
  }
  function hex(x){var s='';for(var k=0;k<4;k++){var b=(x>>>(k*8))&0xff;s+=('0'+b.toString(16)).slice(-2);}return s;}
  return hex(a0)+hex(b0)+hex(c0)+hex(d0);
}
async function hCrypto(alg,str){
  var buf=new TextEncoder().encode(str);
  var d=await crypto.subtle.digest(alg,buf);
  return Array.from(new Uint8Array(d)).map(function(b){return b.toString(16).padStart(2,'0');}).join('');
}
async function hRun(){
  var v=document.getElementById('hIn').value;
  var box=document.getElementById('hOut');
  if(!v){box.innerHTML='<div class="err-t">Type something to hash.</div>';return;}
  box.innerHTML='<p class="note">Computing…</p>';
  var rows=[['MD5',yMd5(v)]];
  try{rows.push(['SHA-1',await hCrypto('SHA-1',v)]);}catch(e){}
  try{rows.push(['SHA-256',await hCrypto('SHA-256',v)]);}catch(e){}
  try{rows.push(['SHA-512',await hCrypto('SHA-512',v)]);}catch(e){}
  var h='<div class="out"><div class="panel-t" style="margin-bottom:10px">Checksums</div>';
  rows.forEach(function(r){
    h+='<div style="margin-bottom:13px"><div style="font-size:12px;font-weight:800;color:var(--muted);margin-bottom:4px">'+r[0]+'</div>'
      +'<div style="font-family:var(--mono);font-size:12.5px;word-break:break-all;background:var(--card-2);padding:9px 11px;border-radius:var(--r-sm);border:1px solid var(--border-soft)">'+r[1]+'</div></div>';
  });
  h+='</div>';
  box.innerHTML=h;
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('hRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('hRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    /* 首屏不预跑：空输入只会显示报错/假结果，等用户输入后由按钮触发 */
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){hRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){var t=document.getElementById(e.currentTarget.dataset.target);utilixoCopy((t&&(t.innerText||t.value))||'',e.currentTarget);});}
})();
