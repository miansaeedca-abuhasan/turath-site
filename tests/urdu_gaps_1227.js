// Owner 27-12-2026: Urdu rows that were missing although his DB files hold them (Bukhari, Muslim, Nasai, Ibn Majah) are filled.
const fs=require('fs');
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));
const K={};A.forEach(e=>K[e.key]=e);
function rows(k){const r={};for(const f of K[k].files.ur){const t=fs.readFileSync('coll/'+f[2],'utf8');const j=JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')')));j.forEach(x=>r[x[0]]=x)}return r}
let bad=0;const ck=(c,m)=>{if(!c){console.log('FAIL',m);bad=1}};
const spots={bukhari:[409,411,436],muslim:[225,390,709],nasai:[3966,3967],ibnmajah:[2957]};
const minRows={bukhari:7490,muslim:7570,nasai:5670,ibnmajah:4335};
for(const k in spots){const r=rows(k);ck(Object.keys(r).length>=minRows[k],k+' row count '+Object.keys(r).length);
 for(const i of spots[k]){ck(r[i]&&r[i][1]&&r[i][1].length>20,k+' '+i+' has Urdu');
  if(r[i]){ck(!/[\ufdfa\ufddc\ufde4\ufde2\ufdeb]/.test(r[i][1]),k+' '+i+' no DB glyphs');ck(!/ﷺ/.test(r[i][1]),k+' '+i+' no ﷺ')}}}
console.log(bad?'FAILED':'OK');process.exit(bad)
