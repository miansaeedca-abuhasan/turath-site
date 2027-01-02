const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad=1};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:900}});const er=[];p.on('pageerror',e=>er.push(e.message));await p.addInitScript(()=>{localStorage.ui='ur';localStorage.tk_founder='1';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/#/h/1542');await p.waitForTimeout(3500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
await p.click('.isntree .lbtn');await p.waitForTimeout(6000);
const l=await p.$$eval('.itr-leaf',a=>a.map(x=>x.textContent));
ok(l.some(x=>/ابن خزیمہ.*142/.test(x)),'Ibn Khuzayma 142 chain is in the tree although one link is not in the register');
ok(!(await p.$$eval('.isntree .note',a=>a.map(x=>x.textContent).join(' '))).includes('ان کی سند اس لیے نہیں لی گئی'),'no «not taken» line for it');
ok(!er.length,'no page errors');await b.close();process.exit(bad)})();
