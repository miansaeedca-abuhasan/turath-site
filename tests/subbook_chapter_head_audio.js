// Owner 10-12-2026: English/Bengali Jami sub-book chapter page shows the chapter name as heading + chapter-audio button
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const ui of ['en','bn']){for(const key of ['adabaalien','fazail','seerah']){
 const p=await b.newPage({viewport:{width:400,height:900}});await p.addInitScript(u=>{localStorage.ui=u;localStorage.nosplash='1';},ui);
 await p.goto('http://localhost:8765/index.html#/s/'+key+'/'+(key==='seerah'?2:1));await p.waitForSelector('.card .mt.ar',{timeout:30000});
 await p.waitForSelector('.jchslot .chead .ct',{timeout:15000}).catch(()=>{});
 const r=await p.evaluate(()=>({t:(document.querySelector('.jchslot .chead .ct')||{}).textContent||'',btn:[...document.querySelectorAll('.jchslot button')].length}));
 ck(r.t.length>3,ui+' heading '+r.t);ck(r.btn>=1,ui+' chapter audio button');
 await p.close();}}
await b.close();console.log(bad?'FAILED':'subbook chapter head OK');process.exit(bad?1:0);})();
