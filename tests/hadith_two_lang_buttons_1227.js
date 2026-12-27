const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,h] of [['ur','#/h/1'],['en','#/h/1'],['de','#/h/1']]){const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.addInitScript(u=>{localStorage.ui=u;localStorage.book='jamik'},ui);await p.goto('http://localhost:8765/'+h);await p.waitForTimeout(6000);
const n=await p.evaluate(()=>[...document.querySelectorAll('.langs>button')].length);if(!await p.evaluate(()=>{const l=document.querySelector('.langs'),h=document.querySelector('#view .card');return l.getBoundingClientRect().top<h.getBoundingClientRect().top}))bad=1;
let n2=0;const m=await p.$('.langs .tkmorebtn');if(m){await m.evaluate(x=>x.click());n2=await p.evaluate(()=>document.querySelectorAll('.langs .lpanel button').length)}
console.log(ui,n,n2,e.length);if(n!==2||n2<20||e.length)bad=1;await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok two lang buttons')})()
