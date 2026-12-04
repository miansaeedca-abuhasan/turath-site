// Raheeq al-Makhtum: old order kept, OCR slips corrected from the owner's corrected file (04-12-2026)
global.COLLS=a=>{global.R=a};require('../coll/index.js');
const b=R.find(x=>x.key==='raheeq');let rows=[];global.COLLDATA=(k,l,r)=>rows.push(...r);
for(const f of b.files.ur)require('../coll/'+f[2]);
const t=rows.map(r=>r[1]).join('\n');let bad=0;const ck=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
ck(rows.length===459&&b.count===459,'459 rows');ck(b.sections.length===50,'50 sections');
rows.forEach((r,i)=>ck(r[0]===i+1,'ids'));
ck((t.match(/﴿/g)||[]).length>=131,'verse brackets kept');
ck(!/(^|\s)(مصتم|نداست|شنذخ)(\s|$)/.test(t),'OCR slips fixed');
ck(!/علیہ السلام علیہ السلام|علیہا السلام علیہا السلام/.test(t),'no doubled honorific');
ck(/سیدنا/.test(t),'سیدنا kept');
ck(rows[0][1].startsWith('§عرب — محل وقوع اور قومیں'),'old title kept');
console.log(bad?'FAILED':'raheeq_corrections OK');process.exit(bad?1:0);
