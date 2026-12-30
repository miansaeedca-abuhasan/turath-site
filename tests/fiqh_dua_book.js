// «فقه الأدعية والأذكار» sh12048 (owner 30-12-2026)
const fs=require('fs'),{chromium}=require('playwright');
let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const reg=fs.readFileSync(__dirname+'/../coll/index.js','utf8'),A=JSON.parse(reg.slice(reg.indexOf('COLLS(')+6,reg.lastIndexOf(')')));
const E=A.find(e=>e.key==='sh12048');ok(E&&E.count===5703&&E.sections.length===161&&E.pg&&E.grp==='ar','registry');
let rows=[];E.files.ar.forEach(x=>{const t=fs.readFileSync(__dirname+'/../coll/'+x[2],'utf8');rows=rows.concat(JSON.parse(t.slice(t.indexOf('"ar",')+5,t.lastIndexOf(')'))))});
ok(rows.length===5703&&rows.every((r,i)=>r[0]===i+1),'ids');
ok(rows.filter(r=>/^\([٠-٩]+\) /.test(r[1])).length>1800,'note rows');
ok(fs.readFileSync(__dirname+'/../index.html','utf8').includes('"keys":["bustanmuhaddithinur","sh12048"]'),'news card');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/#/s/sh12048/n/'+E.sections[2][2]);await p.waitForSelector('.pgno',{timeout:25000});
ok(await p.evaluate(()=>document.querySelectorAll('.pgno').length>0),'opens');
await b.close();console.log(bad?'FAILED':'OK fiqh_dua');process.exit(bad?1:0)})();
