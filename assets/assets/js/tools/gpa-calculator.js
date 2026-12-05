

var gpN=0;
var GP_SCALE=[['A+',4.0],['A',4.0],['A-',3.7],['B+',3.3],['B',3.0],['B-',2.7],['C+',2.3],['C',2.0],['C-',1.7],['D+',1.3],['D',1.0],['F',0.0]];
function gpAdd(){
  var box=document.getElementById('gpRows');
  var d=document.createElement('div');
  d.className='row';
  var opts=GP_SCALE.map(function(g){return '<option value="'+g[1]+'">'+g[0]+'</option>';}).join('');
  d.innerHTML='<div class="fld"><label>Grade</label><select>'+opts+'</select></div>'
    +'<div class="fld"><label>Credits</label><input type="number" value="3"></div>'
    +'<div class="fld" style="flex:0 0 auto;min-width:auto"><label>&nbsp;</label><button class="btn-o">✕</button></div>';
  var __h01Sel=d.querySelector('select');if(__h01Sel){__h01Sel.addEventListener('change',function(){gpRun();});}
  var __h01Del=d.querySelector('button');if(__h01Del){__h01Del.addEventListener('click',function(e){e.currentTarget.closest('.row').remove();gpRun();});}
  box.appendChild(d);gpRun();
}
function gpRun(){
  var rows=document.querySelectorAll('#gpRows .row');
  var pts=0,cred=0;
  rows.forEach(function(r){
    var g=parseFloat(r.querySelector('select').value)||0;
    var c=parseFloat(r.querySelector('input').value)||0;
    pts+=g*c;cred+=c;
  });
  var pg=parseFloat(document.getElementById('gpPrev').value);
  var pc=parseFloat(document.getElementById('gpPrevC').value);
  var cum=null;
  if(!isNaN(pg)&&!isNaN(pc)&&pc>0){
    cum=(pts+pg*pc)/(cred+pc);
  }
  var o=document.getElementById('gpOut'),s=document.getElementById('gpSub');
  if(!cred){o.textContent='—';s.textContent='Add at least one course.';return;}
  var gpa=pts/cred;
  o.textContent=gpa.toFixed(2);
  s.textContent='This term: '+cred+' credits';
  if(cum!==null)s.textContent+=' · Cumulative: '+cum.toFixed(2)+' over '+(cred+pc)+' credits';
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('gpInit'==='grInit'){grAdd();grAdd();grAdd();}
    else if('gpInit'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('gpInit'&&typeof window['gpInit']==='function'){window['gpInit']();}
  }catch(e){console.warn(e);}
});

try{gpRun();}catch(e){}

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){gpAdd();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){gpRun();});}
el=document.querySelector('[data-h01="2"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).textContent,e.currentTarget);});}
})();
