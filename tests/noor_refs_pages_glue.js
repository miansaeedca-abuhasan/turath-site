// owner 09-12-2026: Noor al-Huda – verse reference «[سورۃ: ۱۲]» (not «(محمد:2)»), whole translation (also the part after a page break) inside the verse card, page range of a long row, no glued words / «ئو»
const {chromium}=require('playwright'),fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{
let all='';for(const f of fs.readdirSync('coll').filter(x=>/^tafsirnoor_ur_/.test(x)))all+=fs.readFileSync('coll/'+f,'utf8');
ck((all.match(/﴾\s*\([ء-يً-ْ ]{2,20}:\s?\d+\)/g)||[]).length<15,'no «﴾ (surah:5)» round-bracket verse reference left (the rest are bad printed numbers or non-surah names)');
ck(/\[محمد: ۲\]/.test(all)&&/\[آل عمران: ۳۱\]/.test(all),'«[محمد: ۲]» and «[آل عمران: ۳۱]» present');
ck(!/نہیںکرتے|کریںگے|جنہوںنے|نہیںہے/.test(all),'glued words «نہیںکرتے» «کریںگے» «جنہوںنے» «نہیںہے» gone');
ck(!/پہلوئوں|جائو|پائوں/.test(all)&&/پہلوؤں/.test(all),'«ئو» -> «ؤ» (پہلوؤں)');
const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:420,height:900}})).newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsSeen='99999999z';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/index.html#/s/tafsirnoor/n/111');await p.waitForSelector('.nay',{timeout:15000});
ck(await p.$eval('.nay',e=>e.textContent.includes('ہمیشہ رہیں گے')&&e.querySelectorAll(':scope>p').length>=3),'row 111: the translation tail «ہمیشہ رہیں گے» is inside the card');
ck(await p.$eval('.pgno',e=>/۱۷۶[–-]۱۷۹/.test(e.textContent)),'row 111 label shows the page range ۱۷۶–۱۷۹');
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad)})();
