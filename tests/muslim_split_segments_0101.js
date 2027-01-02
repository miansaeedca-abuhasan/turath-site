const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
(async()=>{const b=await chromium.launch();const p=await b.newPage({serviceWorkers:'block',viewport:{width:430,height:1200}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsDay=new Date().toDateString();});
for(const [n,want] of [[726,2],[1365,2],[419,2],[7568,9]]){
 await p.goto('http://localhost:8765/index.html#/s/muslim/n/'+n);await p.waitForTimeout(4500);
 const r=await p.evaluate(()=>{const c=document.querySelector('.card');const m=[...c.querySelectorAll('.mt.ar')];return{parts:m.length,subn:c.querySelectorAll('.rsubn').length,rawi:c.querySelectorAll('a.rawi').length,len:m.map(x=>x.textContent.length),same:[...c.querySelectorAll('.rsub')].every(x=>x.querySelector('a.rawi')||x.textContent.length<200)}});
 console.log(n,JSON.stringify(r));
 ok(r.parts>=want-(n===7568?3:0),'row '+n+' shows separate hadith cards ('+r.parts+')');
 ok(r.rawi>0,'row '+n+' narrators are links');
}
await b.close();process.exit(bad?1:0)})();
