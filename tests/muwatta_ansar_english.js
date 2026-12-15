// Owner 06-12-2026: Muwatta Malik (Ansar, Urdu) carries the English translation of the site's Muwatta Malik (matched by Arabic)
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:420,height:900}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
 await p.goto('http://localhost:8765/index.html#/s/muwattaansar/1');await p.waitForSelector('.card .mt.ar',{timeout:30000});await p.waitForTimeout(2500);
 const chips=await p.evaluate(()=>[...document.querySelectorAll('.lchips .chip')].map(x=>x.textContent.trim()));
 ck(chips.some(x=>/Bewley|انگریزی/.test(x)),'English chip '+JSON.stringify(chips));
 await p.evaluate(()=>{const c=[...document.querySelectorAll('.lchips .chip')].find(x=>/Bewley|انگریزی/.test(x.textContent));if(c&&!/on/.test(c.className))c.click()});await p.waitForTimeout(2000);
 const t=await p.evaluate(()=>document.body.innerText);ck(/Umar ibn Abdal-Aziz/.test(t),'English text shows');
 await b.close();console.log(bad?'FAILED':'muwatta english OK');process.exit(bad?1:0);})();
