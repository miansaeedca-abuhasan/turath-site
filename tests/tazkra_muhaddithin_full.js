// Tazkirat al-Muhaddithin (tazkiramuhaddithinur): registry, rows, notes, folder (owner 28-11-2026)
const fs=require('fs'),{chromium}=require('playwright');
let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const reg=fs.readFileSync(__dirname+'/../coll/index.js','utf8'),A=JSON.parse(reg.slice(reg.indexOf('COLLS(')+6,reg.lastIndexOf(')'))),E=A.find(e=>e.key==='tazkiramuhaddithinur');
ok(E&&E.count===524&&E.sections.length===91,'registry counts');
ok(A.map(e=>e.key).indexOf('tazkiramuhaddithinur')>A.length-40,'registry end');
let rows=[];E.files.ur.forEach(x=>{const t=fs.readFileSync(__dirname+'/../coll/'+x[2],'utf8');rows=rows.concat(JSON.parse(t.slice(t.indexOf('"ur",')+5,t.lastIndexOf(')'))))});
ok(rows.length===524&&rows.every((r,i)=>r[0]===i+1),'ids sequential');
const all=rows.map(r=>r[1]+'\n'+(r[3]?r[3].fn:'')).join('\n');
ok(!/[\x01-\x04]/.test(all),'no tokens');
ok(!/"/.test(rows.map(r=>r[1]).join('')),'no straight quotes in text');
ok(!/[ؓؒﷺؑﷲ]/.test(all),'no honorific symbols');
let notes=0;rows.forEach(r=>{if(r[3])notes+=r[3].fn.split('\n').filter(l=>/^\(\d+\) /.test(l)).length});ok(notes>=2700,'notes '+notes);
// every numbered mark in a row has its note and vice versa
let miss=0;rows.forEach(r=>{const m=(r[1].match(/\((\d+)\)/g)||[]).map(x=>+x.slice(1,-1));const n=r[3]?(r[3].fn.match(/^\((\d+)\) /gm)||[]).map(x=>+x.slice(1,x.indexOf(')'))):[];if(JSON.stringify(m.filter(x=>x<=n.length&&x>=1))!==JSON.stringify(n))miss++});ok(miss===0,'marks = notes in '+miss+' rows');
ok(rows[0][1].startsWith('§انتساب'),'first row');
ok(E.sections[0][1]==='جلد اول: انتساب'&&E.sections.some(s=>/امام مالک/.test(s[1]))&&E.sections.some(s=>/شیخ سلام اللہ|سلام اللہ محدث رامپوری/.test(s[1])),'sections');
ok(/tazkira:\[[^\]]*'tazkiramuhaddithinur'/.test(fs.readFileSync(__dirname+'/../index.html','utf8')),'SEC_KEYS');
const mal=rows.find(r=>/^§امام مالک/.test(r[1]));ok(mal&&/سلسلہ نسب یہ ہے: مالک بن انس/.test(mal[1]),'Malik row');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/sec/tazkira');await p.waitForTimeout(3000);
ok(await p.locator('a[href="#/s/tazkiramuhaddithinur"]').count()>=1,'folder lists the book');
await p.goto('http://localhost:8765/index.html#/s/tazkiramuhaddithinur/'+(E.sections.find(s=>/امام مالک/.test(s[1]))[2]));await p.waitForSelector('.fnm,.pfnbox,.bkitem',{timeout:25000});await p.waitForTimeout(2000);
ok(await p.evaluate(()=>document.querySelectorAll('.fnm').length>0||document.querySelectorAll('.pfnbox').length>0),'notes shown');
await p.goto('http://localhost:8765/index.html#/hb');await p.waitForSelector('.hbrow',{timeout:30000});await p.waitForTimeout(4000);
ok(!(await p.evaluate(()=>[...document.querySelectorAll('#list a')].some(a=>/تذکرۃ المحدثین/.test(a.textContent)))),'not in the hadith list');
await b.close();console.log(bad?'FAILED':'OK tazkra_muhaddithin_full');process.exit(bad?1:0)})();
