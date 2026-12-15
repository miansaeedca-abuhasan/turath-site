// owner 15-12-2026: Arabic inside Urdu text = ONE « » run, never «« »» or split in 3 brackets
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString());});
await p.goto('http://localhost:8765/#/s/seerah/1');await p.waitForTimeout(3000);
const r=await p.evaluate(()=>['آپ کا یہ فرمان کہ (فِي «جَذْرِ قُلُوبِ الرِّجَالِ») جذر سے مراد جڑ ہے۔','ساتھ ہے: «سَمِعَ سَامِعٌ بِحَمْدِ اللَّهِ وَحُسْنِ بَلَائِهِ» سن لیا۔','کہا: «أَكْبَرُ» اللہُ «أَكْبَرُ» ہے'].map(x=>{const n=window.paraEl(x,'ur');return [n.querySelectorAll('.arq').length,n.textContent]}));
console.log(JSON.stringify(r));
const bad=r.some(x=>/««|»»/.test(x[1]))||r[0][0]!==1||r[1][0]!==1||r[2][0]!==1;console.log(bad?'FAIL':'OK');await b.close();process.exit(bad?1:0)})();
