const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('http://localhost:8765/index.html#/');await p.waitForTimeout(1500);
await p.evaluate(()=>appSettings());await p.waitForSelector('.tszp');
const c=async q=>{await p.evaluate(q=>document.querySelector(q).click(),q);await p.waitForTimeout(300)};await c('.tszp');await c('.tszp');
const fs=await p.evaluate(()=>document.documentElement.style.fontSize);
const sv=await p.evaluate(()=>JSON.parse(localStorage.look).size);
await c('.tszm');
const fs2=await p.evaluate(()=>document.documentElement.style.fontSize);
if(fs!=='120%'||sv!==120||fs2!=='110%'){console.log('FAIL',fs,sv,fs2);process.exit(1)}
console.log('TSZOK');await b.close()})();
