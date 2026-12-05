// Talkhis page -> a hadith link opens the FULL Jami -> Back must show Talkhis again (book not mixed)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await(await b.newContext({viewport:{width:400,height:800}})).newPage();
await p.goto('http://localhost:8765/#/');await p.waitForTimeout(4500);
await p.evaluate(()=>{localStorage.book='jami'});
await p.goto('http://localhost:8765/#/h/6');await p.waitForTimeout(3500);
const bk=()=>p.evaluate(()=>localStorage.book);
const b0=await bk();
await p.evaluate(()=>{const a=document.createElement('a');a.href='#/h/7';a.id='xl';a.textContent='x';document.body.prepend(a)});
await p.evaluate(()=>document.getElementById('xl').click());await p.waitForTimeout(4500);const b1=await bk();
await p.goBack();await p.waitForTimeout(4500);const b2=await bk();const h=await p.evaluate(()=>location.hash);
await b.close();
console.log(b0,b1,b2,h);
if(b0!=='jami'||b1!=='jamik'||b2!=='jami'||h!=='#/h/6'){console.log('FAIL');process.exit(1)}
console.log('OK');})()
