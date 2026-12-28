// owner 27-12-2026: Sahih Muslim has complete gu + ps layers
const fs=require('fs');const {chromium}=require('playwright');
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));const B=A.find(e=>e.key==='muslim');
let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
for(const L of ['gu','ps']){ck(B.langs.includes(L),L+' in langs');let n=0,emp=0;
 for(const f of B.files[L]){const t=fs.readFileSync('coll/'+f[2],'utf8');for(const x of JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')')))){if(x[1]&&x[1].trim())n++;else emp++}}
 ck(n>=7610&&!emp,L+' rows '+n+' empty '+emp)}
(async()=>{const b=await chromium.launch();
for(const [L,re] of [['gu',/શુઅબા ને ઉબૈદ બિન હસન/],['ps',/موږ ته محمد بن مثنى او ابن بشار/]]){const p=await b.newPage({viewport:{width:420,height:900}});
 await p.addInitScript(l=>{localStorage.ui=l;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261227zi'},L);
 await p.goto('http://localhost:8765/#/s/muslim/n/1000');await p.waitForTimeout(3500);
 const t=await p.evaluate(()=>document.body.innerText);ck(re.test(t),L+' translation shown')}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})()
