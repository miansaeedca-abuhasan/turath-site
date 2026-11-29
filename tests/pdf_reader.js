// owner 28-11-2026: PDFs of «متفرق pdf کتب» are read INSIDE the app (pdf.js, lazily loaded), the reading place is remembered, the page stays light
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
const PDF=fs.readFileSync(__dirname+'/fixtures/pdf_test.pdf');
(async()=>{const b=await chromium.launch();
async function ctx(fail){const c=await b.newContext({viewport:{width:400,height:800}}),p=await c.newPage();const reqs=[];
 await p.addInitScript(()=>{try{localStorage.newsSeen='20261128a';localStorage.newsDay=new Date().toDateString();localStorage.ui='ur';localStorage.lang='ur'}catch(e){}});
 p.on('request',r=>reqs.push(r.url()));
 await p.route('**/api/pdf*',r=>fail?r.fulfill({status:502,body:'x'}):r.fulfill({status:200,contentType:'application/pdf',headers:{'accept-ranges':'none'},body:PDF}));
 return {c,p,reqs}}
{const {c,p,reqs}=await ctx(false);
 await p.goto('http://localhost:8765/index.html#/sec/misc');await p.waitForSelector('a.srow2',{timeout:20000});await p.waitForTimeout(800);
 ck(!reqs.some(u=>/pdfjs|pdfreader/.test(u)),'reader code is NOT loaded while the list is shown');
 await p.click('a.srow2[href="#/pdf/0"]');await p.waitForSelector('.pdfp canvas',{timeout:30000});
 ck(reqs.some(u=>/pdfjs\/pdf\.min\.mjs/.test(u)),'reader code loaded on demand');
 ck(await p.evaluate(()=>location.hash==='#/pdf/0'&&document.querySelectorAll('.pdfp').length===30),'in-app reader with 30 pages (no new window)');
 ck(await p.evaluate(()=>/صفحہ 1 از 30/.test(document.querySelector('.pdfi').textContent)),'page indicator');
 // read down to page ~12
 const y12=await p.evaluate(()=>document.querySelectorAll('.pdfp')[11].getBoundingClientRect().top+scrollY);
 await p.evaluate(y=>scrollTo(0,y),y12);await p.waitForTimeout(1500);
 const st=await p.evaluate(()=>JSON.parse(localStorage.pdfpos_0||'null'));ck(st&&st.p===12,'reading place saved: '+JSON.stringify(st));
 const n=await p.evaluate(()=>document.querySelectorAll('.pdfp canvas').length);ck(n>0&&n<=10,'only pages near the screen are drawn: '+n);
 // far scroll frees old pages
 await p.evaluate(()=>scrollTo(0,document.body.scrollHeight));await p.waitForTimeout(1500);
 const n2=await p.evaluate(()=>document.querySelectorAll('.pdfp canvas').length);ck(n2<=10,'after a long scroll still few canvases: '+n2);
 await p.evaluate(y=>scrollTo(0,y),y12);await p.waitForTimeout(1200);
 await p.goBack();await p.waitForTimeout(1500);ck(await p.evaluate(()=>location.hash==='#/sec/misc'&&!!document.querySelector('a.srow2')),'Back returns to the list');
 await p.click('a.srow2[href="#/pdf/0"]');await p.waitForSelector('.pdfp canvas',{timeout:30000});await p.waitForTimeout(1500);
 const r=await p.evaluate(()=>{const t=[...document.querySelectorAll('.pdfp')][11].getBoundingClientRect().top;return {t,i:document.querySelector('.pdfi').textContent}});
 ck(r.t<400&&r.t>-300&&/صفحہ 12 از 30/.test(r.i),'book reopens where it was left (page 12): '+JSON.stringify(r));
 await c.close()}
{const {c,p}=await ctx(true);
 await p.goto('http://localhost:8765/index.html#/pdf/1');await p.waitForSelector('.pdfmsg',{timeout:20000});await p.waitForTimeout(2500);
 ck(await p.evaluate(()=>/نہیں کھل سکی/.test(document.querySelector('.pdfmsg').textContent)&&!!document.querySelector('.pdfmsg a[href*="archive.org/download/dumbooks/AKHBAR"]')),'failure shows a message and an «open in a new window» link');
 await c.close()}
console.log(bad?'FAILED':'OK');await b.close();process.exit(bad)})();
