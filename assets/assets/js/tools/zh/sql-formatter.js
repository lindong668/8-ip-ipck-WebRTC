

var QKW=['SELECT','FROM','WHERE','AND','OR','GROUP BY','ORDER BY','HAVING','LIMIT','OFFSET','INSERT INTO','VALUES','UPDATE','SET','DELETE FROM','LEFT JOIN','RIGHT JOIN','INNER JOIN','OUTER JOIN','JOIN','ON','UNION ALL','UNION','CREATE TABLE','ALTER TABLE','DROP TABLE','AS','DISTINCT','CASE','WHEN','THEN','ELSE','END','IN','NOT','NULL','IS','LIKE','BETWEEN','ASC','DESC','COUNT','SUM','AVG','MIN','MAX'];
function qRun(){
  var raw=document.getElementById('qIn').value;
  raw=raw.replace(/--[^\n]*/g,'').replace(/\s+/g,' ').trim();
  /* keep quoted strings intact: only code segments get keyword/comma breaks */
  var parts=raw.split(/('(?:''|[^'])*'|"[^"]*"|`[^`]*`)/g);
  var s='';
  for(var i=0;i<parts.length;i+=2){
    var code=parts[i];
    QKW.forEach(function(k){
      var re=new RegExp('\\b'+k.replace(/ /g,'\\s+')+'\\b','gi');
      code=code.replace(re,function(m0){return '\n'+k+' ';});
    });
    code=code.replace(/,/g,',\n  ');
    s+=code+(parts[i+1]||'');
  }
  var lines=s.split('\n').map(function(l){return l.trim();}).filter(Boolean);
  var out=[],indent=0;
  lines.forEach(function(l){
    if(/^(SELECT|FROM|WHERE|GROUP BY|ORDER BY|HAVING|LIMIT|OFFSET)$/.test(l)){
      out.push(l);
      if(l==='SELECT')indent=2;else indent=1;
    }else if(/^(AND|OR)$/.test(l)){
      out.push('  '+l+' ');
    }else{
      out.push(' '.repeat(indent)+l);
    }
  });
  document.getElementById('qOut').value=out.join('\n');
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if('qRun'==='grInit'){grAdd();grAdd();grAdd();}
    else if('qRun'==='gpInit'){gpAdd();gpAdd();gpAdd();}
    else if('qRun'&&typeof window['qRun']==='function'){window['qRun']();}
  }catch(e){console.warn(e);}
});

/* [v1.61 H01] Inline event attributes converted to addEventListener bindings. */
(function(){var el;
el=document.querySelector('[data-h01="0"]');if(el){el.addEventListener('click',function(e){qRun();});}
el=document.querySelector('[data-h01="1"]');if(el){el.addEventListener('click',function(e){utilixoCopy(document.getElementById(e.currentTarget.dataset.target).value,e.currentTarget);});}
})();
