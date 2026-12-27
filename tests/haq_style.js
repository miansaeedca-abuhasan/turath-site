// owner 26-12-2026: Al-Haq as-Sarih style – verses vocalized with [ref], Arabic in « » (own colour), no (Arabic) brackets, Arabic takhrij whole in Arabic font
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:412,height:900}})).newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsDay=String(new Date().toDateString());localStorage.removeItem('mkpub_mishkat');localStorage.removeItem('trtab_mishkat')});
await p.goto('http://localhost:8765/index.html#/s/mishkat/n/105');await p.waitForTimeout(4500);await p.reload();await p.waitForTimeout(4500);
await p.evaluate(()=>{document.querySelector('.trbtn.h').click()});await p.waitForTimeout(400);
await p.evaluate(()=>{document.querySelector('.trpanel.h .ftab').click()});await p.waitForTimeout(2500);
const r=await p.evaluate(()=>{const e=document.querySelector('.trpanel.h .fpanel');const a=e.querySelector('.arq');return {n:e.querySelectorAll('.arq').length,col:a?getComputedStyle(a).color:'',ff:a?getComputedStyle(a).fontFamily:'',txt:e.innerText,tk:[...document.querySelectorAll('.trpanel.h .tkrow')].map(x=>x.lang||x.firstChild&&x.firstChild.lang)}});
console.log(r.n,r.col,r.ff.slice(0,40),r.tk.join(','));
ck(r.n>0,'arabic spans exist in sharh');ck(r.col==='rgb(27, 138, 143)','own colour '+r.col);
ck(!/\([^()]*[\u064B-\u0652][^()]*\)/.test(r.txt),'no vocalized Arabic inside round brackets');
await b.close();if(bad)process.exit(1);console.log('ok')})();
