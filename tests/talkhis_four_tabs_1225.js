const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
 const first={hi:'हिन्दी',gu:'ગુજરાતી',bn:'বাংলা',en:'English'};
 const start={hi:'सैयदना',gu:'સૈયદના',bn:'উমর',en:'ʿUmar'};
 for(const ui of ['hi','gu','bn','en']){
  const p=await b.newPage({viewport:{width:390,height:844}});
  await p.addInitScript(u=>{localStorage.ui=u;localStorage.book='jami'},ui);
  for(const h of ['#/c/1/0','#/h/1']){
   await p.goto('http://localhost:8765/'+h);await p.reload();await p.waitForTimeout(4500);
   const sel=h[2]==='c'?'article.card .trrow button.trbtn':'.langs button';
   const n=await p.evaluate(s=>document.querySelectorAll(s).length,sel);
   const on=await p.evaluate(s=>{const a=[...document.querySelectorAll(s)].find(x=>x.classList.contains('on')||x.getAttribute('aria-pressed')==='true');return a?a.textContent:''},sel);
   const txt=await p.evaluate(()=>(document.querySelector('article.card .tr')||document.querySelector('.panel')||{innerText:''}).innerText);
   if(n!==4||on!==first[ui]||!txt.includes(start[ui])){bad++;console.log('FAIL',ui,h,n,on,txt.slice(0,30));}
  }
  await p.close();}
 await b.close();if(bad)process.exit(1);console.log('ok talkhis four tabs');})();
