const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:800}});const p=await c.newPage();
await p.addInitScript(()=>{localStorage.ui='en'});
await p.goto('http://localhost:8765/#/s/silsila/1');await p.waitForTimeout(5000);
const t=await p.evaluate(()=>document.body.innerText);
if(/translation is not available/.test(t.split('\n').slice(0,40).join('\n'))){console.log('FAIL missing note on first hadith');process.exit(1)}
if(!/[؀-ۿ]{3,}[^\n]*ہے|اللہ تعالی/.test(t)){console.log('FAIL no Urdu fallback');process.exit(1)}
console.log('ok');await b.close()})();
