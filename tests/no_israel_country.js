const fs=require('fs');let bad=0;const d=JSON.parse(fs.readFileSync('data/imams_journeys.json','utf8')).imams;
for(const i of d)for(const s of i.stops){const c=s.modern_country;if(!c||/^(Israel)$/i.test(c.en)||c.ar==='إسرائيل'||c.ur==='اسرائیل'){bad++;console.log('FAIL',i.id,s.city.en,JSON.stringify(c))}}
const b=fs.readFileSync('data/borders.json','utf8');if(/Israel|إسرائيل|اسرائیل/.test(b)){bad++;console.log('FAIL borders labels')}
console.log(bad?'FAIL':'ok no country named Israel in map data');process.exit(bad?1:0);
