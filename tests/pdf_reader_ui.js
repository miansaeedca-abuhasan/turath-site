// owner 29-11-2026: PDF reader strip: small + transparent, page "1 / N" in English digits, share button inside the strip (not a bar above), slow auto-scroll,
// the WHOLE page fits the screen (phone portrait, phone landscape, desktop); author line in the misc list uses Mehr Nastaliq
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
const PDF=fs.readFileSync(__dirname+'/fixtures/pdf_test.pdf');
(async()=>{const b=await chromium.launch();
for(const [nm,w,h] of [['phone portrait',400,800],['phone landscape',800,380],['desktop',1400,900]]){
 const c=await b.newContext({viewport:{width:w,height:h}}),p=await c.newPage();
 await p.addInitScript(()=>{try{localStorage.newsSeen='20261129a';localStorage.newsDay=new Date().toDateString();localStorage.ui='ur';localStorage.lang='ur'}catch(e){}});
 await p.route('**/api/pdf*',r=>r.fulfill({status:200,contentType:'application/pdf',headers:{'accept-ranges':'none'},body:PDF}));
 await p.goto('http://localhost:8765/index.html#/sec/misc');await p.waitForSelector('a.srow2',{timeout:20000});
 if(nm==='phone portrait'){const f=await p.evaluate(()=>getComputedStyle(document.querySelector('.mrow .sar')).fontFamily);ck(/Mehr Nastaliq/.test(f),'author line font: '+f)}
 await p.click('a.srow2[href="#/pdf/0"]');await p.waitForSelector('.pdfp canvas',{timeout:30000});await p.waitForTimeout(1200);
 const r=await p.evaluate(()=>{const bar=document.querySelector('.pdfbar'),bb=bar.getBoundingClientRect(),pg=document.querySelector('.pdfp').getBoundingClientRect(),ap=document.querySelector('.appbar');
  return {info:document.querySelector('.pdfi').textContent,share:!!bar.querySelector('.mshare'),barTop:!!document.querySelector('.mscbar button.mshare'),bh:bb.height,bg:getComputedStyle(bar).backgroundColor,ph:pg.height,pw:pg.width,vh:innerHeight,vw:innerWidth,apH:ap?ap.offsetHeight:0,auto:!!bar.querySelector('.pdfa')}});
 ck(/^\d+ \/ 30$/.test(r.info),nm+': page indicator in English digits «'+r.info+'»');
 ck(r.share&&!r.barTop,nm+': share button inside the strip, no share bar above');
 ck(r.bh<=34&&/rgba\(.*0?\.\d+\)/.test(r.bg),nm+': strip small ('+Math.round(r.bh)+'px) and transparent '+r.bg);
 ck(r.ph<=r.vh-r.apH+1&&r.pw<=r.vw,nm+': whole page fits the screen (page '+Math.round(r.pw)+'x'+Math.round(r.ph)+' in '+r.vw+'x'+r.vh+')');
 ck(r.auto,nm+': auto-scroll button');
 if(nm==='phone portrait'){const y0=await p.evaluate(()=>scrollY);await p.click('.pdfa');await p.waitForTimeout(2500);const y1=await p.evaluate(()=>scrollY);
  ck(y1>y0&&(y1-y0)<150,'auto-scroll moves slowly: '+(y1-y0)+'px in 2.5 s');
  await p.click('.pdfa');const y2=await p.evaluate(()=>scrollY);await p.waitForTimeout(800);ck(await p.evaluate(()=>scrollY)===y2,'auto-scroll stops on the button')}
 await c.close()}
console.log(bad?'FAILED':'OK');await b.close();process.exit(bad)})();
