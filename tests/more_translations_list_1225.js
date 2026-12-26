const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=[];
await p.goto('http://localhost:8765/');
for(const [u,k,pick] of [['ur','mishkat','en'],['ur','adab','hi'],['ur','bukhari','en'],['ur','tirmidhi','en'],['en','tirmidhi','bn'],['hi','muslim','en']]){
await p.evaluate(u=>{localStorage.clear();localStorage.setItem('lang',u);localStorage.setItem('ui',u);localStorage.setItem('newsSeen','x')},u);await p.goto('http://localhost:8765/#/s/'+k+'/1');await p.reload();await p.reload();await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(e=>e.click()));await p.waitForTimeout(500);
if(await p.locator('.moretr').count()<1){bad.push(u+k+' no list button');continue}
const lab=await p.evaluate(()=>[...document.querySelectorAll('.trrow')].slice(0,3).map(x=>x.innerText).join(' '));
if(u!=='ur'&&u!=='hi'&&/[\u0600-\u06FF]/.test(lab))bad.push(u+k+' Urdu script label '+lab.slice(0,60));
if(u==='en'&&k==='tirmidhi'&&/Faryawai|Gondalvi/.test(lab))bad.push('Urdu translator named over English text');
if(u==='hi'&&/[\u0600-\u06FF]/.test(lab))bad.push('hi Urdu-script name');
await p.locator('.moretr').first().click();
const c=p.locator('.lpanel:not([hidden]) .chip[lang="'+pick+'"]').first();
if(!await c.count()){bad.push(u+k+' no '+pick+' in list');continue}
await c.click();await p.waitForTimeout(3500);
if(await p.locator('.xtr[lang="'+pick+'"]').count()<1)bad.push(u+k+' '+pick+' not shown');
if(await p.locator('.lpanel:not([hidden])').count()<1)bad.push(u+k+' list closed');
await p.locator('.lpanel:not([hidden]) .chip[lang="'+pick+'"]').first().click();await p.waitForTimeout(3000);
if(await p.locator('.xtr[lang="'+pick+'"]').count()>0)bad.push(u+k+' not unmarked');}
await p.evaluate(()=>{localStorage.clear();localStorage.setItem('lang','ur');localStorage.setItem('ui','ur');localStorage.setItem('newsSeen','x')});await p.goto('http://localhost:8765/#/s/adab/1');await p.reload();await p.reload();await p.waitForTimeout(3500);
const tk=await p.evaluate(()=>document.querySelector('.ptakh').innerText);
if(!/بخاری\(527، 5970\)/.test(tk)||/بخاری\([^)]*\)[^)]*بخاری\(/.test(tk))bad.push('takhrij not merged: '+tk);
console.log(bad.length?'FAIL '+bad.join('\n'):'ok more translations list');await b.close();process.exit(bad.length?1:0)})()
