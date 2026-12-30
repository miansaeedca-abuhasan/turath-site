const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const res={};
const langs=process.argv.slice(2);
for(const l of langs){const p=await b.newPage({viewport:{width:412,height:900}});
await p.addInitScript(l=>{localStorage.ui=l;localStorage.lang=l;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='99999999z'},l);
await p.goto('http://localhost:8765/#/');await p.waitForTimeout(2500);
await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
res[l]=await p.$$eval('.tiles .tile',e=>e.map(x=>x.innerText.trim()).filter(Boolean));await p.close()}
console.log(JSON.stringify(res));await b.close()})();
