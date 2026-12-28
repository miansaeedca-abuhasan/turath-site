// owner 27-12-2026: 6 more Talkhis languages (ce ko mr te th vi) + language-list order + the «report a mistake» window once per language
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const [l,start] of [['as',''],['my',''],['kn',''],['sd',''],['si','']]){
 const p=await b.newPage({viewport:{width:390,height:844}});
 await p.addInitScript(()=>{localStorage.rptnote_force=1;localStorage.ui='en';localStorage.book='jami';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261228f';localStorage.tkgeo=JSON.stringify({c:'XX',l:[],shown:1})});
 await p.goto('http://localhost:8765/#/c/1/0');await p.reload();await p.waitForTimeout(4500);
 await p.click('article.card .tkmorebtn');await p.click('article.card .lpanel button[data-l='+l+']');await p.waitForTimeout(3500);
 const t=await p.$eval('article.card .tr',e=>e.innerText);ck(t.trim().length>30,l+' translation text');const RX={as:/[\u0980-\u09FF]/,my:/[\u1000-\u109F]/,kn:/[\u0C80-\u0CFF]/,sd:/[\u0600-\u06FF]/,si:/[\u0D80-\u0DFF]/};ck(RX[l].test(t),l+' script');
 if(l==='sd')ck(await p.$eval('article.card .tr p',e=>e.dir)==='rtl','sd rtl');
 await p.waitForTimeout(3000);
 const w=await p.$eval('.sheetbg',e=>e.innerText).catch(()=>'');ck(w.length>40,l+' report window: '+w.slice(0,60));
 await p.close();}
 // list order: ar, ur, rur, en, then a,b,c,d by English name
 {const p=await b.newPage({viewport:{width:390,height:844}});
 await p.addInitScript(()=>{localStorage.rptnote_ur=1;localStorage.ui='ur';localStorage.book='jami';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261228f';localStorage.tkgeo=JSON.stringify({c:'XX',l:[],shown:1})});
 await p.goto('http://localhost:8765/#/c/1/0');await p.reload();await p.waitForTimeout(4500);
 await p.click('article.card .tkmorebtn');
 const ls=await p.$$eval('article.card .lpanel button[data-l]',e=>e.map(x=>x.dataset.l));
 ck(ls.slice(0,2).join()==='rur,en'||ls.slice(0,3).join()==='rur,en,bn','order head '+ls.slice(0,4));
 const LEN={bn:'Bengali',bs:'Bosnian',ce:'Chechen',de:'German',es:'Spanish',fil:'Filipino'};const rest=ls.filter(l=>!['ar','ur','rur','en'].includes(l));
 ck(rest.indexOf('az')<rest.indexOf('bn')&&rest.indexOf('bn')<rest.indexOf('bs')&&rest.indexOf('bs')<rest.indexOf('ce'),'alphabetical '+rest.slice(0,8));
 const tx=await p.$$eval('article.card .lpanel button[data-l]',e=>Object.fromEntries(e.map(x=>[x.dataset.l,x.textContent])));
 ck(tx.as==='آسامی'&&tx.my==='برمی'&&tx.kn==='کنڑ'&&tx.sd==='سندھی'&&tx.si==='سنہالا','Urdu names of the 5 languages '+JSON.stringify([tx.as,tx.my,tx.kn,tx.sd,tx.si]));
 ck(rest.indexOf('as')<rest.indexOf('az')&&rest.indexOf('bs')<rest.indexOf('my')&&rest.indexOf('my')<rest.indexOf('ce')&&rest.indexOf('kn')<rest.indexOf('kk')&&rest.indexOf('sd')<rest.indexOf('si')&&rest.indexOf('si')<rest.indexOf('so'),'alphabetical by English name for the 5 new languages');
 await p.close();}
 await b.close();if(bad)process.exit(1);console.log('OK talkhis_5langs_1228')})();
