// sh133 (Al-Ahadith al-waridah fi fada'il as-sahaba): volumes in the right order (vol 1 first, vols 10-12 at the end), footnotes (ext fn) and printed volume/page (owner 09-12-2026)
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const S=fs.readFileSync('coll/index.js','utf8'),L=JSON.parse(S.slice(S.indexOf('(')+1,S.lastIndexOf(')')));
const b=L.find(x=>x.key==='sh133');ck(b&&b.count===12735,'count');
ck(b.sections[0][1]==='غلاف الجزء الأول'&&b.sections[b.sections.length-1][1]==='الفهارس','sections');
for(let i=1;i<b.sections.length;i++)ck(b.sections[i][2]===b.sections[i-1][3]+1,'sections contiguous '+i);
let rows=[];for(const f of b.files.ar){const t=fs.readFileSync('coll/'+f[2],'utf8');rows=rows.concat(JSON.parse(t.slice(t.indexOf('",[')+2,t.lastIndexOf(')')))) }
ck(rows.length===12735&&rows.every((r,i)=>r[0]===i+1),'ids sequential');
ck(rows[0][1].startsWith('المملكة العربية السعودية'),'row 1 = title page of volume 1');
ck(rows[12734][1].length>0&&/فهرس|وفيات|الجامعة/.test(rows.slice(11800).map(r=>r[1]).join(' ')),'volume 12 at the end');
const fn=rows.filter(r=>r[3]&&r[3].fn);ck(fn.length>6500,'rows with notes '+fn.length);
ck(rows[34][3]&&/^\(١\) الآية: \(٧٠\)/.test(rows[34][3].fn),'row 35 note 1');
const withPg=b.pg&&fs.existsSync('coll/pg/'+b.pg);ck(withPg,'pg file');
if(withPg){const t=fs.readFileSync('coll/pg/'+b.pg,'utf8');const d=JSON.parse(t.slice(t.indexOf(',')+1,t.lastIndexOf(')')));const n=d.v.split(',').filter(q=>q!=='x').length;ck(n>=11500,'rows with page label '+n)}
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:400,height:900}});
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString())});
await p.goto('http://localhost:8765/#/s/sh133/n/35');await p.waitForSelector('.pfnbox',{timeout:30000});
ck(await p.$$eval('.pfnbox .fnm',e=>e.length)>=1||await p.$eval('.pfnbox',e=>e.innerText.includes('الإسراء')),'footnote box shows');
const w=await p.$eval('.mt.ar sup.fnm',e=>e.offsetWidth),w2=await p.$eval('.pfnbox sup.fnm',e=>e.offsetWidth);ck(w<=18&&w2<=18,'footnote circles small (text '+w+'px, box '+w2+'px)');
await br.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
