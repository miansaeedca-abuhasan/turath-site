// banner heading styles (owner 28-11-2026): the trial on small books was REJECTED by the owner and removed – no book uses a banner now; the classes stay as an unused library
const {chromium}=require('playwright');(async()=>{let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
for(const k of ['saheefaaliur','difaesahabaur','shaansahabaur']){await p.goto('http://localhost:8765/index.html#/s/'+k+'/2');await p.waitForTimeout(3000);
ok(await p.evaluate(()=>{const h=document.querySelector('.bkitem .subh,.bkitem .phead');return !h||getComputedStyle(h).clipPath==='none'&&getComputedStyle(h).backgroundImage.indexOf('linear-gradient(135deg')<0}),'no banner on '+k);}
await b.close();console.log(bad?'FAILED '+bad:'OK');process.exit(bad?1:0)})();
