const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=[];
await p.goto('http://localhost:8765/');
for(const u of ['ur','en']){await p.evaluate(u=>{localStorage.setItem('lang',u);localStorage.setItem('ui',u)},u);await p.goto('http://localhost:8765/#/s/adab/1');await p.reload();await p.reload();await p.waitForTimeout(4500);
const t=await p.evaluate(()=>[...document.querySelectorAll('.trwrap')].slice(0,5).map(w=>[...w.querySelectorAll(':scope > .trrow > .trtabs > .trbtn')].map(x=>x.lang)));
if(!t.length)bad.push(u+' no tabs');
if(t.some(x=>x.some(l=>!['ur','en'].includes(l))))bad.push(u+' foreign-language tab '+JSON.stringify(t[0]));
if(u==='ur'&&t.some(x=>x.filter(l=>l==='ur').length!==2))bad.push('ur needs two Urdu tabs '+JSON.stringify(t[0]));}
console.log(bad.length?'FAIL '+bad.join('\n'):'ok adab tabs own languages');await b.close();process.exit(bad.length?1:0)})()
