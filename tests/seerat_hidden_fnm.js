// Seerat Encyclopedia (6 volumes) public since 01-12-2026, footnote size site-wide, footnote click limited to its own page row (owner 28-11-2026)
const {chromium}=require('playwright');(async()=>{let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const b=await chromium.launch();
{const p=await b.newPage({viewport:{width:390,height:844}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/s/seeratency/1');await p.waitForTimeout(3500);
ok(await p.evaluate(()=>!!document.querySelector('.sr-toc')),'public visitor sees the Seerat Encyclopedia contents (published 01-12-2026)');
await p.goto('http://localhost:8765/index.html#/sec/seerah');await p.waitForTimeout(2500);
ok((await p.evaluate(()=>document.body.innerText)).includes('سیرت انسائیکلوپیڈیا'),'public: listed in Seerah folder');await p.close();}
{const p=await b.newPage({viewport:{width:390,height:844}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1';localStorage.tk_founder='{}'});
await p.goto('http://localhost:8765/index.html#/s/seeratency/1');await p.waitForTimeout(3500);
await p.evaluate(()=>{document.querySelector('.sr-tg').open=true});await p.waitForTimeout(400);
const r=await p.evaluate(()=>({toc:!!document.querySelector('.sr-toc .sr-tg'),cols:getComputedStyle(document.querySelector('.sr-tl')).display,first:(document.querySelector('.sr-te')||{}).getAttribute&&document.querySelector('.sr-te').getAttribute('href')}));
const lt=await p.evaluate(()=>{const h=document.querySelector('.sr-tgh');const m=getComputedStyle(h).backgroundColor.match(/[\d.]+/g).map(Number);const w=document.querySelector('.sr-tgh .saw');const k=/srgb/.test(getComputedStyle(h).backgroundColor)?255:1;return {lum:k*(m[0]+m[1]+m[2])/3,saw:w?getComputedStyle(w).textShadow:'none'}});
ok(lt.lum>200,'bab card colour is light '+lt.lum);
ok(r.toc&&r.cols==='grid'&&/#\/s\/seeratency\/n\/\d+/.test(r.first),'founder sees contents, 2 columns, links '+JSON.stringify(r));
await p.goto('http://localhost:8765/index.html#/s/seeratency/n/'+r.first.split('/').pop());await p.waitForTimeout(2500);
ok(await p.evaluate(()=>!!document.querySelector('.bkitem.sr')),'contents entry opens its page');
const fs=await p.evaluate(()=>{const e=document.createElement('sup');e.className='fnm';e.textContent='1';document.body.append(e);const c=getComputedStyle(e);return [c.height,c.minWidth]});
ok(fs[0]!=='0px'&&parseFloat(fs[0])<30,'footnote mark small '+fs);
await p.close();}
await b.close();console.log(bad?'FAILED '+bad:'OK');process.exit(bad?1:0)})();
