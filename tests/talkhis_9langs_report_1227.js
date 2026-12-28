// owner 27-12-2026: 9 more Talkhis languages (fil it ja jv tg tt tk ug wo) + the «report a mistake» window once per language
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const [l,start] of [['fil','Sayyidina'],['it',''],['ja',''],['jv',''],['tg',''],['tt',''],['tk',''],['ug',''],['wo','']]){
 const p=await b.newPage({viewport:{width:390,height:844}});
 await p.addInitScript(()=>{localStorage.rptnote_force=1;localStorage.ui='en';localStorage.book='jami';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261227zi';localStorage.tkgeo=JSON.stringify({c:'XX',l:[],shown:1})});
 await p.goto('http://localhost:8765/#/c/1/0');await p.reload();await p.waitForTimeout(4500);
 await p.click('article.card .tkmorebtn');await p.click('article.card .lpanel button[data-l='+l+']');await p.waitForTimeout(3500);
 const t=await p.$eval('article.card .tr',e=>e.innerText);ck(t.trim().length>30,l+' translation text');
 if(l==='ug')ck(await p.$eval('article.card .tr p',e=>e.dir)==='rtl','ug rtl');
 await p.waitForTimeout(3000);
 const w=await p.$eval('.sheetbg',e=>e.innerText).catch(()=>'');ck(w.length>40,l+' report window: '+w.slice(0,60));
 await p.close();}
 // once only + Urdu text + report button opens report box
 const p=await b.newPage({viewport:{width:390,height:844}});
 await p.addInitScript(()=>{localStorage.rptnote_force=1;if(!sessionStorage.i0){sessionStorage.i0=1;localStorage.removeItem('rptnote_ur')}localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261227zi';localStorage.tkgeo=JSON.stringify({c:'XX',l:[],shown:1})});
 await p.goto('http://localhost:8765/#/s/bukhari/n/1');await p.reload();await p.waitForTimeout(7500);
 const w=await p.$eval('.sheetbg',e=>e.innerText).catch(()=>'');ck(w.includes('اگر اس ترجمہ میں کہیں کوئی غلطی')&&w.includes('جزاکم اللہ خیرا'),'urdu window: '+w.slice(0,50));
 await p.click('.sheetbg .tbtn:first-child');await p.waitForTimeout(500);ck(await p.$('.rpbg'),'report box opens');
 await p.keyboard.press('Escape');await p.reload();await p.waitForTimeout(7500);ck(!(await p.$('.sheetbg')),'not shown twice');
 await b.close();if(bad)process.exit(1);console.log('OK talkhis_9langs_report_1227')})();
