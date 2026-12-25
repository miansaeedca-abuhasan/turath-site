// Talkhis Hindi / Gujarati layers (owner files 24-12-2026): every checked hadith carries its layer text through localApi
const fs=require('fs');process.chdir(__dirname+'/..');
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [L,N] of [['hi',8],['gu',8]]){const lay={};global.TURATH_LANG=(l,d)=>Object.assign(lay,d);for(let i=1;i<=N;i++)eval(fs.readFileSync('data/'+L+i+'.js','utf8'));
 if(Object.keys(lay).length<16500){bad++;console.log('FAIL count',L,Object.keys(lay).length)}
 for(const n of [1,3,500,2500,6000,9000,13827,16000]){const p=await b.newPage();
  await p.addInitScript(l=>{localStorage.ui=l;localStorage.book='jami_'+l},L);
  await p.goto('http://localhost:8765/#/h/'+n);await p.waitForTimeout(1500);
  const r=await p.evaluate(async a=>{const r=await window.localApi('hadith/'+a[0]+'?book=jami_'+a[1]);return JSON.stringify((((r.content||{}).translation||{})[a[1]])||null)},[n,L]);
  const want=JSON.stringify((((lay[n]||{}).c||{}).translation)||null);
  if(r!==want||r==='null'){bad++;console.log('FAIL layer',L,n,r.slice(0,50),want.slice(0,50))}await p.close()}}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
