const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
(async()=>{const b=await chromium.launch();const cx=await b.newContext({viewport:{width:420,height:900}});await cx.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=new Date().toDateString()});
const p=await cx.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8765/#/');await p.waitForTimeout(3000);await p.evaluate(()=>hbOpen('jamik','#/b'));await p.waitForTimeout(3500);
const r=await p.evaluate(()=>{const e=[...document.querySelectorAll('#list a[href^="#/k/"] .ct')][0];return {t:e.textContent,ff:getComputedStyle(e).fontFamily,lang:e.lang}});
ok(/كتاب/.test(r.t)&&/Amiri/.test(r.ff)&&r.lang==='ar','Arabic kitab name in the Arabic font: '+r.t);
// mixed Urdu + Arabic text: only the Arabic words are wrapped, text unchanged
const m=await p.evaluate(()=>{const d=document.createElement('p');d.id='fxt';d.textContent='یہ کتاب الجامع الكامل في الحديث الصحيح سے ہے۔';document.body.append(d);ARFIX(d);return new Promise(ok=>setTimeout(()=>ok({same:d.textContent==='یہ کتاب الجامع الكامل في الحديث الصحيح سے ہے۔',sp:[...d.querySelectorAll('.arfx')].map(x=>x.textContent),ff:getComputedStyle(d).fontFamily}),50))});
ok(m.same,'text unchanged');ok(m.sp.length===1&&/الكامل في الحديث الصحيح/.test(m.sp[0])&&!/یہ|سے/.test(m.sp[0]),'only the Arabic run wrapped: '+m.sp.join('|'));ok(/Jameel/.test(m.ff),'Urdu words keep the Urdu font');
ok(!er.length,'no page errors '+er.join(';'));await b.close();process.exit(bad?1:0)})();
