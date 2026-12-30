const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
const EN=['Memorise the Quran','Hifz exam','Test your knowledge','Quick check of a verse','Daily revision'];
for(const l of ['ja','kn','ne','ckb','sw','tr','ru','ko','ml','ce','wo']){
 for(const r of ['#/hifz','#/verify','#/quiz']){
  const p=await b.newPage();await p.addInitScript(l=>{localStorage.ui=l},l);
  await p.goto('http://localhost:8765/'+r,{waitUntil:'domcontentloaded'});await p.waitForTimeout(2500);
  const t=await p.evaluate(()=>document.body.innerText+[...document.querySelectorAll('[aria-label]')].map(e=>e.getAttribute('aria-label')).join(' '));
  EN.forEach(x=>{if(t.includes(x)){bad++;console.log('FAIL',l,r,x)}});
  if(/(^| )Back( |$)/.test(t)&&r==='#/hifz'){bad++;console.log('FAIL Back',l)}
  await p.close()}}
await b.close();if(bad){process.exit(1)}console.log('ok')})()
