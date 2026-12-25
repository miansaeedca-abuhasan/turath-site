process.chdir(__dirname+'/..');const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.addInitScript(()=>{localStorage.ui='ur'});
await p.goto('http://localhost:8765/updates.html');await p.waitForTimeout(2500);
const t=await p.evaluate(()=>[...document.querySelectorAll('article')].slice(0,6).map(a=>a.querySelector('time').textContent+'|'+a.querySelector('h2').textContent));
const nj=JSON.parse(require('fs').readFileSync('news.json','utf8'));const bad=nj.filter(x=>!/^\d\d-\d\d-\d{4}$/.test(x.d)).map(x=>x.id);
await b.close();
const ok=t.length>=4&&t.slice(0,4).every(x=>/^25-12-2026\|نئی کتب/.test(x))&&t.slice(0,4).some(x=>/انگریزی/.test(x))&&t.slice(0,4).some(x=>/فرانسیسی/.test(x))&&t.slice(0,4).some(x=>/ہندی/.test(x))&&bad.length===0;
console.log(ok?'OK':'FAIL '+JSON.stringify([t,bad]));process.exit(ok?0:1)})();
