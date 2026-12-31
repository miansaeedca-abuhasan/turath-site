const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
(async()=>{const b=await chromium.launch();const cx=await b.newContext({viewport:{width:420,height:900}});await cx.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=new Date().toDateString()});
const p=await cx.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8765/#/');await p.waitForTimeout(3000);await p.evaluate(()=>hbOpen('jamik','#/b'));await p.waitForTimeout(3500);
const r=await p.evaluate(()=>{const e=[...document.querySelectorAll('#list a[href^="#/k/"] .ct')][0];return {t:e.textContent,ff:getComputedStyle(e).fontFamily,lang:e.lang}});
ok(/كتاب/.test(r.t)&&/Amiri/.test(r.ff)&&r.lang==='ar','Arabic kitab name in the Arabic font: '+r.t);
// mixed Urdu + Arabic text is never split
const m=await p.evaluate(()=>{const d=document.createElement('p');d.id='fxt';d.textContent='یہ کتاب الجامع الكامل في الحديث الصحيح سے ہے۔';document.body.append(d);ARFIX(d);const e=document.createElement('p');e.textContent='باب ما جاء في سقوط الصلاة والصوم';document.body.append(e);ARFIX(e);return new Promise(ok=>setTimeout(()=>ok({mixed:d.querySelectorAll('.arfx').length+d.classList.contains('arfx'),pure:e.classList.contains('arfx'),ff:getComputedStyle(d).fontFamily}),50))});
const m2=await p.evaluate(()=>{const a=document.createElement('span');a.textContent='المدخل إلى الجامع الکامل';document.body.append(a);ARFIX(a);const b=document.createElement('h4');b.className='subh';b.innerHTML='باب سيرة النبي <span class="saw">صلی اللہ علیہ وسلم</span>';document.body.append(b);ARFIX(b);return [a.classList.contains('arfx'),b.classList.contains('arfx')]});
ok(m2[0],'Arabic title typed with Urdu kaf gets the Arabic font');ok(m2[1],'Arabic heading with a durood span gets the Arabic font');
ok(m.mixed===0,'mixed Urdu/Arabic text is left untouched (Urdu font, no word-by-word split)');ok(m.pure,'a purely Arabic title gets the Arabic font as one piece');ok(/Jameel/.test(m.ff),'Urdu sentence keeps the Urdu font');
ok(!er.length,'no page errors '+er.join(';'));await b.close();process.exit(bad?1:0)})();
