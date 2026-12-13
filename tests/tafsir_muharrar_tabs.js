const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.addInitScript(()=>{try{localStorage.ui='ar';localStorage.nosplash='1'}catch(e){}});
await p.goto('http://localhost:8765/index.html#/q/tafsir/ar_muharrar/7');await p.waitForSelector('.qtr.tf-ar_muharrar',{timeout:20000});
await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const bar=document.querySelector('.tfmtabs');if(!bar)return null;const bt=bar.querySelectorAll('button');
const vis=()=>[...document.querySelectorAll('p.qtr.tf-ar_muharrar')].filter(x=>!x.hidden).length;const all=vis();bt[1].click();const one=vis();return {n:bt.length,all,one}});
if(!r||r.n<3||!(r.one<r.all)){console.log('FAIL',r);process.exit(1)}
console.log('OK tafsir_muharrar_tabs',JSON.stringify(r));await b.close()})();
