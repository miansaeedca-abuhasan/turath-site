// owner 28-11-2026: quiz frame + answer bars follow the longest question/answer of the level, one size for every question, never full page
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{const b=await chromium.launch();
for(const [ui,vw] of [['ur',412],['ur',1366],['en',1366]]){const p=await(await b.newContext({viewport:{width:vw,height:880}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.addInitScript(u=>{localStorage.ui=u;localStorage.newsDay=String(new Date().toDateString())},ui);
await p.goto('http://localhost:8765/#/quiz');await p.waitForTimeout(2200);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(e=>e.remove()));
await p.click('.qzwk');await p.waitForTimeout(1000);await p.click('.qzcat');await p.waitForTimeout(1000);await p.click('.qzlv');await p.waitForTimeout(1800);
const m=async()=>p.evaluate(()=>{const r=s=>{const e=document.querySelector(s);if(!e)return null;const x=e.getBoundingClientRect();return[Math.round(x.width),Math.round(x.height)]};
 const os=[...document.querySelectorAll('.qzopt')].map(e=>Math.round(e.getBoundingClientRect().height));return{wrap:r('.qzwrap'),box:r('.qzbox'),prog:r('.qzprog'),os,pill:document.querySelector('.qzcount').textContent,vw:innerWidth}});
const a=await m();console.log(ui,vw,JSON.stringify(a));
await p.click('.qzopt');await p.waitForTimeout(900);const c=await m();
ck(a.box[0]===c.box[0]&&a.box[1]===c.box[1],ui+vw+': frame same size on every question');
ck(new Set(a.os.concat(c.os)).size===1,ui+vw+': all answer bars same height');
ck(a.prog[0]===a.box[0],ui+vw+': progress bar as wide as the frame');
ck(vw<600||a.box[0]<=40*16+2,ui+vw+': not full page on desktop ('+a.box[0]+')');
ck(a.box[0]<=vw,ui+vw+': fits screen');
if(ui==='ur')ck(/^سوال نمبر \d+ از \d+$/.test(a.pill),'pill says «سوال نمبر»');
ck(!errs.length,ui+vw+': no page errors '+errs.join('|'));await p.close()}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad)})();
