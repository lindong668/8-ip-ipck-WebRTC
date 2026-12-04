import fs from "node:fs";
const files=["assets/lab/aaaa-vs-a/index.html","assets/lab/mx-lookup/index.html","assets/lab/txt-records/index.html","assets/zh/lab/aaaa-vs-a/index.html","assets/zh/lab/mx-lookup/index.html","assets/zh/lab/txt-records/index.html"];
for(const f of files){
 const s=fs.readFileSync(f,"utf8");
 const m=s.match(/.{40}&lt;code&gt;[\s\S]{0,60}?&lt;\/code&gt;.{20}/);
 console.log("\n"+f+"\n  "+m[0].replace(/\s+/g," "));
}
