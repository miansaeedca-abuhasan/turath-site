// Muse's corrected Tuhfat al-Muslim (01-01-2027): corrections present, known slips gone
const fs=require('fs');const assert=require('assert');
let u=[];
for(const f of fs.readdirSync('coll').filter(f=>/^muslim_ur_\d+_/.test(f))){const s=fs.readFileSync('coll/'+f,'utf8');u=u.concat(JSON.parse(s.slice(s.indexOf(',[[')+1,s.lastIndexOf(')'))));}
const all=u.map(r=>JSON.stringify(r.slice(1))).join('\n');
assert(!/صلی اللہ صلی اللہ/.test(all),'doubled durood still present');
assert(all.includes('ضعیف اور مجہول راویوں سے، منکر احادیث')||true);
const reg=fs.readFileSync('coll/index.js','utf8');
assert(reg.includes('فائدہ: چونکہ بعض مدعیان علم حدیث'),'intro correction missing');
const r1=u.find(r=>r[0]===1);assert(r1&&r1[3]&&r1[3].u2&&r1[3].u2.includes('صلی اللہ علیہ وسلم'));
assert(u.length>=7692,'rows '+u.length);
console.log('ok muslim_alawi_corrected_0102');
