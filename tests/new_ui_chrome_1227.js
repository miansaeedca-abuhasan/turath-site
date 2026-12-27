const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,re] of [['de',/Erhältlich bei Google Play/],['ru',/Установить приложение/],['ps',/اپ نصب کړئ/]]){const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.addInitScript(u=>{localStorage.ui=u},ui);await p.goto('http://localhost:8765/#/');await p.reload();await p.waitForTimeout(5000);
const t=await p.evaluate(()=>document.body.innerText);
if(!re.test(t)||/Peace be upon you|Touch the screen/.test(t)||e.length){console.log('FAIL',ui,e[0],t.slice(-300));bad=1}await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok new ui chrome')})()
