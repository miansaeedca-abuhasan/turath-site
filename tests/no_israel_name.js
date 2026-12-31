const fs=require('fs');let bad=0;
const d=JSON.parse(fs.readFileSync('data/imams_journeys.json','utf8')).imams;
for(const i of d)for(const s of i.stops){const c=s.modern_country||{};if(/israel|إسرائيل|اسرائیل/i.test(JSON.stringify(c))){bad++;console.log('FAIL',i.id,s.city.en)}}
const b=fs.readFileSync('data/borders.json','utf8');if(/"Israel"|"إسرائيل"|"اسرائیل"/.test(b)){bad++;console.log('FAIL borders')}
const ms=fs.readFileSync('tools/safar/merge.py','utf8');if(!/Palestine/.test(ms)){bad++;console.log('FAIL merge guard')}
console.log(bad?'FAIL':'ok no country named Israel');process.exit(bad?1:0)
