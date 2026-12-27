process.chdir(__dirname+'/..');const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.addInitScript(()=>{localStorage.clear();localStorage.ui='ur';localStorage.x='1'});
await p.goto('http://localhost:8765/');await p.evaluate(()=>{localStorage.removeItem('newsSeen');localStorage.removeItem('newsDay')});
await p.reload();await p.waitForTimeout(6000);
const t=await p.evaluate(()=>[...document.querySelectorAll('.sheetbg .grp')].map(x=>x.textContent));
await b.close();const ok=(t.some(x=>/انگریزی/.test(x))&&t.some(x=>/فرانسیسی/.test(x))&&t.some(x=>/ہندی/.test(x)))||(t.some(x=>/پشتو/.test(x))&&t.length>=2);
console.log(ok?'OK':'FAIL '+JSON.stringify(t));process.exit(ok?0:1)})();
