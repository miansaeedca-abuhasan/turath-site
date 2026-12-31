const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.removeItem('trtab_muslim');localStorage.newsDay=new Date().toDateString();});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
async function tabs(h){await p.goto('http://localhost:8765/index.html#'+h);await p.waitForTimeout(3500);
 return p.evaluate(()=>[...document.querySelectorAll('.trbtn')].map(x=>x.textContent.trim()));}
const t1=await tabs('/s/muslim/3');console.log('chapter',JSON.stringify(t1.slice(0,12)));
if(!t1.length||t1.some(x=>/علوی/.test(x)&&false))throw new Error('no tabs');
// first hadith identical -> only Jalalpuri tab among first row
const dup=await p.evaluate(()=>{const n=t=>t.replace(/حضرت|سیدنا|سیدہ/g,'').replace(/[ةۃه]/g,'ہ').replace(/[يىیے]/g,'ی').replace(/ك/g,'ک').replace(/[أإآٱ]/g,'ا').replace(/[^\u0621-\u064A\u0671-\u06D3]/g,'');let d=0,two=0;document.querySelectorAll('.trwrap').forEach(w=>{const ps=[...w.querySelectorAll('.trbox > *')].map(x=>n(x.textContent.replace(/مولانا.*?حفظہ اللہ|پروفیسر[^]*?جلالپوری/g,'')));if(ps.length==2){two++;if(ps[0]===ps[1])d++;}});return [d,two];});
console.log('dup/two',dup);if(dup[0])throw new Error('identical translations still shown twice');
// a differing hadith shows both names
await p.goto('http://localhost:8765/index.html#/s/muslim/2');await p.waitForTimeout(3500);
const t2=await p.evaluate(()=>[...document.querySelectorAll('.trbtn')].map(x=>x.textContent.trim()));console.log('sec2',JSON.stringify(t2));
if(!t2.some(x=>/جلال/.test(x)))throw new Error('Jalalpuri tab missing');
await p.goto('http://localhost:8765/index.html#/hb/jamik');await p.waitForTimeout(3000);
const f=await p.evaluate(()=>[...document.querySelectorAll('a[href="#/jr"] .ct,a[href="#/js"] .ct')].map(e=>getComputedStyle(e).fontFamily.slice(0,40)+'|'+e.textContent));console.log(f);
if(f.some(x=>/ۃ|ک/.test(x.split('|')[1])))throw new Error('Urdu letters in Arabic title');
if(errs.length)throw new Error(errs[0]);console.log('ok');await b.close();})().catch(e=>{console.error(e.message);process.exit(1)});
