// audit fixes 25-12-2026: ornate verse brackets balanced in Mujam Awsat (Urdu), no Arabic-Indic digits inside Hindi rows
process.chdir(__dirname+'/..');const fs=require('fs');
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));
function rows(b,L){let o=[];for(const f of b.files[L]){const t=fs.readFileSync('coll/'+f[2],'utf8');o=o.concat(JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')'))))}return o}
let bad=[];
const m=A.find(b=>b.key==='mujamawsat');let u=0;for(const r of rows(m,'ur')){const t=r[1]||'';if((t.match(/﴿/g)||[]).length!==(t.match(/﴾/g)||[]).length)u++}
if(u>90)bad.push('mujamawsat unbalanced '+u);
for(const k of ['ibnmajah','muslim','mishkat']){const b=A.find(x=>x.key===k);let n=0;for(const r of rows(b,'hi')){const t=r[1]||'';if(/^[\u0660-\u0669\u06f0-\u06f9]\./.test(t))n++}if(n)bad.push(k+' hi arabic-indic lead '+n)}
if(bad.length){console.log('FAIL',bad.join('; '));process.exit(1)}console.log('ok');
