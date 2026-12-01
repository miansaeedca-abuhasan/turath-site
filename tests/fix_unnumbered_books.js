// Arabic library books whose EPUB holds hadith WITHOUT a printed number: those rows must now be on the site (owner 01-12-2026). Al-Shari'ah pattern.
const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const idx=fs.readFileSync('coll/index.js','utf8'),A=JSON.parse(idx.slice(idx.indexOf('COLLS(')+6,idx.lastIndexOf(')')));
const EXP={sh13035:1990+0,sh13034:727,sh7351:1557,sunnaabdullah:1548,sh12980:852,sh13122:2970,sh13092:1404};   // key -> rows after the fix (sh13035 checked by shariah_complete.js)
for(const [k,n] of Object.entries(EXP)){const B=A.find(e=>e.key===k);if(k==='sh13035')continue;
 ck(B&&B.count===n,k+' rows '+n+' (got '+(B&&B.count)+')');
 const rows=B.files.ar.flatMap(f=>{const s=fs.readFileSync('coll/'+f[2],'utf8');return JSON.parse(s.slice(s.indexOf(',[[')+1,s.lastIndexOf(')')))});
 ck(rows.length===n&&rows.every((r,i)=>r[0]===i+1),k+' ids sequential');
 ck(B.sections[B.sections.length-1][3]===n,k+' last section ends at last row');
 const an={};for(const [st,num,c] of B.an._r)for(let i=0;i<c;i++)an[st+i]=num+i;
 const pn=rows.map(r=>an[r[0]]).filter(x=>x);if(!['sh7351','sh13122','sh13092'].includes(k))ck(pn.every((x,i)=>i===0||x>pn[i-1]),k+' printed numbers increase');}
if(bad)process.exit(1);console.log('PASS fix_unnumbered_books');
