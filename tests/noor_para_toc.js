// owner 01-12-2026: Tafsir Noor al-Huda contents page: every para has a two-column contents list (printed Fehrist + page numbers)
const {chromium}=require('playwright');(async()=>{let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const b=await chromium.launch();
for(const [w,cols] of [[420,1],[1100,2]]){
 const p=await b.newPage({viewport:{width:w,height:900}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
 await p.goto('http://localhost:8765/index.html#/s/tafsirnoor?idx');await p.waitForTimeout(3500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(e=>e.remove()));
 const n=await p.evaluate(()=>document.querySelectorAll('details.nt-toc').length);ok(n===30,w+' toc cards '+n);
 await p.evaluate(()=>{const d=document.querySelectorAll('details.nt-toc')[0];d.open=true;d.scrollIntoView()});await p.waitForTimeout(1200);
 const r=await p.evaluate(()=>{const d=document.querySelector('details.nt-toc');const es=[...d.querySelectorAll('.sr-te')];const g=getComputedStyle(d.querySelector('.sr-tl')).gridTemplateColumns.split(' ').length;
  return {n:es.length,g,first:es[0]&&es[0].textContent,links:es.filter(e=>e.tagName==='A').length,ov:document.documentElement.scrollWidth>innerWidth+2}});
 ok(r.n>100,w+' entries '+r.n);ok(r.g===cols,w+' columns '+r.g);ok(r.links>r.n*0.9,w+' linked');ok(/عرض/.test(r.first||''),w+' first '+r.first);ok(!r.ov,w+' no horizontal scroll');
 await p.click('details.nt-toc a.sr-te');await p.waitForTimeout(1500);ok(/#\/s\/tafsirnoor\/n\/\d+/.test(p.url()),w+' link opens row '+p.url());
 await p.close();}
await b.close();if(bad){console.log('FAILED',bad);process.exit(1)}console.log('OK noor_para_toc')})();
