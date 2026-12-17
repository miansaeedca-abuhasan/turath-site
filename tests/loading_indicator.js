const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();let bad=[];
await p.route('**/index.html*',async r=>{const resp=await r.fetch();await new Promise(s=>setTimeout(s,50));r.fulfill({response:resp})});
await p.goto('http://localhost:8765/#/hb',{waitUntil:'commit'});
const early=await p.evaluate(()=>!!document.getElementById('ldr')).catch(()=>false);
await p.waitForTimeout(3500);
const late=await p.evaluate(()=>!!document.getElementById('ldr'));
if(late)bad.push('loader still present after load');
console.log(bad.length?'FAIL '+bad:'OK loading_indicator (early='+early+')');await b.close();process.exit(bad.length?1:0)})();
