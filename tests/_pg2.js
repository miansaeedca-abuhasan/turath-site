const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const l of process.argv.slice(3)){const p=await b.newPage({viewport:{width:412,height:900}});
await p.addInitScript(l=>{localStorage.ui=l;localStorage.lang=l;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='99999999z'},l);
await p.goto('http://localhost:8765/'+process.argv[2]);await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
const t=await p.evaluate(()=>[...document.querySelectorAll('body *')].filter(e=>!e.children.length&&/^[A-Za-z' \-]{4,}$/.test(e.textContent.trim())).map(e=>e.tagName+'.'+e.className+':'+e.textContent.trim()).slice(0,20));
console.log(l,JSON.stringify(t));await p.close()}
await b.close()})();
