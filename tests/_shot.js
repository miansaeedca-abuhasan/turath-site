const {chromium}=require('playwright');
(async()=>{const [,, url, ui, out]=process.argv;const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:430,height:1000}})).newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(u=>{try{localStorage.newsSeen='20261224z';localStorage.newsDay=new Date().toDateString();localStorage.lang=u;localStorage.ui=u}catch(e){}},ui);
await p.goto('http://localhost:8765/index.html'+url);await p.waitForTimeout(4000);
await p.screenshot({path:out});console.log(errs.join('|')||'noerr');await b.close()})();
