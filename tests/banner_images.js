// illustrated banners (owner 28-11-2026): saheefaaliur headings use banners/b2a.webp; classes bni1a..bni4b exist; other books untouched
const {chromium}=require('playwright');(async()=>{let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/s/saheefaaliur/2');await p.waitForTimeout(3000);
ok(await p.evaluate(()=>{const h=document.querySelector('.bkitem .subh,.bkitem .phead');return !!h&&getComputedStyle(h).borderImageSource.indexOf('b2a.webp')>0}),'banner image on saheefaaliur heading');
await p.goto('http://localhost:8765/index.html#/s/difaesahabaur/2');await p.waitForTimeout(3000);
ok(await p.evaluate(()=>{const h=document.querySelector('.bkitem .subh,.bkitem .phead');return !h||getComputedStyle(h).borderImageSource==='none'}),'no banner on other books');
await p.goto('http://localhost:8765/index.html#/s/amalyawm/3');await p.waitForTimeout(3500);
ok(await p.evaluate(()=>{const e=document.querySelector('.pgno.pgs .pgb');return !!e&&getComputedStyle(e).backgroundImage.indexOf('pg2.webp')>0&&/الصفحة/.test(document.querySelector('.pgno.pgs').innerText)}),'single-volume page number uses the same rectangle banner as multi-volume and keeps its word');
await b.close();console.log(bad?'FAILED '+bad:'OK');process.exit(bad?1:0)})();
