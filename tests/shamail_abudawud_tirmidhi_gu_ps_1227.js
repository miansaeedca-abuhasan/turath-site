// owner 27-12-2026: Shamail, Abu Dawud, Tirmidhi have complete gu + ps layers
const fs=require('fs');const {chromium}=require('playwright');
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));
let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
for(const [K,N] of [['shamail',402],['abudawud',5272],['tirmidhi',3999],['nasai',5679],['ibnmajah',4333],['muwattaansar',1851],['darimi',3406],['sh9771',4849],['hakim',8780]]){const B=A.find(e=>e.key===K);
 for(const L of ['gu','ps']){ck(B.langs.includes(L),K+' '+L+' in langs');let n=0;
  for(const f of B.files[L]){const t=fs.readFileSync('coll/'+f[2],'utf8');for(const x of JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')')))){if(x[1]&&x[1].trim())n++}}
  ck(n>=N-5,K+' '+L+' rows '+n)}}
for(const K of ['muslim','abudawud','tirmidhi','shamail','nasai','ibnmajah','muwattaansar']){const B=A.find(e=>e.key===K);for(const L of ['gu','ps']){const v=(B.secL[L]||[]).filter(x=>x);ck(v.length>=B.sections.filter(x=>x[0]>0).length-1,K+' '+L+' titles '+v.length);ck(L!=='ps'||!/احکام و مسائل/.test(v.join('')),K+' ps titles are Pashto')}}
for(const K of ['darimi','sh9771','hakim']){const B=A.find(e=>e.key===K);for(const L of ['hi','rur']){ck(B.langs.includes(L),K+' '+L+' in langs');let n=0;for(const f of B.files[L]){const t=fs.readFileSync('coll/'+f[2],'utf8');for(const x of JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')')))){if(x[1]&&x[1].trim())n++}}ck(n>=(K==='darimi'?3400:4840),K+' '+L+' rows '+n)}}
const ibn=fs.readdirSync('coll').filter(f=>f.startsWith('ibnmajah_ur_27_')).map(f=>fs.readFileSync('coll/'+f,'utf8')).join('');
ck(/عطاء رحمہ اللہ/.test(ibn)&&!/عطاء رضی اللہ عنہ/.test(ibn),'Ata is tabi\'i');
(async()=>{const b=await chromium.launch();
for(const [L,K] of [['gu','shamail'],['ps','abudawud'],['gu','tirmidhi']]){const p=await b.newPage({viewport:{width:420,height:800}});
 await p.addInitScript(l=>{localStorage.ui=l;localStorage.rptnote_force='';localStorage.setItem('rptnote_'+l,'1');localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261227zm'},L);
 await p.goto('http://localhost:8765/#/s/'+K+'/n/5');await p.waitForTimeout(3500);
 const t=await p.evaluate(()=>document.body.innerText);ck(L==='gu'?(t.match(/[\u0A80-\u0AFF]/g)||[]).length>300:/[\u0600-\u06FF]{3}/.test(t)&&/رضي الله/.test(t),K+' '+L+' shown')}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})()
