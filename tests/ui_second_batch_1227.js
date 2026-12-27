const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,re] of [['es',/Todas las palabras/],['pt',/Todas as palavras/],['ru',/Все слова/],['fa',/همه واژه/]]){
const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(u=>{localStorage.ui=u;localStorage.removeItem('book')},ui);
await p.goto('http://localhost:8765/#/b');await p.reload();await p.waitForTimeout(5000);
const t=await p.evaluate(()=>document.body.innerText);
if(!re.test(t)||errs.length||!/16552/.test(t)){console.log('FAIL',ui,errs[0]);bad=1}
await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok ui second batch')})()
