

function yjM(){
  var m=document.getElementById('yjM').value;
  document.getElementById('yjL1').textContent=m==='y2j'?'YAML':'JSON';
  document.getElementById('yjL2').textContent=m==='y2j'?'JSON':'YAML';
  var i=document.getElementById('yjIn'),o=document.getElementById('yjOut');
  var t=i.value;i.value=o.value;o.value=t;
  yjRun();
}
function yjScalar(s){
  s=s.trim();
  if(/^".*"$/.test(s)||/^'.*'$/.test(s))return s.slice(1,-1);
  if(s===''||s==='null'||s==='~')return null;
  if(s==='true')return true;
  if(s==='false')return false;
  if(/^-?\d+$/.test(s))return parseInt(s,10);
  if(/^-?\d*\.\d+$/.test(s))return parseFloat(s);
  return s;
}
function yjIsList(lines,i,indent){
  if(i>=lines.length)return false;
  var n=lines[i];
  var m=n.match(/^(\s*)-\s?(.*)$/);
  return !!m&&m[1].length===indent;
}
function yjParse(lines,i,indent){
  var isList=yjIsList(lines,i,indent);
  if(isList){
    var arr=[];
    while(i<lines.length){
      var m=lines[i].match(/^(\s*)-\s?(.*)$/);
      if(!m||+m[1].length!==indent)break;
      var rest=m[2];
      if(rest===''){
        var sub=yjParse(lines,i+1,indent+2);
        arr.push(sub.v);i=sub.i;
      }else if(/^[^\s:]+:\s*$/.test(rest)){
        var sub2=yjParse(lines,i+1,indent+2);
        var o={};o[rest.replace(/:$/,'')]=sub2.v;
        arr.push(o);i=sub2.i;
      }else{arr.push(yjScalar(rest));i++;}
    }
    return {v:arr,i:i};
  }
  var obj={};
  while(i<lines.length){
    var l=lines[i];
    if(!l.trim()||/^\s*#/.test(l)){i++;continue;}
    var m2=l.match(/^(\s*)([^:]+):\s*(.*)$/);
    if(!m2)break;
    var ind=m2[1].length;
    if(ind<indent)break;
    if(ind>indent)break;
    var key=m2[2].trim(),val=m2[3];
    if(val===''){
      var sub3=yjParse(lines,i+1,indent+2);
      obj[key]=sub3.v;i=sub3.i;
    }else{obj[key]=yjScalar(val);i++;}
  }
  return {v:obj,i:i};
}
function yjToText(v,indent){
  indent=indent||0;
  var pad=' '.repeat(indent);
  if(Array.isArray(v)){
    return v.map(function(x){
      if(x&&typeof x==='object'){
        var inner=yjToText(x,indent+2);
        return pad+'- '+inner.replace(new RegExp('^\\s{'+ (indent+2) +'}'),'').trim();
      }
      return pad+'- '+String(x===null?'null':x);
    }).join('\n');
  }
  if(v&&typeof v==='object'){
    return Object.keys(v).map(function(k){
      var x=v[k];
      if(x&&typeof x==='object'&&(Array.isArray(x)?x.length:Object.keys(x).length)){
        return pad+k+':\n'+yjToText(x,indent+2);
      }
      return pad+k+': '+(x===null?'null':String(x));
    }).join('\n');
  }
  return pad+String(v);
}
function yjRun(){
  var m=document.getElementById('yjM').value;
  var raw=document.getElementById('yjIn').value;
  var o=document.getElementById('yjOut'),msg=document.getElementById('yjMsg');
  try{
    if(m==='y2j'){
      var lines=raw.replace(/\r/g,'').split('\n');
      var r=yjParse(lines,0,0);
      o.value=JSON.stringify(r.v,null,2);
      msg.innerHTML='<div class="ok-t">Parsed to JSON.</div>';
    }else{
      var d=JSON.parse(raw);
      o.value=yjToText(d,0);
      msg.innerHTML='<div class="ok-t">Written as YAML.</div>';
    }
  }catch(e){msg.innerHTML='<div class="err-t">'+e.message+'</div>';}
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('yjRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('yjRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('yjRun'&&typeof window['yjRun']==='function'){window['yjRun']();}
  }catch(e){console.warn(e);}
});

try{yjRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){yjM();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){yjRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
})();
