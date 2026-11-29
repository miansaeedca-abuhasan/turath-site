// owner 28-11-2026: home tile «متفرق pdf کتب» (#/sec/misc) stands where «تذکرہ مشاہیر» stood; «تذکرہ مشاہیر» took the place of «شرح تحفۃ المتقین»
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:420,height:900}})).newPage();
await p.addInitScript(()=>{try{localStorage.newsSeen='20261128a';localStorage.newsDay=new Date().toDateString();localStorage.ui='ur';localStorage.lang='ur'}catch(e){}});
await p.goto('http://localhost:8765/index.html');await p.waitForSelector('.tile',{timeout:20000});await p.waitForTimeout(1500);
const t=await p.evaluate(()=>[...document.querySelectorAll('.tiles .tile')].map(x=>(x.querySelector('img')?.getAttribute('src')||'').replace(/^.*\//,'').replace('.png','')));
ck(t[10]==='tazkira','tazkira at the old Tuhfa place: '+t.slice(8,13));ck(!t.includes('tuhfa_sharh'),'no Tuhfa tile on home');ck(t.indexOf('misc_pdf')===t.indexOf('rijal_search')+1,'misc_pdf tile at the old tazkira place');
await p.goto('http://localhost:8765/index.html#/sec/misc');await p.waitForTimeout(2000);
ck(await p.evaluate(()=>/متفرق/.test(document.body.innerText)),'section opens with its name');
ck(await p.evaluate(()=>{const a=[...document.querySelectorAll('a.srow2')];return a.length===4&&a.every(x=>/^https:\/\/archive\.org\/download\/.*\.pdf$/.test(x.href)&&x.target==='_blank')&&/جرح و تعدیل/.test(a[0].innerText)&&/لاجپوری/.test(a[0].innerText)}),'4 books, each opens its PDF link directly');
const L=await p.evaluate(()=>[...document.querySelectorAll('a.miscpdf')].map(a=>a.href+'|'+a.target));ck(L.length===4&&L.every(x=>/^https:\/\/archive\.org\/download\/[^|]+\.pdf\|_blank$/.test(x)),'4 books open straight from their PDF link '+L.join(' '));
await p.goto('http://localhost:8765/index.html#/sec/tazkira');await p.waitForTimeout(2000);ck(await p.evaluate(()=>/تذکرہ/.test(document.body.innerText)),'tazkira section still opens');
console.log(bad?'FAILED':'OK');await b.close();process.exit(bad)})();
