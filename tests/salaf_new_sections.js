// owner 07-12-2026: persons that had no section in the base list get a new section (911+) and stand in the box given by `grp`
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:420,height:900}})).newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsSeen='99999999z';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/index.html#/s/siyar?idx');await p.waitForSelector('.sy-box');
await p.evaluate(()=>{document.querySelectorAll('.sy-box')[1].open=true});await p.waitForSelector('.sy-box[open] a.srow2');
ck(await p.$$eval('.sy-box[open] a.srow2',a=>a.some(x=>x.getAttribute('href').endsWith('/911'))),'sec 911 (Silah b. Ashyam) is in the Tabi\'un box');
ck(await p.$$eval('.sy-box:nth-of-type(3) a.srow2, .sy-box:nth-of-type(4) a.srow2',a=>!a.some(x=>x.getAttribute('href').endsWith('/911'))),'not in the other boxes');
await p.goto('http://localhost:8765/index.html#/s/siyar/911');await p.waitForSelector('.siybox, .bkitem, .card',{timeout:8000});await p.waitForTimeout(1500);
const t=await p.evaluate(()=>document.body.innerText);
ck(/صلہ بن اشیم/.test(t)&&/جہاد اور شہادت/.test(t),'person page shows his biography');
for(const [id,w] of [[912,/صنابحی/],[913,/ہدیر/],[915,/ابو امامہ/],[917,/محمود بن لبید/],[918,/ابو عسیب/],[919,/ابی طلحہ/],[920,/ہشام/],[921,/طارق/],[922,/ام کلثوم/],[923,/صفیہ بنت شیبہ/],[924,/یوسف بن عبداللہ/],[925,/ابن عکیم|عبداللہ بن عکیم/],[926,/عبیداللہ بن عباس/],[927,/عبیداللہ بن عدی/],[928,/عامر بن ربیعہ/],[929,/ثعلبہ/],[930,/ربیعہ/],[931,/عمرو بن سلمہ/],[932,/ہمدانی/],[933,/کعب بن سور/],[934,/ببہ/],[935,/عقبہ بن نافع/],[936,/عبدالرحمن بن عبد/],[937,/جیشانی/],[938,/عمر بن علی/],[939,/ابی بکرہ/],[940,/عیاض/],[941,/صفوان/],[942,/معمر/],[943,/طلحہ/],[944,/قباع/],[945,/برثن/],[946,/الدرداء/],[947,/سلمہ/],[948,/ابراہیم/],[949,/حمید/],[950,/حمیری/],[951,/حسان/],[952,/عیاض/],[953,/طنبذی/],[954,/زید/],[955,/سعید/],[956,/وردان/],[957,/شعیب/],[958,/مخرمہ/],[959,/اسامہ/],[960,/سنان/],[961,/شہید/],[962,/بہرام/],[963,/علاء/],[964,/غصن/],[965,/ہمدانی/],[966,/غافقی/],[967,/لہیعہ/],[968,/عبدالواحد/],[969,/معاف/],[970,/قرہ/],[971,/مسعدہ/],[972,/مسہر/],[973,/قعنبی/]]){await p.goto('http://localhost:8765/index.html#/s/siyar/'+id);await p.waitForTimeout(1500);ck(w.test(await p.evaluate(()=>document.body.innerText)),'sec '+id+' opens');}
await p.goto('http://localhost:8765/index.html#/s/siyar?idx');await p.waitForSelector('.sy-box');await p.evaluate(()=>{document.querySelectorAll('.sy-box')[0].open=true});await p.waitForSelector('.sy-box[open] a.srow2');
ck(await p.$$eval('.sy-box[open] a.srow2',a=>a.some(x=>x.getAttribute('href').endsWith('/914'))),'sec 914 (Companion Rabi\'a b. Ibad) is in the Companions box');
await p.goto('http://localhost:8765/index.html#/s/siyar/911');await p.waitForTimeout(1500);ck(!(await p.evaluate(()=>document.body.innerText)).includes('آپ کی دی ہوئی کتابوں کی فائلوں'),'no lead note under footnotes');
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad)})();
