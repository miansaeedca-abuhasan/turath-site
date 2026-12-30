const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const bad=[];
const L='ne rur ta id tr de bs es pt ru fa sw ms uz ps pa it nl ja zh ko vi th az kk sq fil tg so jv ha tt tk kmr ckb ug sd ml mr te kn as my si wo ce bn hi gu fr'.split(' ');
for(const l of L){const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(l=>{localStorage.ui=l},l);
await p.goto('http://localhost:8765/#/h/1',{waitUntil:'domcontentloaded'});await p.waitForTimeout(2500);
await p.waitForSelector('.acts .ab',{timeout:15000});
await p.evaluate(()=>{const a=[...document.querySelectorAll('.acts .ab')];a[5].click()});
await p.waitForSelector('.pst-back,.pst',{timeout:8000}).catch(()=>{});
const t=await p.evaluate(()=>{const e=document.querySelector('.pst-back,.pst');return e?e.innerText.split('\n')[0]:''});
if(!t||t==='Make a poster'||errs.length)bad.push(l+':'+t+':'+errs[0]);await p.close()}
await b.close();if(bad.length){console.log('FAIL',bad.join(' | '));process.exit(1)}console.log('OK poster_all_languages_1230')})()
