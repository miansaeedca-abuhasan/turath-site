const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
(async()=>{const b=await chromium.launch();const p=await b.newPage({serviceWorkers:'block',viewport:{width:1467,height:900}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsDay=new Date().toDateString();});
await p.goto('http://localhost:8765/index.html#/safar/irshad-al-haqq-al-athari');await p.waitForTimeout(5000);
const r=await p.evaluate(()=>{const m=document.querySelector('.sfmap svg')||document.querySelector('svg.sfmap');const q=document.querySelector('.sfmap');const box=q.getBoundingClientRect();const fl=[...q.querySelectorAll('.flagstop,.pinw,g[class*=stop]')].map(x=>x.getBoundingClientRect());const pts=[...q.querySelectorAll('.j-route-base')].map(x=>x.getBoundingClientRect());const w=Math.max(...pts.map(r=>r.right))-Math.min(...pts.map(r=>r.left)),h=Math.max(...pts.map(r=>r.bottom))-Math.min(...pts.map(r=>r.top));return{mapW:box.width,routeW:Math.max(w/box.width,h/box.height),country:[...q.querySelectorAll('.map-country')].map(t=>t.textContent)}});
console.log(JSON.stringify(r));
ok(r.routeW>0.55,'route fills at least 55% of the map width or height');ok(r.country.includes('پاکستان'),'country name is shown');
await b.close();process.exit(bad?1:0)})();
