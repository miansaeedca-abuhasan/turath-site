// owner 27-12-2026: Talkhis + Al-Jami al-Kamil hadith carry translation tabs: 4 buttons + scrollable «more languages» list (26 layer languages); country window
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const [ui,book,lang,start] of [['ur','jami','ckb','لە سەیدینا'],['en','jami','ml','സയ്യിദിനാ'],['ur','jamik','ru','Сейидина'],['fr','jami','fr','Sayyidina']]){
 const p=await b.newPage({viewport:{width:390,height:844}});
 await p.addInitScript(([u,k])=>{localStorage.ui=u;localStorage.book=k;localStorage.newsDay=String(new Date().toDateString());localStorage.tkgeo=JSON.stringify({c:'XX',l:[],shown:1});['ur','en','fr','ckb','ml','ru','ar'].forEach(c=>localStorage.setItem('rptnote_'+c,'1'))},[ui,book]);
 await p.goto('http://localhost:8765/#/c/1/0');await p.reload();await p.waitForTimeout(5000);
 ck(await p.$('article.card .tkmorebtn'),ui+book+' more button');
 const n=await p.$$eval('article.card .lpanel button',e=>e.length);ck(n>=26,'panel size '+n);ck((await p.$$eval('article.card .trrow > button',e=>e.length))===(['en','fr'].includes(ui)?2:1),'buttons: own language + more');
 if(lang===ui)await p.click('article.card .trrow > button[data-l='+lang+']');else{await p.click('article.card .tkmorebtn');await p.click('article.card .lpanel button[data-l='+lang+']');}await p.waitForTimeout(3500);
 const t=await p.$eval('article.card .tr',e=>e.innerText);ck(t.includes(start),ui+book+lang+' text: '+t.slice(0,40));
 if(lang==='ckb')ck(await p.$eval('article.card .tr p',e=>e.dir)==='rtl','ckb rtl');
 await p.close();}
 // country window
 const p=await b.newPage({viewport:{width:390,height:844}});
 await p.route('**/api/country',r=>r.fulfill({json:{c:'ID'}}));
 await p.addInitScript(()=>{localStorage.clear();localStorage.ui='en';localStorage.newsDay=String(new Date().toDateString())});
 await p.goto('http://localhost:8765/');await p.waitForTimeout(13000);
 const w=await p.$eval('.sheetbg',e=>e.innerText).catch(()=>'');ck(/indonesian/i.test(w)&&/country/.test(w),'country window: '+w);
 await p.click('.sheetbg button:has-text("Indonesian")');await p.waitForTimeout(300);
 ck(await p.evaluate(()=>localStorage.tkpref)==='id','pref saved');
 await b.close();if(bad)process.exit(1);console.log('ok')})();
