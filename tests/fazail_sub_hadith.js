// the six «N-1» ahadith stand right after their parents (rows shift, old printed numbers stay)
const fs=require('fs');
function rows(f){const t=fs.readFileSync(f,'utf8');return JSON.parse(t.slice(t.indexOf('",[[')+2,t.lastIndexOf(']')+1));}
const ur=rows('coll/fazail_ur_1_0f0c3a.js'),ar=rows('coll/fazail_ar_1_2dc288.js');
const t=fs.readFileSync('coll/index.js','utf8');const b=JSON.parse(t.slice(t.indexOf('(')+1,t.lastIndexOf(')'))).find(x=>x.key==='fazail');
if(ur.length!==749||ar.length!==749||b.count!==749)throw new Error('count');
ur.forEach((r,i)=>{if(r[0]!==i+1)throw new Error('ids not sequential at '+i)});
const J=b.jami,subs=Object.keys(J).filter(k=>/-1$/.test(J[k])).map(Number).sort((a,c)=>a-c);
if(subs.length!==6)throw new Error('six sub rows expected');
const w=['ابو طلحہ رضی اللہ عنہ نے سورہ توبہ','شقیق بن سلمہ','ابن ابی ملیکہ','ابومریم','ککڑی','عمروبن غالب'];
subs.forEach((id,k)=>{const par=String(J[id-1]);if(J[id]!==par+'-1')throw new Error('sub '+id+' not after its parent '+par);
 if(!ur[id-1][1].includes(w[k]))throw new Error('ur text '+id);if(!ar[id-1][1].trim())throw new Error('ar '+id);});
for(const r of ur)if(r[1].split('\n').length>2&&/^«/.test(r[1].split('\n')[1]||''))throw new Error('glued sub in '+r[0]);
console.log('FAZAIL SUB OK');
