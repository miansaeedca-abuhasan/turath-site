// owner 15-12-2026: «اللہُ أَكْبَرُ اللہُ أَكْبَرُ» in Urdu text = ONE « » run, not «اللہُ «أَكْبَرُ» اللہُ «أَكْبَرُ»»
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString());});
await p.goto('http://localhost:8765/#/s/seerah/1');await p.waitForTimeout(3000);
const r=await p.evaluate(()=>{const t=x=>{const n=window.paraEl(x,'ur');return [n.querySelectorAll('.arq').length,n.textContent]};
 return [t('آپ نے ایک آدمی کو کہتے ہوئے سنا: اللہُ أَكْبَرُ اللہُ أَكْبَرُ تو فرمایا: فطرت پر ہے'),t('پھر اس نے کہا: أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللہُ أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللہُ تو فرمایا'),t('اللہ تعالیٰ نے فرمایا: اللہُ تو بخشنے والا ہے')]});
console.log(JSON.stringify(r));
const bad=r[0][0]!==1||r[1][0]!==1||r[2][0]!==0;console.log(bad?'FAIL':'OK');await b.close();process.exit(bad?1:0)})();
