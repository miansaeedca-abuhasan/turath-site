// 10345-1 10346-1 10388-1 10392-1 10398-1 10403-1: own numbered hadith in Jami / Talkhis, found by search (owner 19-12-2026)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const SUB=[10345,10346,10388,10392,10398,10403];
for(const ui of ['ur','ar']){
 const p=await b.newPage();await p.addInitScript(u=>{localStorage.ui=u;localStorage.book='jami'},ui);
 for(const n of SUB){
  for(const bk of ['jamik','jami']){
   await p.goto('http://localhost:8765/index.html#/'+(bk==='jamik'?'hb/jamik/':'')+'h/'+n);await p.waitForTimeout(500);await p.reload();await p.waitForTimeout(2500);
   const r=await p.evaluate(()=>{return [...document.querySelectorAll('.subhd .hn')].map(e=>e.textContent)});
   const want=n+'-1-';const w2=ui==='ar'?want.replace(/[0-9]/g,c=>'٠١٢٣٤٥٦٧٨٩'[c]):want;
   if(bk==='jami')ck(r.includes(w2),ui+' '+bk+' '+n+' got '+r);
  }
 }
 await p.close();
}
const p=await b.newPage();await p.addInitScript(()=>{localStorage.ui='ur'});
for(const q of ['10345-1','١٠٣٤٦-١','10403-1']){await p.goto('http://localhost:8765/index.html#/');await p.waitForTimeout(800);
 const r=await p.evaluate(async q=>{const d=await api('search?q='+encodeURIComponent(q)+'&book=jami&mode=all');return d.results.map(x=>x.num+(x.sub?'-'+x.sub:''))},q);
 ck(r.length===1&&/-1$/.test(r[0]),'search '+q+' '+JSON.stringify(r));}
{const q=await b.newPage();await q.addInitScript(()=>{localStorage.ui='ur';localStorage.book='jami'});await q.goto('http://localhost:8765/index.html#/h/10403');await q.waitForTimeout(500);await q.reload();await q.waitForTimeout(2500);
 const t=await q.evaluate(()=>{const c=document.querySelector('.subcard');return c?[c.querySelector('.top')?1:0,(c.querySelector('p.tk')||{}).textContent]:null});
 ck(t&&t[0]===1,'sub card has grade pill');ck(t&&/^حسن\s*:\s*رواه الترمذي \(3888\)، والطبراني في الكبير \(23\/40\)\.$/.test(t[1].trim()),'short takhrij: '+(t&&t[1]));}
await b.close();console.log(bad?'SUBNUM FAIL':'SUBNUM OK');process.exit(bad?1:0)})();
