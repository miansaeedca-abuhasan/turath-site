// the top-left arrow (goBack) must bring the list back at the SAME scroll place
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await(await b.newContext({viewport:{width:400,height:800}})).newPage();
await p.goto('http://localhost:8765/#/hb');await p.waitForTimeout(4000);
await p.evaluate(()=>document.querySelector('a.hbrow[data-k="mishkat"]').scrollIntoView({block:'center'}));await p.waitForTimeout(1200);
const y0=await p.evaluate(()=>scrollY);if(y0<1000){console.log('FAIL setup',y0);process.exit(1)}
await p.evaluate(()=>document.querySelector('a.hbrow[data-k="mishkat"]').click());await p.waitForTimeout(3000);
for(let i=0;i<2;i++){await p.click('#back');await p.waitForTimeout(1800);}
const h=await p.evaluate(()=>location.hash),y=await p.evaluate(()=>scrollY);
await b.close();
if(h!=='#/hb'||Math.abs(y-y0)>60){console.log('FAIL',h,y,y0);process.exit(1)}
console.log('OK back arrow keeps scroll',y0,y);})()
