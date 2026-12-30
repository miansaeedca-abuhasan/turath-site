const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const out={};
const hash=process.argv[2];
for(const l of process.argv.slice(3)){const p=await b.newPage({viewport:{width:412,height:900}});
await p.addInitScript(l=>{localStorage.ui=l;localStorage.lang=l;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='99999999z'},l);
await p.goto('http://localhost:8765/'+hash);await p.waitForTimeout(3000);
await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
out[l]=await p.evaluate(()=>[...document.querySelectorAll('body *')].filter(e=>!e.children.length&&/^[A-Za-z][A-Za-z' ,.\-—:()]{3,}$/.test(e.textContent.trim())&&e.offsetParent!==null).map(e=>e.textContent.trim()));
await p.close()}
console.log(JSON.stringify(out));await b.close()})();
