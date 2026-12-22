// owner 22-12-2026: Fazail al-A'mal is a hadith book – no surah cards in its list; contents cards never repeat a name or mix digit shapes
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.addInitScript(()=>{localStorage.lang='ur';localStorage.ui='ur'});
await p.goto('http://localhost:8765/#/s/virtuesgooddeeds?idx');await p.waitForTimeout(3000);
const r=await p.$$eval('a.card.srow2',a=>a.map(x=>({t:x.textContent})));
let bad=[];r.forEach(x=>{if(/سور[ةۃ]|Sūrat|سُورَة/.test(x.t))bad.push(x.t)});
const h=await p.$$eval('a.card[href*="virtuesgooddeeds"], .card',a=>a.length);
if(bad.length||!h){console.log('FAIL',bad.slice(0,3),h);process.exit(1)}console.log('ok',r.length,h);await b.close()})();
