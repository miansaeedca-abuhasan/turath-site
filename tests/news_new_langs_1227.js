const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,re] of [['de',/Neue Bücher: Übersetzung auf/],['ps',/نوي کتابونه/],['sw',/Vitabu vipya/]]){const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.addInitScript(u=>{localStorage.ui=u},ui);await p.goto('http://localhost:8765/updates.html');await p.waitForTimeout(2500);
const t=await p.evaluate(()=>document.body.innerText);if(!re.test(t)||/What’s new|Azerbaijani translation/.test(t)||e.length){console.log('FAIL',ui,t.slice(0,200));bad=1}await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok news new langs')})()
