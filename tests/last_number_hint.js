const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8765/#/q/tafsir',{waitUntil:'networkidle'});await p.waitForTimeout(800);
const href=await p.evaluate(()=>{const a=document.querySelector('a[href^="#/q/tafsir/"]');return a&&a.getAttribute('href')});
await p.goto('http://localhost:8765/'+href,{waitUntil:'networkidle'});await p.waitForSelector('.tfgnum',{timeout:15000});
const r=await p.evaluate(()=>{const n=document.querySelector('.tfgnum');return [n.value,n.placeholder,n.max]});
if(r[0]!==''||!r[1]||r[1]!==r[2]){console.log('FAIL',r);process.exit(1)}
await p.selectOption('.tfgsel',{index:1});const r2=await p.evaluate(()=>{const n=document.querySelector('.tfgnum');return [n.placeholder,n.max]});
if(r2[0]!==r2[1]){console.log('FAIL2',r2);process.exit(1)}
if(er.length){console.log('ERR',er);process.exit(1)}
console.log('OK',r,r2);await b.close()})();
