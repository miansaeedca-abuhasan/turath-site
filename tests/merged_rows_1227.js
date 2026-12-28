// owner 27-12-2026: one work = one row. Muwatta (Ansar + Malik), Hadith Encyclopedia (+ HadeethEnc Nepali), Mishkat (+ Anwar al-Masabih) each ONE row; Nepali translation lives inside the Hadith Encyclopedia
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const ui of['ur','en']){const c=await b.newContext({viewport:{width:1280,height:900},serviceWorkers:'block'});const p=await c.newPage();
 await p.addInitScript(u=>{try{localStorage.setItem('ui',u);localStorage.setItem('newsSeen','20261227zi')}catch(e){}},ui);
 await p.goto('http://localhost:8765/#/hb');await p.waitForTimeout(6000);
 const keys=await p.evaluate(()=>[...document.querySelectorAll('a.hbrow[data-k]')].map(a=>a.dataset.k));
 ck(keys.includes('muwattaansar')&&!keys.includes('malik'),ui+': Muwatta one row');
 ck(keys.includes('mishkat')&&!keys.includes('anwarmasabihur'),ui+': Mishkat one row');
 ck(keys.includes('mutafarriq'),ui+': Hadith Encyclopedia listed');ck(keys.includes('lulumarjan')&&!keys.includes('lulu'),ui+': Lulu one row');ck(!keys.includes('hadeethenc'),ui+': HadeethEnc row hidden');
 await c.close()}
const c=await b.newContext({serviceWorkers:'block'});const p=await c.newPage();
await p.goto('http://localhost:8765/');
const r=await p.evaluate(async()=>{const s=await (await fetch('coll/index.js')).text();return s});
const reg=JSON.parse(r.slice(r.indexOf('(')+1,r.lastIndexOf(')')));const m=reg.find(x=>x.key==='mutafarriq');
ck(m.ur==='حدیث انسائیکلوپیڈیا','Urdu name');ck(m.langs.includes('ne')&&m.files.ne.length>0,'Nepali layer in the merged book');
ck(reg.find(x=>x.key==='bulughsaada').ur==='سعادتوں کا سفر','Saadat name');
const L=reg.find(x=>x.key==='lulumarjan');ck(L.langs.includes('en')&&L.langs.includes('ur'),'Lulu has English and Urdu');
const f=L.files.en;const t=await p.evaluate(async n=>{const x=await (await fetch('coll/'+n)).text();return x},f[0][2]);const t2=await p.evaluate(async n=>(await (await fetch('coll/'+n)).text()),f.find(z=>z[0]<=950&&z[1]>=950)[2]);
ck(/The Prophet/.test(t)&&/Zainab bint Jahsh/.test(t2),'Lulu English rows (1 and 950)');
const spots=[[1082,'common slave'],[1083,'jointly possessed'],[1469,'best of the Ansar'],[1469,'Tabuk'],[1519,'Harra'],[1587,'drew lots']];
for(const[id,w] of spots){const fi=f.find(z=>z[0]<=id&&z[1]>=id);const txt=await p.evaluate(async n=>(await (await fetch('coll/'+n)).text()),fi[2]);const m=txt.match(new RegExp('\\['+id+',"((?:[^"\\\\]|\\\\.)*)"'));ck(m&&m[1].includes(w),'Lulu en row '+id+' has '+w);}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
