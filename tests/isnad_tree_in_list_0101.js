const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
const cx=await b.newContext({viewport:{width:400,height:860},serviceWorkers:'block'});await cx.addInitScript(()=>{localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('tk_founder','1');localStorage.setItem('newsDay',new Date().toDateString());localStorage.setItem('inst_dismiss',Date.now())});
const p=await cx.newPage();
for(const u of ['#/s/bukhari/1','#/s/muslim/1']){await p.goto('http://localhost:8765/'+u);await p.waitForSelector('.itrb',{timeout:20000}).catch(()=>{});
const n=await p.evaluate(()=>document.querySelectorAll('.itrb').length);if(n<1){bad++;console.log('FAIL no tree button',u)}else{await p.click('.itrb');await p.waitForSelector('.isntree .itr-body:not([hidden])',{timeout:20000}).catch(()=>{});await p.waitForTimeout(4000);
const t=await p.evaluate(()=>document.querySelector('.isntree')?document.querySelector('.isntree').innerText.length:0);console.log(u,'buttons',n,'tree text',t);if(t<80){bad++;console.log('FAIL tree empty',u)}}}
await b.close();process.exit(bad?1:0)})()
