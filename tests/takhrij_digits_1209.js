// owner 09-12-2026: takhrij digits are English (Arabic-Indic only in the Arabic UI), never Persian-shaped ۴۸۲۶
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),bad=[];
for(const [ui,re] of [['ur',/[۰-۹٠-٩]/],['ar',/[۰-۹]/]]){
 const p=await b.newPage({viewport:{width:900,height:900}});await p.addInitScript(u=>{localStorage.ui=u;localStorage.newsDay=String(new Date().toDateString())},ui);
 let t='';for(const n of [21,22,23,24]){await p.goto('http://localhost:8765/#/s/mishkat/n/'+n);await p.waitForSelector('.card .mt.ar',{timeout:60000}).catch(()=>{});await p.waitForTimeout(1200);
  t+=await p.evaluate(()=>[...document.querySelectorAll('.card .ptakh')].map(e=>e.textContent).join(' | '));}
 if(!t&&ui==='ur')bad.push(ui+' no takhrij');else if(re.test(t))bad.push(ui+' bad digits: '+t.slice(0,90));
 await p.close();}
await b.close();console.log(bad.length?'FAIL '+bad.join('|'):'OK');if(bad.length)process.exit(1)})();
