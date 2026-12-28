// 28-12-2026: Nepali layer (ne) of 11 hadith books: registry langs/files, counts equal the owner's files, text shows in the Nepali UI and as a chip in the Urdu UI, news card
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const EXP={bukhari:7579,muslim:7610,tirmidhi:3999,shamail:402,darimi:3406,sh9771:4849,ibnmajah:4338,muwattaansar:1851,nasai:5679,abudawud:5272,hakim:8815};
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));const B={};A.forEach(e=>B[e.key]=e);
for(const k in EXP){const e=B[k];ck(e&&e.langs.includes('ne')&&e.files.ne&&e.files.ne.length>0,k+' registry ne');
 if(e&&e.files.ne){let n=0;for(const f of e.files.ne){const t=fs.readFileSync('coll/'+f[2],'utf8');const m=JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')')));n+=m.filter(r=>r[1]&&r[1].trim()).length;ck(m.every(r=>!r[1]||/[\u0900-\u097F]/.test(r[1])),k+' Devanagari rows')}ck(n===EXP[k],k+' count '+n+' vs '+EXP[k])}}
const nw=JSON.parse(fs.readFileSync('news.json','utf8')).find(c=>c.id==='20261228f');ck(nw&&nw.i.en.length===11&&nw.t.ur==='نئی کتب: نیپالی ترجمہ','news card');
const N27=JSON.parse(fs.readFileSync('news.json','utf8')).find(c=>c.id==='20261227n');ck(!/[\u0900-\u097F]/.test(N27.t.ru+N27.t.ta+N27.t.fa+N27.t.de),'Nepali Talkhis heading has no Devanagari inside other UIs');
(async()=>{const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:412,height:900}});
 await p.addInitScript(()=>{localStorage.ui='ne';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261228f'});
 await p.goto('http://localhost:8765/#/s/bukhari/1');await p.waitForTimeout(6000);
 const t=await p.evaluate(()=>document.body.innerText);ck(/हामीलाई हुमैदीले/.test(t),'Bukhari 1 shows the Nepali text in the Nepali UI');
 await p.close();
 const q=await b.newPage({viewport:{width:412,height:900}});
 await q.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261228f'});
 await q.goto('http://localhost:8765/#/s/muslim/1');await q.waitForSelector('.lchips .chip',{timeout:30000}).catch(()=>{});await q.waitForTimeout(2500);
 const ch=await q.evaluate(()=>[...document.querySelectorAll('.lchips .chip,.lchips button,.lpanel button')].map(x=>x.textContent));ck(ch.some(x=>x.includes('نیپالی')),'Urdu UI has a Nepali chip: '+ch.join('|'));
 await b.close();if(bad)process.exit(1);console.log('OK nepali_books_1228')})();
