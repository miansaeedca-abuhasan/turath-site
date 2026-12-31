const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
(async()=>{const b=await chromium.launch();const cx=await b.newContext({viewport:{width:420,height:900}});await cx.addInitScript(()=>{localStorage.ui='en';localStorage.book='jamik';localStorage.newsDay=new Date().toDateString()});
const p=await cx.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8765/#/');await p.waitForTimeout(3000);await p.evaluate(()=>hbOpen('jamik','#/b'));await p.waitForTimeout(3500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
const t=await p.evaluate(()=>[...document.querySelectorAll("#list a[href^=\"#/k/\"] .ct")].slice(0,8).map(x=>x.textContent));
ok(t.length>=3&&t.every(x=>/^[A-Za-z]/.test(x)),'full Jami kitab titles are English: '+t.slice(0,3).join(' | '));
const h=await p.evaluate(()=>window.JAMIK_EN_HIT);ok(h&&h[0]>6000,'babs matched '+h);
ok(!er.length,'no page errors '+er.join(';'));await b.close();process.exit(bad?1:0)})();
