const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,re,dir] of [['sw',/Maneno yote/,'ltr'],['ms',/Semua perkataan/,'ltr'],['uz',/Barcha so‘zlar/,'ltr'],['ps',/ټولې کلمې/,'rtl']]){
const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(u=>{localStorage.ui=u;localStorage.removeItem('book')},ui);
await p.goto('http://localhost:8765/#/b');await p.reload();await p.waitForTimeout(5000);
const t=await p.evaluate(()=>document.body.innerText);const d=await p.evaluate(()=>document.documentElement.dir);
if(!re.test(t)||errs.length||!/16552/.test(t)||d!==dir){console.log('FAIL',ui,errs[0],d,re.test(t),/16552/.test(t));bad=1}
await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok ui third batch')})()
