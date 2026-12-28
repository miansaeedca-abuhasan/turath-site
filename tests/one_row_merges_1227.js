// owner 27-12-2026: Muwatta (all languages on one row), Hadith Encyclopedia = mutafarriq + Nepali, Mishkat = Anwar al-Masabih (one row)
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));const K={};A.forEach(e=>K[e.key]=e);
for(const l of['fr','ta','id','rur','tr','de','bs'])ck(K.muwattaansar.langs.includes(l)&&K.muwattaansar.files[l],'muwatta '+l);
ck(K.mutafarriq.langs.includes('ne')&&K.mutafarriq.files.ne,'mutafarriq ne');ck(K.mutafarriq.ur==='حدیث انسائیکلوپیڈیا','name');
const ne=fs.readFileSync('coll/'+K.mutafarriq.files.ne[0][2],'utf8');ck(/\u0938\u0908\u0926 \u092c\u093f\u0928/.test(ne),'ne text of Saeed b. Musayyab hadith present');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1280,height:900},serviceWorkers:'block'});const p=await c.newPage();
 await p.addInitScript(()=>{try{localStorage.setItem('ui','ur');localStorage.setItem('newsSeen','20261227zk')}catch(e){}});
 await p.goto('http://localhost:8765/#/hb');await p.reload();await p.waitForFunction(()=>document.querySelectorAll('a.hbrow[data-k]').length>5,{timeout:60000}).catch(()=>{});await p.waitForTimeout(1500);
 const all=await p.$$eval('a.hbrow[data-k]',a=>a.map(x=>x.getAttribute('data-k')));
 for(const k of['malik','hadeethenc','anwarmasabihur'])ck(!all.includes(k),k+' hidden');
 for(const k of['muwattaansar','mutafarriq','mishkat'])ck(all.includes(k),k+' listed');
 await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
