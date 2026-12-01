// Owner 30-11-2026: persons not yet built as detailed biographies (raw Siyar translation rows) also show
// each scholar's saying on its own line (splitSayings in index.html).
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:420,height:900}});
await pg.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString())});
await pg.goto('http://localhost:8765/index.html#/s/siyar/691');await pg.waitForSelector('.sbio-body p',{timeout:20000});
const ps=await pg.$$eval('.sbio-body p',a=>a.map(x=>x.textContent));
ck(ps.length>=18,'Fudayl lines: '+ps.length);
ck(ps.some(t=>/^\s*(?:\S+\s*)?عجلی نے کہا/.test(t))||ps.some(t=>t.startsWith('عجلی نے کہا')),'«عجلی نے کہا» starts its own line');
ck(!ps.some(t=>/۔ (?:عجلی|نسائی|دارقطنی) نے کہا:/.test(t)),'no glued scholars');
await br.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
