const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,re] of [['fr',/Turath Khair Al-Quroon/],['ru',/Turath Khair Al-Quroon/],['en',/Sudman/]]){const p=await b.newPage({viewport:{width:390,height:844}});
await p.addInitScript(u=>{localStorage.ui=u;localStorage.book='jami';localStorage.newsDay=String(new Date().toDateString());localStorage.tkgeo=JSON.stringify({c:'XX',l:[],shown:1})},ui);
await p.goto('http://localhost:8765/#/c/1/0');await p.reload();await p.waitForTimeout(5000);
const t=await p.$eval('article.card .trrow',e=>e.innerText);if(!re.test(t)){console.log('FAIL',ui,t);bad=1}await p.close()}
const n=require('fs').readFileSync('news.json','utf8');if(!/16,552 احادیث\) ترجمہ از تراث خیر القرون/.test(n)){console.log('FAIL news');bad=1}
await b.close();if(bad)process.exit(1);console.log('ok translator name')})()
