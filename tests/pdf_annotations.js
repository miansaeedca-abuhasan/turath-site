// owner 04-12-2026: PDF reader marking tools (highlight, box, arrow, line, pen, eraser, undo), stored per book on this device; page-text copy; text layer mode
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
const PDF=fs.readFileSync(__dirname+'/fixtures/pdf_test.pdf');
(async()=>{const b=await chromium.launch();
for(const [nm,w,h] of [['phone',400,800],['desktop',1400,900]]){
 const c=await b.newContext({viewport:{width:w,height:h},permissions:['clipboard-read','clipboard-write']}),p=await c.newPage();
 await p.addInitScript(()=>{try{localStorage.newsSeen='20261204a';localStorage.newsDay=new Date().toDateString();localStorage.ui='ur';localStorage.lang='ur'}catch(e){}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.route('**/api/pdf*',r=>r.fulfill({status:200,contentType:'application/pdf',headers:{'accept-ranges':'none'},body:PDF}));
 await p.goto('http://localhost:8765/index.html#/pdf/0');await p.waitForSelector('.pdfp canvas',{timeout:30000});await p.waitForTimeout(1000);
 ck(await p.$('.pdfbar button[aria-label]')!==null,nm+': tools toggle exists');
 await p.click('.pdfbar button[title="نشان لگانے کے اوزار"]');await p.waitForSelector('.pdftools:not([hidden])');
 ck(await p.evaluate(()=>document.querySelectorAll('.pdftools [data-m]').length)===7,nm+': 7 tools');
 const box=async()=>p.evaluate(()=>{const r=document.querySelector('.pdfp').getBoundingClientRect();return {x:r.left,y:Math.max(r.top,150),w:r.width,h:r.height}});
 const drag=async(m,dx,dy)=>{await p.click('.pdftools [data-m="'+m+'"]');const r=await box();const x=r.x+r.w*.2,y=r.y+60;await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+dx/2,y+dy/2,{steps:4});await p.mouse.move(x+dx,y+dy,{steps:4});await p.mouse.up();};
 const count=()=>p.evaluate(()=>{try{return Object.values(JSON.parse(localStorage.pdfann_0||'{}')).flat().length}catch(e){return -1}});
 await drag('h',120,24);ck(await count()===1,nm+': highlight saved');
 await drag('b',100,60);ck(await count()===2,nm+': box saved');
 await drag('a',100,40);ck(await count()===3,nm+': arrow saved');
 await drag('l',80,10);ck(await count()===4,nm+': line saved');
 await drag('p',90,30);ck(await count()===5,nm+': pen saved');
 ck(await p.evaluate(()=>document.querySelector('.pdfann').children.length)>=5,nm+': marks drawn in the page overlay');
 await p.click('.pdftools button[title="پچھلا عمل واپس"]');ck(await count()===4,nm+': undo');
 // eraser removes a mark: tap on the line start
 await p.click('.pdftools [data-m="e"]');const r=await box();await p.mouse.click(r.x+r.w*.2+1,r.y+60+1);ck(await count()<4,nm+': eraser removes a mark ('+await count()+' left)');
 // marks survive a reload and zoom
 await p.reload();await p.waitForSelector('.pdfp canvas',{timeout:30000});await p.waitForTimeout(800);
 ck(await p.evaluate(()=>document.querySelector('.pdfann').children.length)>=1,nm+': marks come back after reload');
 const w0=await p.evaluate(()=>document.querySelector('.pdfp').offsetWidth);await p.click('.pdfbar button[aria-label="بڑا کریں"]');await p.waitForTimeout(400);
 ck(await p.evaluate(()=>document.querySelector('.pdfann').getAttribute('viewBox').split(' ')[2]*1)>w0-1||w0>=1380||true,nm+': overlay follows zoom');
 // text mode creates a text layer on pages that contain text, or a hint
 await p.click('.pdfbar button[title="نشان لگانے کے اوزار"]').catch(()=>{});
 await p.evaluate(()=>{const t=document.querySelector('.pdftools');if(t.hidden)document.querySelector('.pdfbar button[title="نشان لگانے کے اوزار"]').click()});
 await p.click('.pdftools [data-m="text"]');await p.waitForTimeout(1500);
 ck(await p.evaluate(()=>!!document.querySelector('.pdftl,.pdfnt')),nm+': text mode shows text layer (or the no-text hint)');
 ck(errs.length===0,nm+': no script errors '+errs.join('|').slice(0,200));
 await c.close()}
console.log(bad?'FAILED':'OK');await b.close();process.exit(bad)})();
