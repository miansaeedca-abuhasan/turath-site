// owner 01-12-2026: the translation in the reader's own language can never be switched off (a stored empty choice csel_ur=[] hid every translation); the own-language chip is not a button
const {chromium}=require('playwright');(async()=>{let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const b=await chromium.launch();
for(const k of ['anwarmasabihur','silsila','muslim','bukhari','ibnmajah','dalailur']){
 const p=await b.newPage({viewport:{width:420,height:1000}});
 await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1';localStorage.csel_ur='[]'});
 await p.goto('http://localhost:8765/index.html#/s/'+k+'/1');await p.waitForTimeout(4500);
 const r=await p.evaluate(()=>({tr:!!document.querySelector('#list .trbtn, #list .trrow, #list p.ur.tr, #list .tr'),chipBtn:[...document.querySelectorAll('button.chip')].some(x=>/✓/.test(x.textContent)===false&&x.closest('.lchips')),txt:[...document.querySelectorAll('#list .tr p, #list .tr')].map(e=>e.textContent).join('').length}));
 ok(r.tr&&r.txt>40,k+' translation shown although csel_ur=[] ('+JSON.stringify(r)+')');
 await p.close();}
await b.close();if(bad){console.log('FAILED');process.exit(1)}console.log('OK translation_never_off')})();
