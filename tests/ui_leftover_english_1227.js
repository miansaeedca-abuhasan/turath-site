const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const ui of ['de','ru','ne','es','fa','ta','tr','id','bs','pt','rur','sw','ms','uz','ps']){const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.addInitScript(u=>{localStorage.ui=u;localStorage.removeItem('book')},ui);
await p.goto('http://localhost:8765/#/c/1/0');await p.reload();await p.waitForTimeout(5500);
const t=await p.evaluate(()=>document.body.innerText);
if(/Hadith No|Play the whole chapter|Hadith text|Hadith with full isnad/.test(t)||e.length){console.log('FAIL',ui,e[0]);bad=1}
await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok no leftover english')})()
