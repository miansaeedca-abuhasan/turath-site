const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();let bad=[];
await p.addInitScript(()=>{localStorage.ui='ar';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/q/tafsir/ar_muharrar/7');await p.waitForTimeout(5000);
const r=await p.evaluate(()=>{const m=[...document.querySelectorAll('.qtr.tf-ar_muharrar .mref')];const x=m[0];return {n:m.length,fs:x?parseFloat(getComputedStyle(x).fontSize):0,body:x?parseFloat(getComputedStyle(x.parentElement).fontSize):0,col:x?getComputedStyle(x).color:'',txt:x?x.textContent.slice(0,40):''}});
if(r.n<1)bad.push('no refs');if(r.fs>=r.body)bad.push('not small');if(!/^rgb\(27, 95, 201\)$/.test(r.col))bad.push('colour '+r.col);if(!/^\{/.test(r.txt))bad.push('no brace');
console.log(bad.length?'FAIL '+bad:'OK tafsir_muharrar_refs '+JSON.stringify(r));await b.close();process.exit(bad.length?1:0)})();
