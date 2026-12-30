// owner 30-12-2026: 11 more Talkhis languages
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
const RX={bal:/[\u0600-\u06FF]/,el:/[\u0370-\u03FF]/,he:/[\u0590-\u05FF]/,ks:/[\u0600-\u06FF]/,ky:/[\u0400-\u04FF]/,no:/[A-Za-zæøå]/,pl:/[A-Za-złąęś]/,ro:/[A-Za-zăîșț]/,skr:/[\u0600-\u06FF]/,sv:/[A-Za-zåäö]/,uk:/[\u0400-\u04FF]/};
(async()=>{const b=await chromium.launch();
for(const l of Object.keys(RX)){
 const p=await b.newPage({viewport:{width:390,height:844}});
 await p.addInitScript(()=>{localStorage.ui='en';localStorage.book='jami';localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261230l'});
 await p.goto('http://localhost:8765/#/c/1/0');await p.reload();await p.waitForTimeout(4500);
 await p.evaluate(()=>{document.querySelectorAll('.sheetbg').forEach(x=>x.remove())});
 await p.click('article.card .tkmorebtn');await p.click('article.card .lpanel button[data-l='+l+']');await p.waitForTimeout(3500);
 const t=await p.$eval('article.card .tr',e=>e.innerText);ck(t.trim().length>30&&RX[l].test(t),l+' text');
 if(['he','bal','ks','skr'].includes(l))ck(await p.$eval('article.card .tr p',e=>e.dir)==='rtl',l+' rtl');
 await p.close();}
 const n=require('../news.json');for(const id of 'bcdefghijkl')ck(n.some(c=>c.id==='20261230'+id),'card '+id);
 await b.close();if(bad)process.exit(1);console.log('OK talkhis_11langs_1230')})();
