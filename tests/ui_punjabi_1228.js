// 28-12-2026: Punjabi (Gurmukhi) interface language: html lang, own strings, picker (order ar ur rur en then A-Z), Gurmukhi home text, a hadith book opens, no JS errors
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:412,height:900}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.addInitScript(()=>{localStorage.ui='pa';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261228f'});
await p.goto('http://localhost:8765/#/');await p.waitForSelector('.tile,.card',{timeout:60000});await p.waitForTimeout(2000);
const d=await p.evaluate(()=>({lang:document.documentElement.lang,dir:document.documentElement.dir,n:Object.keys(I.pa||{}).length,txt:document.body.innerText,langs:T('langs'),pick:UI_LANGS.map(x=>x[0]),len:LEN,gr:!!(I.pa&&I.pa.grade&&I.pa.grade.s),nav:[...document.querySelectorAll('.bnav a')].map(a=>a.textContent).join(' ')}));
ck(d.lang==='pa','html lang '+d.lang);ck(d.dir==='ltr','dir '+d.dir);ck(d.n>300,'strings '+d.n);ck(d.pick.includes('pa'),'in picker');ck(d.gr,'grade names');
ck((d.txt.match(/[\u0A00-\u0A7F]/g)||[]).length>40,'Gurmukhi home text');ck(!/[\u0600-\u06FF]/.test(d.nav),'Arabic script in nav bar: '+d.nav);
ck(d.langs.pa==='ਪੰਜਾਬੀ'&&d.langs.as&&d.langs.my&&d.langs.si,'language names '+Object.keys(d.langs).length);
ck(d.pick.slice(0,4).join()==='ar,ur,rur,en','picker head '+d.pick.slice(0,6));const tl=d.pick.slice(4).map(c=>d.len[c]||c);ck(tl.join()===tl.slice().sort((a,b)=>a<b?-1:a>b?1:0).join(),'picker alphabetical '+tl);
const rest=d.pick.slice(4);ck(rest.length>10,'picker has the other languages');
await p.goto('http://localhost:8765/#/s/bukhari/1');await p.waitForTimeout(4000);
ck((await p.evaluate(()=>document.body.innerText)).length>200,'a hadith book opens in pa');
await p.goto('http://localhost:8765/#/c/1/0');await p.waitForTimeout(4500);
ck(await p.$$eval('article.card',e=>e.length)>0,'Talkhis list opens in pa');
ck(!errs.length,'js errors '+errs[0]);
await b.close();console.log(bad?'FAILED':'OK ui_punjabi_1228');process.exit(bad?1:0)})();
