// Anwar al-Masabih (Urdu, Abdussalam Bastawi): 6273 hadith, 294 sections, opens on phone and desktop (owner file 26-11-2026)
const fs=require('fs'),{chromium,devices}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const rd=(k,l)=>fs.readdirSync('coll').filter(f=>f.startsWith(k+'_'+l+'_')).sort((a,b)=>+a.split('_')[2]-+b.split('_')[2]).flatMap(f=>{const s=fs.readFileSync('coll/'+f,'utf8');return JSON.parse(s.slice(s.indexOf(',[[')+1,s.lastIndexOf(')')))});
const ar=rd('anwarmasabihur','ar'),ur=rd('anwarmasabihur','ur');
ck(ar.length===6273&&ur.length===6273,'6273 rows ar/ur');
ck(ur.every((r,i)=>r[0]===i+1)&&ar.every((r,i)=>r[0]===i+1),'ids sequential');
ck(ur.every(r=>!/[A-Za-z@#$_]/.test(r[1].replace(/Stamach/g,''))),'no stray latin in translation');
ck(ur.every(r=>!/ﷺ|ؓ|ؒ|ؑ/.test(r[1]+(r[3]?(r[3].f||'')+(r[3].k||''):''))),'no symbols');

ck(ar.filter(r=>/[ً-ْ]/.test(r[1])).length>6000,'Arabic vocalised');
ck(ur.every(r=>r[1].length>3),'no empty translation');
const idx=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(idx.slice(idx.indexOf('COLLS(')+6,idx.lastIndexOf(')'))),E=A.find(e=>e.key==='anwarmasabihur');
ck(E&&E.count===6273&&E.sections.length===294&&E.sections[0][2]===1&&E.sections[293][3]===6273,'registered, 294 musnads');
ck(E.showpub&&/بستوی/.test(E.trn.ur)&&/قدوسیہ/.test(E.pub.ur),'translator, publisher');ck(E.heads.length===31&&E.vols.length===5,'31 kitabs, 5 volumes');ck(ur.filter(r=>r[3]&&r[3].k).length>5000,'takhrij present');ck(!ar.some(r=>r[0]!==2139&&r[0]!==3329&&/[پچگ]|\b(لوگ|چاند|پروردگار|مانگتا)\b/.test(r[1])),'no Urdu glosses in Arabic');
ck(A.indexOf(E)>=A.length-3,'among the newest books at the end (owner 26-11-2026)');
ck(/anwarmasabihur":13/.test(fs.readFileSync('index.html','utf8')),'HB_CAT');
ck(/anwarmasabihur/.test(fs.readFileSync('news.json','utf8')),'announced in card 20261201b');
(async()=>{const b=await chromium.launch();
for(const [name,o] of [['phone',{...devices['Pixel 5']}],['desktop',{viewport:{width:1280,height:900}}]]){
const c=await b.newContext({...o,serviceWorkers:'block'});const p=await c.newPage();
await p.addInitScript(()=>{try{localStorage.setItem('newsSeen','20261201b');localStorage.setItem('ui','ur')}catch(e){}});
const open=async(h,re)=>{await p.goto('http://localhost:8765/#'+h);await p.reload();await p.waitForFunction(r=>new RegExp(r).test(document.body.innerText),re,{timeout:40000}).catch(()=>{});return p.evaluate(()=>document.body.innerText)};
let t=await open('/s/anwarmasabihur/n/1','نیتوں');
ck(/نیتوں/.test(t),name+': hadith 1 opens');
t=await open('/s/anwarmasabihur/n/6273','6273');ck(/6273/.test(t),name+': hadith 6273 opens');
await c.close()}
await b.close();if(bad)process.exit(1);console.log('PASS anwar_masabih_full')})();
