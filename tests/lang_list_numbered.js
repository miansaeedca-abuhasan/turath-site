const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:420,height:860}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/#/home');await p.waitForTimeout(1500);await p.evaluate(()=>{document.querySelectorAll('#splash,.splash,video').forEach(x=>x.remove())});
await p.evaluate(()=>document.querySelector('#uilang').click());await p.waitForTimeout(800);const q=await p.evaluate(()=>document.querySelectorAll('.langitem').length+' '+document.querySelectorAll('.sheetbg').length);console.log(q);
const r=await p.evaluate(()=>{const it=[...document.querySelectorAll('.langlist .langitem')];return{n:it.length,first:it.slice(0,4).map(x=>x.innerText.replace(/\s+/g,' ')),h:[...new Set(it.map(x=>Math.round(x.getBoundingClientRect().height)))],fs:[...new Set(it.map(x=>getComputedStyle(x.querySelector('.lnm')).fontSize))]}});
console.log(JSON.stringify(r));
if(r.n<50||!/^1-/.test(r.first[0])||!/^2-/.test(r.first[1])||errs.length){console.log('FAIL',errs);process.exit(1)}
await p.screenshot({path:'/tmp/lang1.png'});console.log('OK');await b.close();})();
