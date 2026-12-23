// tafsir page: choose surah then ayah number (like the Quran page)
const {chromium}=require('playwright');let bad=[];const ck=(c,m)=>{if(!c)bad.push(m)};
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:430,height:900}})).newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{try{localStorage.newsSeen='20261223a';localStorage.newsDay=new Date().toDateString();localStorage.lang='ur';localStorage.ui='ur'}catch(e){}});
await p.goto('http://localhost:8765/index.html#/q/tafsir/ur_makki');await p.waitForSelector('.tfgo select',{timeout:30000});
await p.selectOption('.tfgo select','2');await p.fill('.tfgo input','255');await p.click('.tfggo');
await p.waitForFunction(()=>/#\/q\/tafsir\/ur_makki\/2\/255/.test(location.hash),null,{timeout:10000});
ck(true,'');
await p.waitForSelector('.tfpass',{timeout:30000});
ck(await p.$('.tfpass'),'passage shown');
ck(!errs.length,'page errors '+errs.join('|'));
await b.close();console.log(bad.length?'FAIL '+bad.join(' | '):'PASS tafsir_surah_ayah_pick');process.exit(bad.length?1:0)})();
