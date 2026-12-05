// library (R2) books with an EPUB: the number shown is the PRINTED number; rows without a sure match show «٭»
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
const b=await chromium.launch();const p=await(await b.newContext({viewport:{width:400,height:800}})).newPage();
const rows=[];for(let i=0;i<100;i++)rows.push([i+1,'حَدَّثَنَا <a class=rawy id=1>فُلَانٌ</a> نص '+(i+1)]);
await p.route('**/books.turathkhairalquroon.com/**',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:JSON.stringify(rows)}));
await p.goto('http://localhost:8765/#/rb/b/73/0');await p.waitForTimeout(4500);
const t=await p.evaluate(()=>[...document.querySelectorAll('.rbno')].slice(0,6).map(x=>x.textContent));
const pn=JSON.parse(fs.readFileSync('idb/pn/73.js','utf8').replace(/^RBPN\(\d+,/,'').replace(/\);$/,''));
const exp=pn.slice(0,6).map(v=>(!v?'٭':Array.isArray(v)?v[0]+'–'+v[1]:String(v))+'-');
let bad=0;if(JSON.stringify(t)!==JSON.stringify(exp)){console.log('FAIL labels',t,exp);bad=1}
const r5=await p.evaluate(async n=>await RB.pos(73,n),pn.find(v=>typeof v==='number'));
if(r5!==pn.indexOf(pn.find(v=>typeof v==='number'))+1){console.log('FAIL inverse',r5);bad=1}
const other=await p.evaluate(async()=>await RB.pos(2,77));if(other!==77){console.log('FAIL other book',other);bad=1}
await b.close();if(bad)process.exit(1);console.log('OK library printed numbers',t.join(' '));})()
