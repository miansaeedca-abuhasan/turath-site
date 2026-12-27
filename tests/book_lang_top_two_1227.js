const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,key] of [['ur','mishkat'],['en','mishkat'],['ur','adab']]){const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.addInitScript(u=>{localStorage.ui=u},ui);await p.goto('http://localhost:8765/#/s/'+key+'/1');await p.waitForTimeout(6000);
const r=await p.evaluate(()=>{const c=document.querySelector('.lchips');return c?[...c.children].filter(x=>!x.classList.contains('lpanel')).map(x=>x.textContent):null});
console.log(ui,key,JSON.stringify(r),e.length);if(!r||r.length!==2||e.length)bad=1;await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok')})()
