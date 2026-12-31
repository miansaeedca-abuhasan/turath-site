const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad=1};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.tk_founder='1';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/#/safar/abu-bakr-al-siddiq');await p.waitForSelector('.sf-bur',{timeout:15000});
ok(/مدفن/.test(await p.textContent('.sf-bur'))&&/عائشہ|عائشة/.test(await p.textContent('.sf-bur')),'burial line shown');
await p.goto('http://localhost:8765/#/safar/bashar-awwad-maruf');await p.waitForSelector('.j-stop');ok(await p.locator('.sf-bur').count()===0,'living: no burial line');
await b.close();process.exit(bad)})();
