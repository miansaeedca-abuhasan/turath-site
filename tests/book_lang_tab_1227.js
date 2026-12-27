const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const ui of ['ur','en']){const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.addInitScript(u=>{localStorage.ui=u},ui);await p.goto('http://localhost:8765/#/s/mishkat');await p.waitForTimeout(6000);
const r=await p.evaluate(()=>{const c=document.querySelector('.lchips');if(!c)return null;const m=c.querySelector('.moretr');if(m)m.click();return {n:c.children.length,svg:!!(m&&m.querySelector('svg')),own:c.firstChild.className,panel:c.querySelectorAll('.lpanel .chip').length}});
console.log(ui,JSON.stringify(r),e.length);if(!r||r.n!==3||!r.svg||!/static/.test(r.own)||r.panel<2||e.length)bad=1;await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok book lang tab')})()
