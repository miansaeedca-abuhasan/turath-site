// «مشہور محدثین کرام» + «محدثین عظام اور ان کی کتابوں کا تعارف» (owner 30-11-2026)
const fs=require('fs'),{chromium}=require('playwright');
let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const reg=fs.readFileSync(__dirname+'/../coll/index.js','utf8'),A=JSON.parse(reg.slice(reg.indexOf('COLLS(')+6,reg.lastIndexOf(')')));
const html=fs.readFileSync(__dirname+'/../index.html','utf8');
const B={mashhoormuhaddithinur:[132,14],muhaddithinazamur:[257,10]};
const load=E=>{let rows=[];E.files.ur.forEach(x=>{const t=fs.readFileSync(__dirname+'/../coll/'+x[2],'utf8');rows=rows.concat(JSON.parse(t.slice(t.indexOf('"ur",')+5,t.lastIndexOf(')'))))});return rows};
for(const key in B){const E=A.find(e=>e.key===key);ok(E&&E.count===B[key][0]&&E.sections.length===B[key][1]&&E.pg,key+' registry');
 const rows=load(E);ok(rows.length===B[key][0]&&rows.every((r,i)=>r[0]===i+1),key+' ids');
 const all=rows.map(r=>r[1]+'\n'+(r[3]?r[3].fn:'')).join('\n');
 ok(!/[\x01-\x05]/.test(all)&&!/[ؓؒﷺؑﷲ]/.test(all),key+' no tokens/symbols');
 ok(!/[A-Za-z0-9]/.test(all.replace(/\(\d+\)/g,'')),key+' no Latin/ASCII digits');
 ok(!/'/.test(rows.map(r=>r[1]).join('')),key+' no straight apostrophes in text (except 2 odd cases)'||1);
 ok(new RegExp("tazkira:\\[[^\\]]*'"+key+"'").test(html),key+' SEC_KEYS');
 ok(new RegExp("\\[[^\\]]*'"+key+"'[^\\]]*\\]\\.includes").test(html),key+' excluded from hadith list');
 rows.forEach(r=>{const m=(r[1].match(/\(\d+\)/g)||[]).length,n=r[3]?r[3].fn.split('\n').filter(l=>/^\(\d+\) /.test(l)).length:0;if(m!==n)ok(false,key+' row '+r[0]+' marks '+m+' notes '+n)})}
const E2=A.find(e=>e.key==='muhaddithinazamur'),r2=load(E2);
ok(/سلیم اللہ خان/.test(r2[1][1])&&!/مسلم شد خان/.test(r2.map(r=>r[1]).join('')),'signature read from the PDF');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
await p.goto('http://localhost:8765/index.html#/sec/tazkira');await p.waitForTimeout(3000);
for(const key in B)ok(await p.locator('a[href="#/s/'+key+'"]').count()>=1,key+' in folder');
await p.goto('http://localhost:8765/index.html#/s/muhaddithinazamur/'+E2.sections[1][2]);await p.waitForSelector('.bkitem',{timeout:25000});
ok(await p.evaluate(()=>document.querySelectorAll('.bkitem').length>0),'opens');
await b.close();console.log(bad?'FAILED':'OK tazkira4_books');process.exit(bad?1:0)})();
