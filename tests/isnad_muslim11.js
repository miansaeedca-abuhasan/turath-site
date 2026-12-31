const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
(async()=>{const b=await chromium.launch();const cx=await b.newContext({viewport:{width:900,height:900}});await cx.addInitScript(()=>{localStorage.setItem('tk_founder','1');localStorage.ui='ur';localStorage.newsDay=new Date().toDateString()});const p=await cx.newPage();
await p.goto('http://localhost:8765/#/h/26?one');await p.waitForTimeout(3000);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
await p.locator('.isntree button.btn').first().click();await p.waitForSelector('.itr-n',{timeout:20000});await p.waitForTimeout(3500);
const r=await p.evaluate(()=>({ft:[...document.querySelectorAll('.itr-ft')].map(x=>x.textContent),names:[...document.querySelectorAll('.itr-name')].map(x=>x.textContent),nodata:[...document.querySelectorAll('.isntree p.note')].some(x=>/ثابت نہ ہو سکی/.test(x.textContent)&&/ 11/.test(x.textContent))}));
ok(r.ft.some(x=>/11/.test(x)),'Muslim (Turki) 11 chain built from the text');ok(!r.nodata,'Muslim 11 not listed as «no chain»');
ok(r.names.some(n=>/طلحة/.test(n))&&r.names.some(n=>/نافع/.test(n))&&r.names.some(n=>/قتيبة/.test(n)),'Talha, Nafi (Abu Suhayl), Qutayba all in the tree');
await b.close();process.exit(bad?1:0)})();
