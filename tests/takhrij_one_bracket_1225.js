const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=[];
await p.goto('http://localhost:8765/');await p.evaluate(()=>{localStorage.clear();localStorage.setItem('lang','ur');localStorage.setItem('ui','ur');localStorage.setItem('newsSeen','x')});await p.goto('http://localhost:8765/#/s/adab/1');await p.reload();await p.reload();await p.waitForTimeout(3500);
const tk=await p.evaluate(()=>document.querySelector('.ptakh').innerText);
if(!/بخاری\(527، 5970\)/.test(tk)||!/نسائی\(610، 611\)/.test(tk))bad.push('not merged: '+tk);
console.log(bad.length?'FAIL '+bad.join('\n'):'ok takhrij one bracket');await b.close();process.exit(bad.length?1:0)})()
