// owner 29-11-2026: share button on the «متفرق pdf کتب» folder and on every book; the 8th book (assunnah.live) is allow-listed in /api/pdf
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.addInitScript(()=>{window.__sh=[];Object.defineProperty(navigator,'share',{value:async d=>{window.__sh.push(d.text)},configurable:true});localStorage.ui='ur';localStorage.lang='ur';localStorage.newsSeen='20261129a';localStorage.newsDay=new Date().toDateString();});
await p.goto('http://localhost:8765/#/sec/misc');await p.waitForSelector('.mrow');
ck(await p.$$eval('.mrow',a=>a.length)===48,'48 rows each with a share button');
ck(await p.$$eval('.mrow .mshare',a=>a.length)===48,'row share buttons');
ck(await p.$eval('.mscbar button',x=>!!x),'folder share button');
await p.click('.mrow:nth-child(9) .mshare');await p.waitForTimeout(300);
const t=await p.evaluate(()=>window.__sh[0]||'');ck(/تقلید آئمہ اربعہ/.test(t)&&/turathkhairalquroon\.com/.test(t),'row share text has title + app link (the page address with #/pdf/7 is built by appLink on the live host): '+t.slice(-80).replace(/\n/g,' '));
await p.click('.mscbar button');await p.waitForTimeout(300);
ck(/متفرق pdf کتب/.test(await p.evaluate(()=>window.__sh[1]||'')),'folder share text');
ck(await p.$eval('.mrow:nth-child(9) a',x=>x.getAttribute('href')==='#/pdf/7'),'row opens in-app reader');
const f=fs.readFileSync(__dirname+'/../functions/api/pdf.js','utf8');ck(/FILES\[\+b\]/.test(f)&&f.includes("assunnah.live/wp-content/uploads/2021/05/Taqleed-Aaema-arbaa-ki-Nazr-Mein.pdf"),'api allow-list has the 8th book');
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad)})();
