// banner heading styles (owner 28-11-2026): saheefaaliur headings are teal/gold plaques; other books untouched
const {chromium}=require('playwright');(async()=>{let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/s/saheefaaliur/1');await p.waitForTimeout(3500);
ok(await p.evaluate(()=>document.body.dataset.bk)==='saheefaaliur','body data-bk set');
const r=await p.evaluate(()=>{const h=document.querySelector('.bkitem .subh,.bkitem .phead');return h?{cp:getComputedStyle(h).clipPath,c:getComputedStyle(h).color,over:document.documentElement.scrollWidth>innerWidth}:null});
ok(r&&r.cp.startsWith('polygon')&&r.c==='rgb(255, 255, 255)'&&!r.over,'plaque heading '+JSON.stringify(r));
await p.screenshot({path:'/tmp/bn_saheefa.png'});
await p.goto('http://localhost:8765/index.html#/s/difaesahabaur/1');await p.waitForTimeout(3000);
ok(await p.evaluate(()=>{const h=document.querySelector('.bkitem .subh,.bkitem .phead');return !h||getComputedStyle(h).clipPath==='none'}),'other books unchanged');
for(const [k,col] of [['difaesahabaur','rgb(246, 231, 176)'],['shaansahabaur','rgb(255, 255, 255)']]){await p.goto('http://localhost:8765/index.html#/s/'+k+'/2');await p.waitForTimeout(3000);
ok(await p.evaluate(c=>{const h=document.querySelector('.bkitem .subh,.bkitem .phead');return !!h&&getComputedStyle(h).color===c&&getComputedStyle(h,'::before').content==='none'},col),'banner heading on '+k);}
await b.close();console.log(bad?'FAILED '+bad:'OK');process.exit(bad?1:0)})();
