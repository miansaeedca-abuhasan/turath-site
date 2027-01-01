const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({serviceWorkers:'block',viewport:{width:430,height:900}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsDay=new Date().toDateString();});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
// registry facts
await p.goto('http://localhost:8765/index.html#/s/muslim');await p.waitForTimeout(3500);
const reg=await p.evaluate(async()=>{const r=await fetch('coll/index.js').then(x=>x.text());const a=JSON.parse(r.slice(r.indexOf('COLLS(')+6,r.lastIndexOf(')')));const e=a.find(x=>x.key==='muslim');
 return{count:e.count,sec56:e.sections.find(s=>s[0]===56),intro:e.intro.map(i=>i[0]),ntx:!!e.ntx,up:e.introUrOnly,ntxUr:e.ntxUrOnly,secL:e.secL.ur[55]}});
if(reg.count!==7693||!reg.sec56||reg.sec56[3]-reg.sec56[2]!==82)throw new Error('section 56 '+JSON.stringify(reg));
if(reg.intro.length<7||!reg.up||!reg.ntx||!reg.ntxUr)throw new Error('intro '+JSON.stringify(reg));
// row 7 holds ONE narration only (the other six are separate rows), with its own Alawi translation
const r7=await p.evaluate(async()=>{const r=await fetch('coll/index.js').then(x=>x.text());const a=JSON.parse(r.slice(r.indexOf('COLLS(')+6,r.lastIndexOf(')')));const e=a.find(x=>x.key==='muslim');
 let ar,ur;window.COLLDATA=(k,l,rows)=>{if(l==='ar')ar=rows;else ur=rows};
 for(const l of['ar','ur']){const f=e.files[l].find(f=>f[0]<=7&&7<=f[1]);const t=await fetch('coll/'+f[2]).then(x=>x.text());(0,eval)(t)}
 return{n:(ar.find(x=>x[0]===7)[1].match(/وَحَدَّثَنَا/g)||[]).length,u2:ur.find(x=>x[0]===7)[3].u2.slice(0,60)}});
const r9=await p.evaluate(async()=>{const r=await fetch('coll/index.js').then(x=>x.text());const a=JSON.parse(r.slice(r.indexOf('COLLS(')+6,r.lastIndexOf(')')));const e=a.find(x=>x.key==='muslim');
 let ar,ur;window.COLLDATA=(k,l,rows)=>{if(l==='ar')ar=rows;else ur=rows};
 for(const l of['ar','ur']){const f=e.files[l].find(f=>f[0]<=9&&9<=f[1]);const t=await fetch('coll/'+f[2]).then(x=>x.text());(0,eval)(t)}
 return{n:ar.find(x=>x[0]===9)[1].length,u:!!ur.find(x=>x[0]===9)}});
if(r9.n>1500||!r9.u)throw new Error('row 9 still glued / no translation '+JSON.stringify(r9));
await p.goto('http://localhost:8765/robots.txt');
if(r7.n>2)throw new Error('row 7 still glued '+JSON.stringify(r7));
// new section shows hadith with Alawi text and bab title
await p.goto('http://localhost:8765/index.html#/s/muslim/56');await p.waitForTimeout(6000);
const s=await p.evaluate(()=>({n:document.querySelectorAll('.bkitem,.card.hd').length,txt:document.body.innerText.slice(0,600),bab:!!document.querySelector('.babtr')}));
if(!/حَدَّثَنَا|حدثنا|أَخْبَرَنَا|حَدَّثَنِي/.test(s.txt))throw new Error('no arabic in sec 56 '+s.txt.slice(0,200));
if(!s.bab)throw new Error('no urdu bab title in sec 56');
// urdu bab title in an ordinary chapter
await p.goto('http://localhost:8765/index.html#/s/muslim/2');await p.waitForTimeout(3500);
const bt=await p.evaluate(()=>[...document.querySelectorAll('.babtr')].map(x=>x.textContent.trim()).slice(0,3));
if(!bt.length||!/باب/.test(bt[0]))throw new Error('bab title '+JSON.stringify(bt));
// chapter note of kitab al-iman
const nt=await p.evaluate(()=>document.body.innerText.includes('۹۶'));
if(!nt)throw new Error('iman intro note missing');
console.log('bab',bt[0].slice(0,50));
await p.screenshot({path:'/tmp/muslim_front.png'});
if(errs.length)throw new Error(errs[0]);console.log('ok');await b.close();})().catch(e=>{console.error(e.message);process.exit(1)});
