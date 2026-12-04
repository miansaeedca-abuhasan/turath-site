// Muhaddithin-e-Andalus (andulusur): registry, rows, notes, headings, tile (owner 27-11-2026)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/');await p.waitForTimeout(3500);
let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const tiles=await p.evaluate(()=>[...document.querySelectorAll('.tiles a,.tiles .tile')].map(x=>x.getAttribute('href')+'|'+(x.textContent||'').trim()));
ok(tiles.some(t=>t.startsWith('#/sec/tazkira|')&&t.includes('تذکرہ مشاہیر')),'tile');
const i=tiles.findIndex(t=>t.startsWith('#/tp'));ok(i>=0&&tiles[i+1].startsWith('#/sec/tazkira'),'tile stands right after topics tile (owner 28-11-2026)');
const fs=require('fs'),reg=fs.readFileSync(__dirname+'/../coll/index.js','utf8'),A=JSON.parse(reg.slice(reg.indexOf('COLLS(')+6,reg.lastIndexOf(')'))),E=A.find(e=>e.key==='andulusur');
ok(E&&E.count===259&&E.sections.length===13&&E.sections[0][1]==='مصنفہ کا تعارف'&&E.sections[12][1]==='مصادر و مراجع','registry');
ok(A.map(e=>e.key).indexOf('andulusur')>A.length-40,'registry end');
const f=E.files.ur[0][2],t=fs.readFileSync(__dirname+'/../coll/'+f,'utf8');
ok(/\[1,"§مصنفہ کا تعارف/.test(t)&&t.includes('جمیلہ شوکت'),'author intro first row');
ok(!/\\"/.test(t),'no straight quotes');
let heads=0;E.files.ur.forEach(x=>{heads+=(fs.readFileSync(__dirname+'/../coll/'+x[2],'utf8').match(/\\n§|\[\d+,"§/g)||[]).length});ok(heads>=200,'headings '+heads);
ok(/tazkira:\['muhaddithmadinaur','andulusur'/.test(fs.readFileSync(__dirname+'/../index.html','utf8')),'SEC_KEYS');
await p.goto('http://localhost:8765/index.html#/sec/tazkira');await p.waitForTimeout(2500);
ok(await p.locator('a[href="#/s/andulusur"]').count()===1,'folder lists the book');
// copy/share footer names THIS book (not Talkhis) and the headings match the printed contents
await p.goto('http://localhost:8765/index.html#/s/andulusur/1');await p.waitForTimeout(3000);
const ref=await p.evaluate(()=>{const t=document.getElementById('t2');return t&&t.textContent.trim()});ok(ref&&ref.includes('محدثین اندلس'),'book name in page bar '+ref);
const src=fs.readFileSync(__dirname+'/../index.html','utf8');ok(src.includes("if(/^#\\/s\\//.test(location.hash)){var t2=document.getElementById('t2')"),'refText uses the open book name');
ok(!/ڈاکٹر صاحب کی/.test(t),'author is «صاحبہ»');
let hh=0;E.files.ur.forEach(x=>{hh+=(fs.readFileSync(__dirname+'/../coll/'+x[2],'utf8').match(/\\n§|\[\d+,"§/g)||[]).length});ok(hh>=205&&hh<=235,'headings '+hh);
await p.goto('http://localhost:8765/index.html#/hb');await p.waitForSelector('.hbrow',{timeout:30000});await p.waitForTimeout(5000);
const inList=await p.evaluate(()=>[...document.querySelectorAll('#list a')].some(a=>/محدثین اندلس/.test(a.textContent)));ok(!inList,'Andalus book is NOT in the main hadith list');
await b.close();console.log(bad?'FAILED':'OK andulus_book');process.exit(bad?1:0)})();
