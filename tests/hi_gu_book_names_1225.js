const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=[];
for(const u of['hi','gu']){const p=await b.newPage({viewport:{width:390,height:800}});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(u=>{localStorage.ui=u;localStorage.book='jami_'+u},u);await p.goto('http://localhost:8765/#/hb');await p.reload();await p.waitForTimeout(1500);await p.reload();await p.waitForTimeout(4000);
const t=await p.innerText('body');
for(const w of['Selected Hadith (','Muntakhab Ahadith','Hayatus','Al-Jami al-Kamil','Noorani','Kandhlawi','Ash-Shama'])if(t.includes(w))bad.push(u+':'+w);
if(er.length)bad.push(u+' err '+er[0]);}
await b.close();if(bad.length){console.log('FAIL',bad);process.exit(1)}console.log('ok hi gu book names')})()
