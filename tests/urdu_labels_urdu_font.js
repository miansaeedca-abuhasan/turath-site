const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad=1};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:420,height:900}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/#/');await p.waitForTimeout(1500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
const bad1=await p.evaluate(()=>[...document.querySelectorAll('.tile')].filter(e=>e.classList.contains('arfx')||e.querySelector('.arfx')).map(e=>e.textContent.trim()));
ok(bad1.length===0,'no home tile label in Arabic font: '+bad1.join('|'));
const t=await p.evaluate(()=>[...document.querySelectorAll('.tile')].map(e=>e.textContent.trim()).filter(x=>/رواۃ|رواة/.test(x)));ok(t.every(x=>!/رواة/.test(x)),'Urdu spelling رواۃ الحدیث');
await b.close();process.exit(bad)})();
