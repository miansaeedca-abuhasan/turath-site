// owner 28-12-2026: hadith card language choice = exactly two buttons (own language + «more languages») and a scrollable single-column list; phone and desktop
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const [w,h,n] of [[390,844,'phone'],[1280,800,'desktop']]) for(const ui of ['ur','en']){
 const p=await b.newPage({viewport:{width:w,height:h}});
 await p.addInitScript(u=>{localStorage.ui=u;localStorage.book='jami';localStorage.rptnote_en=1;localStorage.rptnote_ur=1;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261228e';localStorage.tkgeo=JSON.stringify({c:'XX',l:[],shown:1})},ui);
 await p.goto('http://localhost:8765/#/c/1/0');await p.reload();await p.waitForTimeout(4500);
 // list card
 const nb=await p.$$eval('article.card .trrow .trbtn[data-l]',e=>e.length);ck(nb<=1,n+' '+ui+' card: language buttons outside the list = '+nb);
 await p.click('article.card .tkmorebtn');await p.waitForTimeout(300);
 const r=await p.$eval('article.card .lpanel',e=>({h:e.clientHeight,sh:e.scrollHeight,n:e.children.length,lefts:new Set([...e.children].map(x=>Math.round(x.getBoundingClientRect().left))).size,ov:getComputedStyle(e).overflowY}));
 ck(r.n>=40,n+' '+ui+' list has all languages '+r.n);ck(r.sh>r.h*3&&r.ov==='auto',n+' '+ui+' list scrolls');ck(r.lefts===1,n+' '+ui+' one column');ck(r.h<=200,n+' '+ui+' list is short '+r.h);
 // single hadith page
 await p.goto('http://localhost:8765/#/h/1');await p.waitForTimeout(3500);
 const top=await p.$$eval('.langs > button',e=>e.length);ck(top===2,n+' '+ui+' single hadith: '+top+' buttons');
 await p.click('.langs .tkmorebtn');await p.waitForTimeout(300);
 const q=await p.$eval('.langs .lpanel',e=>({h:e.clientHeight,sh:e.scrollHeight,lefts:new Set([...e.children].map(x=>Math.round(x.getBoundingClientRect().left))).size}));
 ck(q.sh>q.h*3&&q.h<=200&&q.lefts===1,n+' '+ui+' single list scrolls, one column '+JSON.stringify(q));
 await p.close();}
await b.close();if(bad)process.exit(1);console.log('OK lang_panel_two_buttons_1228')})();
