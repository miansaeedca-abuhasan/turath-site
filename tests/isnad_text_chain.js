const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
(async()=>{const b=await chromium.launch();const cx=await b.newContext({viewport:{width:900,height:900}});await cx.addInitScript(()=>{localStorage.setItem('tk_founder','1');localStorage.newsDay=new Date().toDateString()});const p=await cx.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8765/#/h/1732?one');await p.waitForTimeout(3500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
await p.locator('.isntree button.btn').first().click();await p.waitForSelector('.itr-n',{timeout:20000});await p.waitForTimeout(3000);
const r=await p.evaluate(()=>({ft:document.querySelectorAll('.itr-ft').length,leaves:[...document.querySelectorAll('.itr-leaf')].map(x=>x.textContent),nodata:/56/.test([...document.querySelectorAll('.isntree p.note')].filter(x=>/ثابت نہ ہو سکی|not stored/.test(x.textContent)).map(x=>x.textContent).join('')),names:[...document.querySelectorAll('.itr-name')].map(x=>x.textContent)}));
ok(r.ft>=1,'Muslim 56 chain built from the Arabic text');ok(!r.nodata,'Muslim 56 no longer listed as «no chain»');
ok(r.names.some(n=>/أسامة|نمير/.test(n)),'Ibn Numayr / Abu Usama in the tree');ok(r.names.filter(n=>/جرير/.test(n)).length===1,'Jarir is one shared root');ok(!er.length,'no page errors');
await b.close();process.exit(bad?1:0)})();
