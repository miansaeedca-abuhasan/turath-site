// Owner 27-12-2026: Sahih Bukhari has complete Gujarati + Pashto layers (Urdu of that file NOT applied: owner will send a new file); UI languages gu / ps show them; no empty rows
const fs=require('fs');const {chromium}=require('playwright');
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));const B=A.find(e=>e.key==='bukhari');
let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
for(const L of ['gu','ps']){ck(B.langs.includes(L),L+' in langs');let n=0,emp=0;
 for(const f of B.files[L]){const t=fs.readFileSync('coll/'+f[2],'utf8');for(const x of JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')')))){if(x[1]&&x[1].trim())n++;else emp++}}
 ck(n>=7580&&!emp,L+' rows '+n+' empty '+emp)}
ck(B.secL.gu&&B.secL.gu.length===97&&B.secL.ps&&B.secL.ps.length===97,'section titles gu/ps');
(async()=>{const b=await chromium.launch();
for(const [L,re] of [['gu',/ઉન્હોં ને કહા/],['ps',/موږ ته حمیدي/]]){const p=await b.newPage({viewport:{width:420,height:900}});
 await p.addInitScript(l=>{localStorage.ui=l;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261227zs'},L);
 await p.goto('http://localhost:8765/#/s/bukhari/1');await p.waitForTimeout(3500);
 const t=await p.evaluate(()=>document.body.innerText);ck(re.test(t),L+' translation shown');
 ck(!/Revelation/.test(t.split('\n').slice(0,3).join(' ')),L+' section title translated')}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})()
