// owner 28-11-2026: quiz look = green question pill + gold question frame + answer bars (coloured end, colourful ring); Urdu/Arabic ring on the right, other languages mirrored
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{for(const f of ['qring','qopt1','qopt2','qopt3','qopt4','qbox','qpill'])ck(fs.existsSync(__dirname+'/../banners/'+f+'.webp'),f+'.webp exists');
const b=await chromium.launch();
for(const ui of ['ur','en','ar']){const p=await(await b.newContext({viewport:{width:412,height:880}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.addInitScript(u=>{localStorage.ui=u;localStorage.newsDay=String(new Date().toDateString())},ui);
await p.goto('http://localhost:8765/#/quiz');await p.waitForTimeout(2200);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(e=>e.remove()));
await p.click('.qzwk');await p.waitForTimeout(1000);await p.click('.qzcat');await p.waitForTimeout(1000);await p.click('.qzlv');await p.waitForTimeout(1800);
const r=await p.evaluate(()=>{const q=document.querySelector('.qzv2'),k=document.querySelector('.qzopt .qzk').getBoundingClientRect(),o=document.querySelector('.qzopt').getBoundingClientRect(),t=document.querySelector('.qzopt>span:last-child').getBoundingClientRect(),cap=getComputedStyle(document.querySelector('.qzopt'),'::before').transform;
 return{dir:q.getAttribute('dir'),ringSide:(k.left+k.width/2)>(o.left+o.width/2)?'right':'left',flip:cap!=='none',n:document.querySelectorAll('.qzopt').length,keys:[...document.querySelectorAll('.qzk')].map(x=>x.textContent).join(''),pill:!!document.querySelector('.qzpillw .qzcount'),box:!!document.querySelector('.qzbox .qztext'),overlap:(()=>{const a=document.querySelector('.qzopt .qzk').getBoundingClientRect(),c=document.querySelector('.qzopt>span:last-child').getBoundingClientRect();return a.left<c.right-2&&a.right>c.left+2})()}});
console.log(ui,JSON.stringify(r));
const rtl=r.dir==='rtl';ck(r.pill&&r.box&&r.n===4,ui+': pill, frame, 4 answers');
ck(rtl?r.ringSide==='right'&&!r.flip:r.ringSide==='left'&&r.flip,ui+': ring side and end mirrored correctly ('+r.dir+')');ck(!r.overlap,ui+': ring does not cover the answer text');ck(!errs.length,ui+': no errors '+errs[0]);await p.context().close()}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad)})();
