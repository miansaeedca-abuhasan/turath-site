const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
for(const [key,w] of [['asabahur','مدینہ'],['asadghabaur','غزوہ بدر'],['asabahur','صحبت']]){const cx=await b.newContext({viewport:{width:1000,height:900},serviceWorkers:'block'});await cx.addInitScript(()=>{localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString());localStorage.setItem('inst_dismiss',Date.now())});
const p=await cx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/#/s/'+key+'?idx');await p.waitForSelector('#csearch2',{timeout:20000});
await p.fill('#csearch2',w);await p.waitForSelector('.asb-txt .asb-hit',{timeout:60000}).catch(()=>{});
const r=await p.evaluate(()=>({n:document.querySelectorAll('.asb-txt .asb-hit').length,h:document.querySelector('.asb-txt h3')?.innerText,first:document.querySelector('.asb-txt .asb-hit')?.innerText.slice(0,160),href:document.querySelector('.asb-txt .asb-hit')?.getAttribute('href')}));
console.log(key,w,JSON.stringify(r));if(r.n<1||errs.length){bad++;console.log('FAIL',key,w,errs)}
if(r.href){await p.click('.asb-txt .asb-hit');await p.waitForTimeout(2500);const t=await p.evaluate(()=>document.body.innerText.length);if(t<300){bad++;console.log('FAIL entry did not open',key)}}
await cx.close()}
await b.close();process.exit(bad?1:0)})()
