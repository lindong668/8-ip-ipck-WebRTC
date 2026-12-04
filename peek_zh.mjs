import fs from "node:fs";
const s=fs.readFileSync("assets/zh/tools/unit-converter/index.html","utf8");
const main=(s.match(/<main[\s\S]*?<\/main>/i)||[""])[0];
const txt=main.replace(/<script[\s\S]*?<\/script>/gi," ").replace(/<[^>]+>/g,"\n").replace(/\n{2,}/g,"\n").trim();
console.log(txt.slice(0,2200));
