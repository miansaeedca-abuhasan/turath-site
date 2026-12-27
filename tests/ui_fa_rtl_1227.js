const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.addInitScript(()=>{localStorage.ui='fa'});await p.goto('http://localhost:8765/#/b');await p.reload();await p.waitForTimeout(3000);
const d=await p.evaluate(()=>document.documentElement.dir);await b.close();if(d!=='rtl'){console.log('FAIL fa dir',d);process.exit(1)}console.log('ok fa rtl')})()
