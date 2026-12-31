const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
for(const l of ['tr','id','es','de','ru','fa','pt','it','nl','ja','zh','ko','vi','ms','sw']){
 const p=await b.newPage();await p.addInitScript(l=>{localStorage.ui=l},l);
 await p.goto('http://localhost:8765/#/tp',{waitUntil:'domcontentloaded'});await p.waitForTimeout(2500);
 const t=await p.evaluate(()=>document.body.innerText);
 for(const x of ['Fasting','Prayer','Inheritance','verses ·']) if(t.includes(x)){bad++;console.log('FAIL',l,x)}
 await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok')})()
