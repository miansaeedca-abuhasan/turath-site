// owner 04-12-2026: the single-hadith page of Al-Jami al-Kamil shows the Urdu translation (like the chapter list); no «﴿…﴾» double brackets
const fs=require('fs');const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
ck(!/«﴿[^«»]*?﴾»/.test(fs.readFileSync('daily.js','utf8')),'daily.js: verse without « »');ck(!fs.readFileSync('daily.js','utf8').includes('اللَّهُہ لَا إِلَهَ'),'daily.js verse typo');
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:420,height:900},serviceWorkers:'block'})).newPage();
await p.addInitScript(()=>{try{localStorage.newsSeen='20261204a';localStorage.newsDay=new Date().toDateString();localStorage.ui='ur';localStorage.lang='ur';localStorage.book='jamik'}catch(e){}});
await p.goto('http://localhost:8765/index.html#/h/11231?one');await p.waitForTimeout(6000);
const t=await p.evaluate(()=>document.querySelector('#view').innerText);
ck(/سیدنا ابی بن کعب/.test(t),'Urdu translation shown on the single page of 11231');ck(!/«\s*﴿/.test(t),'no «﴿ double brackets');
console.log(bad?'FAIL':'PASS jamik_single_translation');await b.close();process.exit(bad)})();
