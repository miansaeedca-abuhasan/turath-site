// owner 23-12-2026: «جہاں چھوڑا تھا وہاں سے پڑھیں» must open the LAST place read (Bulugh al-Maram), not an old Sahih Bukhari place
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.addInitScript(()=>{if(!sessionStorage.s){sessionStorage.s=1;localStorage.ui='ur';localStorage.hlast=JSON.stringify({h:'#/h/100',b:'bukhari'});}});
await p.goto('http://localhost:8765/index.html#/s/bulugh/3');await p.waitForTimeout(4000);
const h=await p.evaluate(()=>JSON.parse(localStorage.hlast||'null'));
console.log(h);if(!h||!/#\/s\/bulugh\/3/.test(h.h)){console.log('FAIL');process.exit(1)}console.log('ok');await b.close()})();
