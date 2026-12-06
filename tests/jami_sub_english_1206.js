// Owner 06-12-2026: Jami sub-books fitan and adabaali carry the English translation (button + tab) in the Urdu UI
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const k of ['fitan','adabaali']){
 const p=await b.newPage({viewport:{width:420,height:900}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
 await p.goto('http://localhost:8765/index.html#/s/'+k+'/1');await p.waitForSelector('.card .mt.ar',{timeout:30000});await p.waitForTimeout(2500);
 const chips=await p.evaluate(()=>[...document.querySelectorAll('.lchips .chip')].map(x=>x.textContent.trim()));
 ck((k=='adabaali'?chips.length>=2:chips.some(x=>/انگریزی/.test(x))),k+': English chip '+JSON.stringify(chips));
 await p.evaluate(()=>{const c=[...document.querySelectorAll('.lchips .chip')].find(x=>!/static/.test(x.className)&&/انگریزی|سدمان/.test(x.textContent));if(c&&!/on/.test(c.className))c.click()});await p.waitForTimeout(1500);
 const t=await p.evaluate(()=>document.body.innerText);ck(/Messenger of Allah/.test(t),k+': English text shows');
 await p.close();}
await b.close();console.log(bad?'FAILED':'jami sub english OK');process.exit(bad?1:0);})();
