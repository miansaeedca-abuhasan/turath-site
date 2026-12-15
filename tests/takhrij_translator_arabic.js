const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString());});
await p.goto('http://localhost:8765/#/s/tirmidhi/4');await p.waitForTimeout(4000);
const bt=await p.$('.card .trbtn.u2');if(bt){await bt.click();await p.waitForTimeout(500);}
const r=await p.evaluate(()=>[...document.querySelectorAll('.trtk')].map(e=>({f:getComputedStyle(e).fontFamily,s:parseFloat(getComputedStyle(e).fontSize),pers:/[۰-۹]/.test(e.textContent)})));
console.log(JSON.stringify(r));
if(!r.length||r.some(x=>x.pers||x.s>16||/Jameel|Noori/i.test(x.f))){console.log('FAIL');process.exit(1);}
console.log('OK');await b.close();})();
