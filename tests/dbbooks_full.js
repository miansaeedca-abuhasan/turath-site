// 04-12-2026: 11 books from the owner's .db files
const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const s=fs.readFileSync('coll/index.js','utf8'),R=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));
const K=['haqooqmustafaur','akhlaqnabviur','fazailsahabaahlbaitur','usmansallabiur','umarsallabiur','hassansallabiur','barresagheerawwaliyaturur','darulhadithrahmaniaur','hamaraaslafur','ghaznawikhandanur','mubarakpuritazkiraur'];
const h=fs.readFileSync('index.html','utf8'),off=fs.readFileSync('offline.json','utf8');
for(const k of K){const e=R.find(x=>x.key===k);ck(e,k+' registered');if(!e)continue;ck(e.count>0&&e.sections.length>0,k+' rows/sections');ck(h.includes("'"+k+"'"),k+' in index.html');ck(off.includes('"c_'+k+'"'),k+' offline');
 for(const f of e.files.ur){const t=fs.readFileSync('coll/'+f[2],'utf8');ck(!/[\u0000-\u0008]/.test(t),k+' control chars');}}
ck(h.includes('20261204a'),'news card');
console.log(bad?'FAILED':'PASS dbbooks_full');process.exit(bad?1:0)
