const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad=1};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:420,height:900}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.tk_founder='1';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/#/safar');await p.waitForSelector('.sfr a.card');
const hs=await p.$$eval('.sfr a.card',a=>a.map(x=>x.getAttribute('href').split('/').pop()));
ok(JSON.stringify(hs.slice(0,10))===JSON.stringify(['abu-bakr-al-siddiq','umar-ibn-al-khattab','uthman-ibn-affan','ali-ibn-abi-talib','talha-ibn-ubayd-allah','al-zubayr-ibn-al-awwam','abd-al-rahman-ibn-awf','sad-ibn-abi-waqqas','said-ibn-zayd','abu-ubayda-ibn-al-jarrah']),'ten promised first');
ok(hs.indexOf('abd-allah-ibn-masud')===10,'Badr companions follow');ok(hs.indexOf('abu-hurayra')>hs.indexOf('khabbab-ibn-al-aratt'),'later companions after Badr');
ok(hs.indexOf('marwan-ibn-al-hakam')>hs.indexOf('malik')-1&&hs.indexOf('marwan-ibn-al-hakam')>hs.indexOf('abu-hurayra'),'Marwan stands among the later scholars, not the Companions');const bi=await p.$$eval('.sfr a.card',a=>a.length);ok(bi===1061,'1061 persons');
for(const h of ['#/hb','#/']){await p.goto('http://localhost:8765/'+h);await p.waitForTimeout(1500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
const n=await p.evaluate(()=>[...document.querySelectorAll('.ct.arfx,.tile.arfx')].filter(e=>/الجامع الک|تلخیص الجامع/.test(e.textContent)).length);ok(n===0,h+' Jami/Talkhis Urdu names are not in Arabic font')}
await b.close();process.exit(bad)})();
