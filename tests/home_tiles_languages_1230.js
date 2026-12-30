// owner 30-12-2026: home tiles and notes must not show English in other interface languages
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
const EN=['Islamic Topics','Biographies of Notables','Narrators Encyclopedia','Hadith narrators','Miscellaneous PDF Books','Verify','Save for offline use','Credits','Seerah','Duas','Al-Jame Al-Kamil (full, Arabic)','Talkhis Al-Jame Al-Kamil','Make daily recitation of the Quran your habit'];
(async()=>{const b=await chromium.launch();
for(const l of ['ja','th','wo','ckb','kn','tr','sw','ru','ko','ml']){const p=await b.newPage({viewport:{width:412,height:900}});
 await p.addInitScript(l=>{localStorage.ui=l;localStorage.lang=l;localStorage.newsDay=String(new Date().toDateString());localStorage.newsSeen='99999999z'},l);
 await p.goto('http://localhost:8765/#/',{waitUntil:'domcontentloaded'});await p.waitForTimeout(3000);
 const t=await p.evaluate(()=>document.body.innerText);
 for(const s of EN)ck(!t.includes(s),l+' still shows: '+s);
 await p.close()}
 // names of the Talkhis in the search hint
 await b.close();if(bad)process.exit(1);console.log('OK home_tiles_languages_1230')})();
