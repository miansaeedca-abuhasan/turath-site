const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();let bad=[];
await p.addInitScript(()=>{localStorage.ui='ur'});
await p.goto('http://localhost:8765/updates.html');await p.waitForTimeout(1500);
const r=await p.evaluate(()=>{const ds=[...document.querySelectorAll('article time')].map(x=>x.textContent).map(s=>{const m=s.split('-');return +m[2]*10000+m[1]*100+ +m[0]});let sorted=true;for(let i=1;i<ds.length;i++)if(ds[i]>ds[i-1])sorted=false;return{n:ds.length,sorted,q:!!document.getElementById('q')}});
if(!r.q)bad.push('no search box');if(!r.sorted)bad.push('dates not newest first');
await p.fill('#q','سیرت');const v=await p.evaluate(()=>[...document.querySelectorAll('article')].filter(a=>!a.hidden).length);
if(!(v>0&&v<r.n))bad.push('filter did not narrow: '+v+'/'+r.n);
await p.fill('#q','');const w=await p.evaluate(()=>[...document.querySelectorAll('article')].filter(a=>!a.hidden).length);if(w!==r.n)bad.push('clear did not restore');
console.log(bad.length?'FAIL '+bad:'OK updates_search_sorted');await b.close();process.exit(bad.length?1:0)})();
