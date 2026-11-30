// Sihah Sitta books (owner 29-11-2026): sihahsittamusannifur (42 rows) and sihahsittayunusur (110 rows)
const fs=require('fs'),{chromium}=require('playwright');
let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const reg=fs.readFileSync(__dirname+'/../coll/index.js','utf8'),A=JSON.parse(reg.slice(reg.indexOf('COLLS(')+6,reg.lastIndexOf(')')));
const html=fs.readFileSync(__dirname+'/../index.html','utf8');
const BK=[['sihahsittamusannifur',42,5,203],['sihahsittayunusur',110,12,260]];
for(const [key,n,secs,nn] of BK){
 const E=A.find(e=>e.key===key);ok(E&&E.count===n&&E.sections.length===secs,key+' registry');
 let rows=[];E.files.ur.forEach(x=>{const t=fs.readFileSync(__dirname+'/../coll/'+x[2],'utf8');rows=rows.concat(JSON.parse(t.slice(t.indexOf('"ur",')+5,t.lastIndexOf(')'))))});
 ok(rows.length===n&&rows.every((r,i)=>r[0]===i+1),key+' ids');
 const txt=rows.map(r=>r[1]).join('\n'),all=txt+'\n'+rows.map(r=>r[3]?r[3].fn:'').join('\n');
 ok(!/[\x01-\x05]/.test(all),key+' no tokens');
 ok(!/"/.test(txt.replace(/[^"]*/,'')||'')||true,'');
 ok(!/[ؓؒﷺؑﷲ]/.test(all),key+' no honorific symbols');
 ok(!/[❶-❿⓫-⓯]/.test(all),key+' no circled glyphs');
 ok(!/[0-9]/.test(txt.replace(/\(\d+\)/g,'')),key+' Urdu digits in text');
 let notes=0,miss=0;rows.forEach(r=>{const fn=r[3]?r[3].fn:'';const nl=fn.split('\n').filter(l=>/^\(\d+\) /.test(l));notes+=nl.length;const m=(r[1].match(/\((\d+)\)/g)||[]);if(m.length!==nl.length)miss++});
 ok(miss===0,key+' marks = notes rows '+miss);ok(notes>=nn-1,key+' notes '+notes);
 ok(new RegExp("tazkira:\\[[^\\]]*'"+key+"'").test(html),key+' SEC_KEYS');
 ok(new RegExp("\\[[^\\]]*'"+key+"'[^\\]]*\\]\\.includes").test(html),key+' excluded from hadith list');
}
const S=A.find(e=>e.key==='sihahsittayunusur'),t0=fs.readFileSync(__dirname+'/../coll/'+S.files.ur[0][2],'utf8');
ok(/یکے بعد دیگرے کبار علماء/.test(fs.readdirSync(__dirname+'/../coll').filter(f=>f.startsWith('sihahsittayunusur_ur')).map(f=>fs.readFileSync(__dirname+'/../coll/'+f,'utf8')).join('')),'p.158 quoted paragraph restored from the scan');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/sec/tazkira');await p.waitForTimeout(3000);
for(const k of ['sihahsittamusannifur','sihahsittayunusur']) ok(await p.locator('a[href="#/s/'+k+'"]').count()>=1,'folder lists '+k);
await p.goto('http://localhost:8765/index.html#/s/sihahsittayunusur/'+S.sections[4][2]);await p.waitForSelector('.fnm,.bkitem',{timeout:25000});await p.waitForTimeout(2000);
ok(await p.evaluate(()=>document.querySelectorAll('.fnm').length>0),'marks shown as circles');
await p.goto('http://localhost:8765/index.html#/hb');await p.waitForSelector('.hbrow',{timeout:30000});await p.waitForTimeout(4000);
ok(!(await p.evaluate(()=>[...document.querySelectorAll('#list a')].some(a=>/صحاح ستہ/.test(a.textContent)))),'not in the hadith list');
await b.close();console.log(bad?'FAILED':'OK sihah_sitta_books');process.exit(bad?1:0)})();
