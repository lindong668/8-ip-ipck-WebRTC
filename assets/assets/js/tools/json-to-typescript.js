

function tsKey(k){return /^[A-Za-z_$][A-Za-z0-9_$]*$/.test(k)?k:JSON.stringify(k);}
function tsType(v,d){
  d=d||0;
  var ind=new Array(d+1).join('  '), ind2=new Array(d+2).join('  ');
  if(v===null)return 'null';
  if(Array.isArray(v)){return v.length?tsType(v[0],d)+'[]':'unknown[]';}
  var t=typeof v;
  if(t==='number')return 'number';
  if(t==='boolean')return 'boolean';
  if(t==='string')return 'string';
  if(t==='object'){
    var k=Object.keys(v);
    if(!k.length)return 'Record<string, unknown>';
    var s='{\n';
    for(var i=0;i<k.length;i++){s+=ind2+tsKey(k[i])+': '+tsType(v[k[i]],d+1)+';\n';}
    return s+ind+'}';
  }
  return 'unknown';
}
function tsGen(){
  var v=document.getElementById('tsIn').value.trim();
  var nm=(document.getElementById('tsName').value.trim()||'Root').replace(/[^A-Za-z0-9_]/g,'')||'Root';
  try{
    var o=JSON.parse(v);
    var body=tsType(o,0);
    var out;
    if(o!==null&&typeof o==='object'&&!Array.isArray(o)&&Object.keys(o).length){
      out='interface '+nm+' '+body+'\n';
    }else{
      out='type '+nm+' = '+body+';\n';
    }
    document.getElementById('tsOut').value=out;
  }catch(e){document.getElementById('tsOut').value='Invalid JSON: '+e.message;}
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('tsGen'==='grInit'){grAdd();grAdd();grAdd();}
    else if('tsGen'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('tsGen'&&typeof window['tsGen']==='function'){window['tsGen']();}
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){tsGen();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
})();
