// owner 30-12-2026: Al-Haq as-Sarih Urdu = its own book «haqsarihur» (not an edition of Mishkat); Pashto book untouched
const {chromium}=require('playwright');const fs=require('fs'),vm=require('vm');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
let reg=[];vm.runInNewContext(fs.readFileSync(__dirname+'/../coll/index.js','utf8'),{COLLS:a=>{reg=a}});
const u=reg.find(x=>x.key==='haqsarihur'),ps=reg.find(x=>x.key==='haqsarihps'),mk=reg.find(x=>x.key==='mishkat');
ck(u&&u.count===3261&&u.langs.join()==='ar,ur'&&u.deflang==='ur','registered');ck(ps&&ps.langs.join()==='ar,ps','pashto kept');
ck(!mk.eds.some(e=>e.id==='h')&&!(mk.files.hs)&&mk.sections.every(s=>s[0]<33)&&!mk.ntx,'mishkat has no Al-Haq edition left');
const off=fs.readFileSync(__dirname+'/../offline.json','utf8');ck(!/mishkat_hs_|mishkat_nt_/.test(off),'no mishkat sharh files in offline');
ck(!fs.readdirSync(__dirname+'/../coll').some(f=>/^mishkat_(hs|nt)_/.test(f)),'old files removed');
(async()=>{const br=await chromium.launch(),p=await(await br.newContext({viewport:{width:412,height:900}})).newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsDay=String(new Date().toDateString())});
await p.goto('http://localhost:8765/index.html#/s/haqsarihur/n/5');await p.waitForTimeout(4500);await p.reload();await p.waitForTimeout(4500);
const t=await p.$eval('#list',e=>e.innerText);ck(/رضی اللہ عنہ|صلی اللہ علیہ وسلم/.test(t),'Urdu translation shown');
await p.evaluate(()=>document.querySelector('#list .ftab')&&document.querySelector('#list .ftab').click());await p.waitForTimeout(600);
await p.goto('http://localhost:8765/index.html#/s/haqsarihur/1');await p.waitForTimeout(3000);ck((await p.$eval('#list',e=>e.innerText)).length>200,'front matter opens');
await p.goto('http://localhost:8765/index.html#/s/mishkat/n/5');await p.waitForTimeout(3500);
ck(!/الحق الصریح/.test(await p.$eval('#list',e=>e.innerText).catch(()=>'')),'mishkat page has no Al-Haq text');
await br.close();if(bad)process.exit(1);console.log('OK haq_urdu_separate')})();
