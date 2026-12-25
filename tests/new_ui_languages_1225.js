// 25-12-2026: Roman Urdu / Tamil / Indonesian / Turkish / German / Bosnian interface languages: html lang, LTR, own strings, picker, language names in old UIs, a translated hadith book shows its layer, no JS errors
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const U={rur:{home:/Hadith|Quran/i,hb:'rur'},ta:{home:/[\u0B80-\u0BFF]/},id:{home:/Hadis|Quran|Al-Qur/i},tr:{home:/Hadis|Kuran|Kur/i},de:{home:/Hadith|Koran|Quran/i},bs:{home:/Hadis|Kur/i}};
(async()=>{const b=await chromium.launch();
for(const u in U){const p=await b.newPage({viewport:{width:412,height:900}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.addInitScript(l=>{localStorage.ui=l;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261225e'},u);
 await p.goto('http://localhost:8765/#/');await p.waitForSelector('.tile,.card',{timeout:60000});await p.waitForTimeout(1500);
 const d=await p.evaluate(u=>({lang:document.documentElement.lang,dir:document.documentElement.dir,n:Object.keys(I[u]||{}).length,txt:document.body.innerText,langs:T('langs'),pick:UI_LANGS.some(x=>x[0]===u),gr:I[u]&&I[u].grade&&I[u].grade.s,tj:(I[u]&&I[u].tjNames||[]).length}),u);
 ck(d.lang===u,u+' html lang '+d.lang);ck(d.dir==='ltr',u+' dir '+d.dir);ck(d.n>300,u+' strings '+d.n);ck(d.pick,u+' in picker');ck(d.tj===18,u+' tajweed names');ck(!!d.gr,u+' grade');
 ck(U[u].home.test(d.txt),u+' home text');
 ck(['ur','ar','en','bn','hi','gu','fr','ne','rur','ta','id','tr','de','bs'].every(k=>d.langs[k]),u+' language names '+Object.keys(d.langs).join());
 ck(!/[\u0600-\u06FF]/.test(await p.evaluate(()=>[...document.querySelectorAll('.bnav a')].map(a=>a.textContent).join(' '))),u+' Arabic script in nav bar');
 ck(!errs.length,u+' js errors '+errs[0]);await p.close()}
// a translated book: roman Urdu layer reachable from the Urdu UI as a chip and as its own UI
const p=await b.newPage({viewport:{width:412,height:900}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261225e'});
await p.goto('http://localhost:8765/#/s/bukhari/1');await p.waitForSelector('.chip',{timeout:60000}).catch(()=>{});await p.waitForTimeout(2500);
const t=await p.evaluate(()=>[...document.querySelectorAll('.lchips .chip')].map(x=>x.textContent));
ck(t.some(x=>x.includes('رومن اردو')),'Urdu UI chip for Roman Urdu: '+t.join('|'));ck(t.some(x=>x.includes('تامل')),'Tamil chip: '+t.join('|'));
ck(!errs.length,'ur js errors '+errs[0]);
await b.close();console.log(bad?'FAILED':'OK new_ui_languages_1225');process.exit(bad?1:0)})();
