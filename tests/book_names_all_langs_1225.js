const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=[];
const chk={bn:['সহীহ বুখারী','সুনান আবূ দাঊদ'],fr:['Sahih al-Boukhari','Sunan d’Abou Dawoud'],rur:['Sahih Bukhari','Sunan Abu Dawood'],ta:['ஸஹீஹ் புகாரீ'],id:['Shahih al-Bukhari'],tr:['Sahîh-i Buhârî'],de:['Sahih al-Buchari'],bs:['Sahih el-Buhari']};
for(const u of Object.keys(chk)){const p=await b.newPage({viewport:{width:390,height:800}});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(u=>{localStorage.ui=u},u);await p.goto('http://localhost:8765/#/hb');await p.reload();await p.waitForTimeout(1500);await p.reload();await p.waitForTimeout(4500);
const t=await p.innerText('body');for(const w of chk[u])if(!t.includes(w))bad.push(u+' missing '+w);if(er.length)bad.push(u+' err '+er[0]);await p.close()}
await b.close();if(bad.length){console.log('FAIL',bad);process.exit(1)}console.log('ok book names all langs')})()
