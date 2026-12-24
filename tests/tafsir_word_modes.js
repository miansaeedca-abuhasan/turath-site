const {chromium}=require('playwright');let bad=[];const ck=(c,m)=>{if(!c)bad.push(m)};
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:430,height:900}})).newPage();
await p.addInitScript(()=>{try{localStorage.newsSeen='20261122a';localStorage.newsDay=new Date().toDateString();localStorage.lang='ur';localStorage.ui='ur'}catch(e){}});
await p.goto('http://localhost:8765/index.html#/q/tafsir/ur_makki');await p.waitForSelector('.tfsearch input',{timeout:30000});
ck(await p.$$eval('.tfmodes .chip',e=>e.length)===3,'three mode chips');
ck(!(await p.$('.tfgo ~ .filterbox input[placeholder*="آیت"]')),'no extra ayah-search box');
ck(await p.$('.tfgo'),'picker present');
await b.close();console.log(bad.length?'FAIL '+bad.join('|'):'PASS tafsir_word_modes');process.exit(bad.length?1:0)})();
