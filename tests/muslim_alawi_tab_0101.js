const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({serviceWorkers:'block',viewport:{width:430,height:900}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.removeItem('trtab_muslim');localStorage.newsDay=new Date().toDateString();});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/index.html#/s/muslim/2');await p.waitForTimeout(3500);
const names=await p.evaluate(()=>[...document.querySelectorAll('.trbtn')].map(x=>x.textContent.trim()));
if(!names.some(x=>/علوی/.test(x))||!names.some(x=>/جلال/.test(x)))throw new Error('two translator tabs missing '+JSON.stringify(names.slice(0,4)));
// open Alawi tab of the first hadith that has a sharh
const r=await p.evaluate(()=>{const bt=[...document.querySelectorAll('.trbtn')].find(x=>/علوی/.test(x.textContent));bt.click();
 const w=bt.closest('.trwrap');const pan=w.querySelector('.trpanel.u2');return{hidden:pan.hidden,text:pan.textContent.slice(0,80)}});
if(r.hidden)throw new Error('Alawi panel hidden after click');
await p.waitForTimeout(400);
const fold=await p.evaluate(()=>{const f=document.querySelector('.trpanel.u2:not([hidden]) .ftab, .trpanel.u2:not([hidden]) details');return f?f.textContent.slice(0,40):null});
console.log('tabs',names.slice(0,2),'panel',r.text,'fold',fold);
await p.screenshot({path:'/tmp/muslim_alawi.png'});
if(errs.length)throw new Error(errs[0]);console.log('ok');await b.close();})().catch(e=>{console.error(e.message);process.exit(1)});
