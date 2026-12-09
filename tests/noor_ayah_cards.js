// owner 09-12-2026: Tafsir Noor al-Huda shows the ayah(s) being explained in a framed verse card (surah · ayah range) above their translation; a surah/ayah jump box opens the ayah's tafsir; coverage of the ayah index
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{
const f=fs.readdirSync('coll/ny').find(x=>/^tafsirnoor_ay_/.test(x));const t=fs.readFileSync('coll/ny/'+f,'utf8');const D=JSON.parse(t.slice(t.indexOf('(')+1,t.lastIndexOf(')')));
const m=fs.readFileSync('quran/meta.js','utf8');const M=JSON.parse(m.slice(m.indexOf('(')+1,m.lastIndexOf(')'))).surahs;let tot=0,cov=0;const C={};
for(const r in D.d)for(const [i,s,a0,a1] of D.d[r]){C[s]=C[s]||new Set();for(let a=a0;a<=a1;a++)C[s].add(a)}
for(let s=1;s<=114;s++){tot+=M[s-1][4];cov+=(C[s]||new Set()).size}
ck(D.n.length===114,'114 surah names');ck(cov/tot>0.99,'index covers >99% of the ayat ('+cov+'/'+tot+')');
const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:420,height:900}})).newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsSeen='99999999z';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/index.html#/s/tafsirnoor/n/23');await p.waitForSelector('.nay',{timeout:15000});
ck(await p.$eval('.nay .nayl',e=>/الفاتحۃ|الفاتحة/.test(e.textContent)&&/۱–۲/.test(e.textContent)),'row 23: card labelled surah al-Fatiha, ayah ۱–۲ (Urdu digits)');
ck(await p.$$eval('.nay>p',a=>a.length===2),'card holds the verse and its translation');
await p.goto('http://localhost:8765/index.html#/s/tafsirnoor?idx');await p.waitForSelector('.nayj select option',{state:'attached',timeout:15000});
ck(await p.$$eval('.nayj select option',a=>a.length===114),'jump box lists 114 surahs');
await p.selectOption('.nayj select','2');await p.fill('.nayj input','255');await p.click('.nayj .nayjg');
await p.waitForSelector('.nay',{timeout:15000});await p.waitForTimeout(500);
ck(await p.$$eval('.nay',a=>a.some(x=>+x.dataset.s===2&&+x.dataset.a0<=255&&255<=+x.dataset.a1)),'2:255 opens a row holding that ayah card');
ck(await p.evaluate(()=>location.hash.startsWith('#/s/tafsirnoor/n/')),'jump goes to the single row page');
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad)})();
