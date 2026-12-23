const fs=require('fs');
function rows(f){const t=fs.readFileSync(f,'utf8');return Object.fromEntries(JSON.parse(t.slice(t.indexOf('",[[')+2,t.lastIndexOf(']')+1)).map(r=>[r[0],r[1]]));}
const ur=rows('coll/fazail_ur_1_0f0c3a.js'),ar=rows('coll/fazail_ar_1_2dc288.js'),en=rows('coll/fazail_en_1_71afd3.js');
const w=['ابو طلحہ رضی اللہ عنہ نے سورہ توبہ','شقیق بن سلمہ','ابن ابی ملیکہ','ابومریم','ککڑی','عمروبن غالب'];
w.forEach((x,k)=>{const id=744+k;if(!ur[id]||!ur[id].includes(x))throw new Error('ur row '+id);if(!ar[id]||en[id]===undefined)throw new Error('row '+id)});
for(const r of [589,595,600])if(ur[r].split('\n').length>1)throw new Error('parent '+r+' still has glued sub');
const t=fs.readFileSync('coll/index.js','utf8');const b=JSON.parse(t.slice(t.indexOf('(')+1,t.lastIndexOf(')'))).find(x=>x.key==='fazail');
if(b.count!==749||b.sections.length!==288)throw new Error('registry');
console.log('FAZAIL SUB OK');
