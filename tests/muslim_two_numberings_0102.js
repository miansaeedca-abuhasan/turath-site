// Sahih Muslim: general (Shamela) order is the default; the «ترقیم عبد الباقی» button shows Fuad Abd al-Baqi's numbers (owner 02-01-2027)
const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 12'],serviceWorkers:'block'});
await c.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsDay=new Date().toDateString();localStorage.a2hs='1'});
const p=await c.newPage();let bad=0;const ok=(x,m)=>{if(!x){console.log('FAIL',m);bad++}};const errs=[];p.on('pageerror',e=>errs.push(e.message));
const nums=()=>p.evaluate(()=>[...document.querySelectorAll('.hn')].slice(0,10).map(e=>e.textContent).join(' '));
await p.goto('http://localhost:8765/#/s/muslim/2');await p.waitForTimeout(3000);
ok(/^10- 11- 12-/.test(await nums()),'default = general numbers 10 11 12');
ok(await p.evaluate(()=>document.querySelector('[data-ab=gen]').classList.contains('on')),'general is the chosen one');
await p.click('[data-ab=ab]');await p.waitForTimeout(1200);
ok(/^8- 8- 8- 8- 9-/.test(await nums()),'Abd al-Baqi numbers 8 8 8 8 9 after the click');
await p.goto('http://localhost:8765/#/s/muslim/n/12');await p.waitForTimeout(2500);
ok(/^8-/.test(await nums()),'single hadith shows the Abd al-Baqi number');
ok(await p.evaluate(()=>/حدیث نمبر [٨۸8]$/m.test(document.querySelector('header').innerText)),'header shows it');
await p.evaluate(()=>{localStorage.hnum_muslim='gen'});await p.reload();await p.waitForTimeout(2500);
ok(/^12-/.test(await nums()),'back to general: 12');
ok(!errs.length,'no page errors '+errs.join('|'));
console.log(bad?'FAILED':'PASS');await b.close();process.exit(bad?1:0)})();
