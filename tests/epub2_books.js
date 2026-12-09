const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const reg=await (await p.request.get('http://localhost:8765/coll/index.js')).text();
const A=JSON.parse(reg.slice(reg.indexOf('COLLS(')+6,reg.lastIndexOf(')')));
for(const [k,n,w] of [['sh10275',26104,'المحاضرة'],['sh9631',4674,'البلاد']]){
 const e=A.find(x=>x.key===k);if(!e||e.count!==n||e.grp!=='ar'||!e.ar.includes(w)){console.log('FAIL registry',k);process.exit(1)}
 console.log('ok',k,e.count)}
for(const k of ['sh10275','sh9631']){
 await p.goto('http://localhost:8765/#/s/'+k+'/1');await p.waitForTimeout(2500);
 const t=await p.evaluate(()=>document.body.innerText);
 if(t.length<300){console.log('FAIL open',k);process.exit(1)}console.log('ok opens',k)}
await b.close()})();
