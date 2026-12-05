// owner 04-12-2026: whole phrase first, then at most 30 hadith holding >=80% of the words; vowel marks are removed from the search box
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=0;
await p.addInitScript(()=>{try{localStorage.gstab4='"ar"';localStorage.gsmode='exact'}catch(e){}});
await p.goto('http://localhost:8765/#/search');await p.waitForSelector('#gsq',{timeout:20000});
await p.fill('#gsq','حَتَّى يَبْلُغَ مِائَتَيْ دِرْهَمٍ، فَإِذَا بَلَغَ مِائَتَيْ دِرْهَمٍ فَفِيهَا خَمْسَةُ دَرَاهِمَ');await p.press('#gsq','Enter');
await p.waitForSelector('.gsnear',{timeout:60000}).catch(()=>{});
await p.waitForTimeout(3000);
const r=await p.evaluate(()=>({box:document.querySelector('#gsq').value,near:!!document.querySelector('.gsnear'),n:document.querySelectorAll('.gsres').length,t:[...document.querySelectorAll('.gsres summary')].map(s=>s.textContent).join('|'),cards:document.querySelectorAll('.gsres > *:not(summary)').length}));
if(/[ً-ْ]/.test(r.box)){console.log('FAIL vowels stay in box');bad++}
if(!r.near){console.log('FAIL no near section');bad++}
if(!/الأموال|Amwal/i.test(r.t)){console.log('FAIL Amwal',r.t.slice(0,400));bad++}
await b.close();if(bad)process.exit(1);console.log('PASS search_near_80',r.n)})()
