// PERMANENT (owner 28-11-2026): open a book/entry from a long list, press Back -> the list returns at the SAME scroll place. Do not change without the owner's word.
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{const b=await chromium.launch();
for(const start of ['#/q/tafsir','#/hb','#/hb/a/jami','#/sec/sahaba','#/sec/seerah']){
const p=await(await b.newContext({viewport:{width:400,height:800}})).newPage();
await p.goto('http://localhost:8765/'+start);await p.waitForTimeout(3500);
await p.evaluate(()=>{document.querySelectorAll('*').forEach(e=>{if(getComputedStyle(e).position==='fixed'&&e.id&&/pop|upd|inst/i.test(e.id))e.remove()})});
await p.evaluate(()=>scrollTo(0,900));await p.waitForTimeout(500);
const y0=await p.evaluate(()=>scrollY);
const href=await p.evaluate(()=>{const a=[...document.querySelectorAll('a[href^="#/"]')].find(a=>{const r=a.getBoundingClientRect();return r.top>100&&r.top<600&&a.offsetParent});return a&&a.getAttribute('href')});
if(y0<300){console.log('skip (short list)',start);await p.context().close();continue}
await p.evaluate(h=>{[...document.querySelectorAll('a')].find(a=>a.getAttribute('href')===h).click()},href);await p.waitForTimeout(2500);
await p.goBack();await p.waitForTimeout(2500);
const y1=await p.evaluate(()=>scrollY),h1=await p.evaluate(()=>location.hash);
ck(h1===start&&Math.abs(y1-y0)<=40,start+' back -> '+h1+' y '+y0+' -> '+y1);
await p.context().close()}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
