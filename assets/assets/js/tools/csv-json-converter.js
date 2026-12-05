

function cjM(){
  var m=document.getElementById('cjM').value;
  document.getElementById('cjL1').textContent=m==='c2j'?'CSV':'JSON';
  document.getElementById('cjL2').textContent=m==='c2j'?'JSON':'CSV';
  var i=document.getElementById('cjIn'),o=document.getElementById('cjOut');
  var t=i.value;i.value=o.value;o.value=t;
  cjRun();
}
function cjSplit(line,d){
  var out=[],cur='',q=false;
  for(var i=0;i<line.length;i++){
    var c=line[i];
    if(c==='"'){
      if(q&&line[i+1]==='"'){cur+='"';i++;}
      else q=!q;
    }else if(c===d&&!q){out.push(cur);cur='';}
    else cur+=c;
  }
  out.push(cur);
  return out;
}
function cjRun(){
  var m=document.getElementById('cjM').value;
  var d=document.getElementById('cjDel').value;
  if(d==='\\t')d='\t';
  var raw=document.getElementById('cjIn').value;
  var o=document.getElementById('cjOut'),msg=document.getElementById('cjMsg');
  try{
    if(m==='c2j'){
      var lines=raw.replace(/\r/g,'').split('\n').filter(function(l){return l.trim();});
      if(!lines.length){o.value='';msg.innerHTML='';return;}
      var head=cjSplit(lines[0],d);
      var arr=[];
      for(var i=1;i<lines.length;i++){
        var cells=cjSplit(lines[i],d),obj={};
        head.forEach(function(h,k){obj[h]=cells[k]!==undefined?cells[k]:'';});
        arr.push(obj);
      }
      o.value=JSON.stringify(arr,null,2);
      msg.innerHTML='<div class="ok-t">'+arr.length+' row(s) parsed.</div>';
    }else{
      var data=JSON.parse(raw);
      if(!Array.isArray(data))throw new Error('JSON must be an array of objects');
      if(!data.length){o.value='';msg.innerHTML='';return;}
      var keys=Object.keys(data[0]);
      var rows=[keys.join(d)];
      data.forEach(function(r){
        rows.push(keys.map(function(k){
          var v=r[k]===undefined||r[k]===null?'':String(r[k]);
          return /["\n]/.test(v)||v.indexOf(d)>=0?'"'+v.replace(/"/g,'""')+'"':v;
        }).join(d));
      });
      o.value=rows.join('\n');
      msg.innerHTML='<div class="ok-t">'+data.length+' row(s) written.</div>';
    }
  }catch(e){msg.innerHTML='<div class="err-t">'+e.message+'</div>';}
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('cjRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('cjRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('cjRun'&&typeof window['cjRun']==='function'){window['cjRun']();}
  }catch(e){console.warn(e);}
});

try{cjRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('change',function(e){cjM();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('change',function(e){cjRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){cjRun();});}
el=document.querySelector('[data-h01="3"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
})();
