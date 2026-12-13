const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();let bad=[];
await p.addInitScript(()=>{localStorage.ui='ar';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/q/tafsir/ar_muharrar/15');await p.waitForTimeout(4000);
const r=await p.evaluate(()=>({h:document.querySelectorAll('.qtr.tfhead').length,v:document.querySelectorAll('.qtr.tf-ar_muharrar .qayah').length,raw:[...document.querySelectorAll('.qtr.tf-ar_muharrar')].some(x=>x.textContent.charAt(0)==='§')}));
if(!r.h)bad.push('no heading');if(!r.v)bad.push('no verse');if(r.raw)bad.push('raw §');
console.log(bad.length?'FAIL '+bad:'OK tafsir_muharrar_style '+JSON.stringify(r));await b.close();process.exit(bad.length?1:0)})();
