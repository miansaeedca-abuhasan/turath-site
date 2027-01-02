// Isnad tree: count line (narrations / chains / companions), narrator-grade colour legend, jarh button per narrator (owner 02-01-2027)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:900}});let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.tk_founder='1';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/#/h/1116');await p.waitForTimeout(3500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
await p.click('.isntree .lbtn');await p.waitForTimeout(8000);
const t=await p.evaluate(()=>document.querySelector('.itr-cnt3')?.textContent||'');
ok(/^\d+ روایات، \d+ سندیں، \d+ صحابی$/.test(t),'count line '+t);
ok(await p.locator('.itr-rcl .itr-pill').count()===7,'legend has 7 grades');
ok(await p.locator('.itr-jb').count()>3,'jarh button on narrators');
ok(await p.locator('.itr-rc-t').count()>2,'grade colour classes used');
ok(/سند کا درجہ نہیں/.test(await p.locator('.itr-rclt').innerText()),'legend says it is not the grade of the chain');
ok(!er.length,'no page errors');console.log(bad?'FAILED':'PASS');await b.close();process.exit(bad?1:0)})();
