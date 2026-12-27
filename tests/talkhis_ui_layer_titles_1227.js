const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,re] of [['fr',/Livre de la R/],['de',/Buch der Offenbarung/],['ta',/வஹீ/],['ne',/वह्य/]]){
const p=await b.newPage({viewport:{width:390,height:844}});
await p.addInitScript(u=>{localStorage.ui=u;localStorage.removeItem('book')},ui);
await p.goto('http://localhost:8765/#/b');await p.reload();await p.waitForTimeout(5000);
const t=await p.evaluate(()=>document.body.innerText);
if(!re.test(t)){console.log('FAIL title',ui);bad=1}
await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok talkhis ui layer titles')})()
