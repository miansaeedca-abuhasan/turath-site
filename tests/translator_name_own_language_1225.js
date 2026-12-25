const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=[];
await p.goto('http://localhost:8765/');
for(const [u,k] of [['en','muwattaansar'],['de','adab'],['rur','adab'],['hi','tirmidhi'],['tr','tirmidhi']]){
await p.evaluate(u=>{localStorage.clear();localStorage.setItem('lang',u);localStorage.setItem('ui',u);localStorage.setItem('newsSeen','x')},u);await p.goto('http://localhost:8765/#/s/'+k+'/1');await p.reload();await p.reload();await p.waitForTimeout(4000);
const t=await p.evaluate(()=>[...document.querySelectorAll('.trrow')].slice(0,4).map(x=>x.innerText).join(' '));
if(!t.trim())bad.push(u+' '+k+' no translation row');
if(/[\u0600-\u06FF]/.test(t))bad.push(u+' '+k+' Urdu-script name in '+u+': '+t.slice(0,80));}
console.log(bad.length?'FAIL '+bad.join('\n'):'ok translator names own language');await b.close();process.exit(bad.length?1:0)})()
