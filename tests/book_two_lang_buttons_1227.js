const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [ui,k] of [['ur','mishkat'],['en','adab'],['de','adab']]){const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.addInitScript(u=>{localStorage.ui=u;localStorage.setItem('seenNews','x')},ui);await p.goto('http://localhost:8765/#/s/'+k+'/1');await p.waitForTimeout(6000);
const r=await p.evaluate(()=>{const c=document.querySelector('.lchips');if(!c)return null;return{top:c.querySelectorAll(':scope>button').length,panel:c.querySelectorAll('.lpanel button').length,first:c.firstChild.textContent,more:(c.querySelector('.moretr')||{}).textContent}});
console.log(ui,k,JSON.stringify(r),e.length);if(!r||r.top!==2||r.panel<10||e.length)bad=1;await p.close()}
await b.close();if(bad)process.exit(1);console.log('ok book two buttons')})()
