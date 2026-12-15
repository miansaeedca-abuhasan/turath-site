// owner 15-12-2026: takhrij of seerah/fazail/fitan ends «).» and never a reversed «(»
const fs=require('fs');const idx=fs.readFileSync('coll/index.js','utf8');let bad=0,n=0;
for(const k of ['seerah','fazail','fitan'])for(const f of fs.readdirSync('coll').filter(x=>new RegExp('^'+k+'_[a-z]{2}_\\d+_[0-9a-f]{6}\\.js$').test(x)&&idx.includes(x))){
 const t=fs.readFileSync('coll/'+f,'utf8');const rows=JSON.parse(t.slice(t.indexOf('[['),t.lastIndexOf(']')+1));
 for(const r of rows){if(typeof r[2]!=='string'||!/\([0-9٠-٩۰-۹]/.test(r[2]))continue;n++;
  const c=r[2].replace(/[\s]+$/,'');if(/[0-9٠-٩۰-۹]\($/.test(c)||/\)$/.test(c)){bad++;if(bad<4)console.log(f,r[0],r[2].slice(-40));}}}
console.log(n,'checked');console.log(bad?'FAIL '+bad:'OK');process.exit(bad?1:0);
