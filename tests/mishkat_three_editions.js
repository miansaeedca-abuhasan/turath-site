// owner 03-12-2026: Mishkat holds three Urdu editions (Gohar / Sadiq Khalil / Bastawi): publisher tab on the book, translator tabs only on hadith that are in more than one edition, hadith of other editions hidden when a publisher is chosen
const {chromium}=require('playwright');const fs=require('fs'),vm=require('vm');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
let reg=[];vm.runInNewContext(fs.readFileSync(__dirname+'/../coll/index.js','utf8'),{COLLS:a=>{reg=a}});
const m=reg.find(b=>b.key==='mishkat');
ck(m.eds&&m.eds.length===4&&m.eds.map(e=>e.id).join('')==='gsbh','three editions registered');
ck(m.sections.length===41&&m.sections[39][4]==='كتاب الآداب'&&m.sections[40][4]==='كتاب الرقاق','Adab and Riqaq sections');
const cnt={};let n=0;
for(const [a,b,f] of m.files.ur){let t=fs.readFileSync(__dirname+'/../coll/'+f,'utf8');const rows=JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')')));rows.forEach(r=>{n++;const ed=(r[3]&&r[3].ed)||'g';cnt[ed]=(cnt[ed]||0)+1;
 if(r[3]&&r[3].ed&&r[3].ed.length>1){const o=r[3].o||{};ck(r[3].ed.slice(1).split('').every(c=>o[c]&&o[c][0]),'row '+r[0]+' has the text of every edition it claims');}
 if(/[A-Za-z]/.test(r[1]))ck(false,'latin letter in row '+r[0])})}
ck((cnt.gsb||0)+(cnt.gsbh||0)>=5900&&(cnt.gs||0)+(cnt.gsh||0)>=60&&(cnt.gb||0)+(cnt.gbh||0)>=30,'edition combinations '+JSON.stringify(cnt));
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:412,height:900}})).newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsDay=String(new Date().toDateString());localStorage.removeItem('mkpub_mishkat')});
await p.goto('http://localhost:8765/index.html#/s/mishkat/1');await p.waitForTimeout(5000);
let tabs=await p.$$eval('.trwrap:first-of-type .trtabs button, .trwrap .trtabs button',e=>e.length);
ck(tabs>=3,'first hadith has translator tabs '+tabs);
ck(await p.$$eval('.pubbar button',e=>e.length)===5,'publisher bar: all + 4');
const t=await p.evaluate(()=>[...document.querySelectorAll('.trwrap')][0].innerText);
ck(/گوہر/.test(t)&&/صادق خلیل/.test(t)&&/بستوی/.test(t),'three translator names');
// owner 03-12-2026 (second pass): 3 translator tabs + English as the 4th, no language chips on top, no English grade under the Arabic, no Arabic sharh box, no separate Anwar row
ck(await p.$$eval('.trwrap .trtabs button',e=>e.length)>=4,'English is the 4th translation tab');
ck(await p.$$eval('.lchips .chip',e=>e.length)>=1,'owner 25-12-2026: Mishkat has a languages chip row besides the publisher tabs');
const vis=await p.evaluate(()=>[...document.querySelectorAll('#list')].map(x=>x.innerText).join('\n'));
ck(!/درجہ\s*[:：]?\s*Sah/.test(vis)&&!/Zubair `Aliza/.test(await p.evaluate(()=>[...document.querySelectorAll('#list article > .mt, #list article > p.cs')].map(x=>x.innerText).join('|'))),'no English grade under the Arabic');
ck(await p.$$eval('#list .shbox, #list .shr, #list [class*=shurooh]',e=>e.length)===0&&!/شروح\s*\(/.test(vis),'no Arabic sharh box in the Urdu Mishkat');
ck(await p.$$eval('.trpanel.g .tkrow',e=>e.length)>10,'Gohar takhrij shown inside his tab');
// owner 16-12-2026: every tab shows Gohar's short takhrij style (book + number), never Bastawi's long kitab/bab form
ck(await p.$$eval('.trpanel.b .tkrow',e=>e.length)>10,'Bastawi tab shows the short takhrij');
ck(!/كتاب|کتاب الایمان/.test(await p.$$eval('.trpanel.b .tkrow',e=>e.map(x=>x.innerText).join('|'))),'no kitab/bab takhrij on Bastawi tab');
ck((await p.$$eval('.trpanel.g .tkrow',e=>e.map(x=>x.innerText))).some(s=>/متفق عليه: رواه البخاري/.test(s))&&!(await p.$$eval('.trpanel.g .tkrow',e=>e.map(x=>x.innerText))).some(s=>/متفق علي[هہ]،/.test(s)),'ruling word is followed by a colon, not a comma');
ck(!(await p.$$eval('.trpanel .tkrow',e=>e.map(x=>x.innerText))).some(s=>/\(\d+\s*:\s*\d+\)/.test(s)),'two numbers inside one bracket are separated by a comma, never a colon');
// choose Sadiq Khalil: the first card opens on his tab
await p.evaluate(()=>[...document.querySelectorAll('.pubbar button')][2].click());await p.waitForTimeout(3500);
const on=await p.$eval('.trwrap .trtabs button.on',e=>e.textContent);ck(/صادق/.test(on),'publisher choice opens that edition: '+on);
// Adab section (new rows)
await p.evaluate(()=>localStorage.removeItem('mkpub_mishkat'));
await p.goto('http://localhost:8765/index.html#/s/mishkat/31');await p.waitForTimeout(5000);
const ar=await p.evaluate(()=>document.body.innerText);ck(/آداب|الآداب/.test(ar),'Adab section opens');
ck(await p.$$eval('.trwrap .trtabs button',e=>e.length)>=3,'Adab hadith carry the translator tabs');
await b.close();console.log(bad?'FAIL':'PASS mishkat_three_editions');process.exit(bad)})();
