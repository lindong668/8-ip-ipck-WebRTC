(function(){var zh=location.pathname.indexOf('/zh/')===0||/^\/zh$/.test(location.pathname);
if(zh){document.getElementById('en404').hidden=true;document.getElementById('zh404').hidden=false;
document.documentElement.lang='zh-CN';document.title='页面不存在 | Doviren';
var b=document.querySelector('.hubbar .brand'),n=document.querySelector('.hubnav'),s=document.querySelector('.lang summary');
if(b)b.href='/zh/';if(n)n.innerHTML='<a href="/zh/tools/">在线工具</a><a href="/zh/nav/">导航目录</a><a href="/zh/network/">IP 查询</a><a href="/zh/dns/">DNS 查询</a><a href="/zh/lab/">实测实验室</a>';
if(s)s.textContent='中文 ▾';}
})();
