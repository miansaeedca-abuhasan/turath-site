// owner 27-12-2026: the «report a mistake» window opens on every translated book (list page too), once per language
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const [ui,h] of [['ur','#/s/seeratency/1'],['ur','#/s/tabaqatur/1'],['ur','#/s/mishkat/1'],['en','#/s/adab/1'],['hi','#/s/bukhari/1'],['ur','#/s/shuabimanur/1']]){
 const p=await b.newPage({viewport:{width:390,height:844}});
 await p.addInitScript(u=>{localStorage.rptnote_force=1;localStorage.ui=u;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='20261227zi';localStorage.tkgeo=JSON.stringify({c:'XX',l:[],shown:1})},ui);
 await p.goto('http://localhost:8765/'+h);await p.waitForTimeout(8500);
 const w=await p.$eval('.sheetbg',e=>e.innerText).catch(()=>'');ck(w.length>40,ui+' '+h+' window');await p.close()}
 await b.close();if(bad)process.exit(1);console.log('OK report_window_books_1227')})();
