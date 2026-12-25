const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=[];
await p.goto('http://localhost:8765/');
for(const u of ['ur','en','hi']){await p.evaluate(u=>{localStorage.removeItem('csel_'+u);localStorage.setItem('lang',u);localStorage.setItem('ui',u)},u);await p.goto('http://localhost:8765/#/s/adab/1');await p.reload();await p.reload();await p.waitForTimeout(4500);
const own=u;
const t=await p.evaluate(()=>[...document.querySelectorAll('.trwrap')].slice(0,5).map(w=>[...w.querySelectorAll(':scope > .trrow > .trtabs > .trbtn')].map(x=>x.lang)));
if(!t.length)bad.push(u+' no tabs');
if(t.some(x=>x.some(l=>l!==(u==='hi'?'hi':u))))bad.push(u+' foreign tab '+JSON.stringify(t[0]));
if(await p.locator('.moretr').count()<1){bad.push(u+' no more-translations button');continue}
await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(e=>e.click()));await p.waitForTimeout(500);await p.locator('.moretr').first().click();
const n=await p.locator('.lpanel:not([hidden]) .chip').count();if(n<5)bad.push(u+' list too short '+n);
const pick=u==='ur'?'en':'fr';await p.locator('.lpanel:not([hidden]) .chip[lang="'+pick+'"]').first().click();await p.waitForTimeout(3500);
const x=await p.locator('.xtr[lang="'+pick+'"]').count();if(x<1)bad.push(u+' chosen '+pick+' not shown');
if(await p.locator('.lpanel:not([hidden])').count()<1)bad.push(u+' list closed after choice');
if(await p.locator('.trbtn[lang="'+pick+'"]').count())bad.push(u+' chosen language became a tab');}
console.log(bad.length?'FAIL '+bad.join('\n'):'ok adab more-translations list');await b.close();process.exit(bad.length?1:0)})()
