const fs=require('fs');const g=JSON.parse(fs.readFileSync('tools/htrans_gaps.json','utf8'));
if(g.length!==156||!g.every(x=>x.ar.length>10)){console.log('FAIL gaps',g.length);process.exit(1)}
const h=fs.readFileSync('index.html','utf8'),c=fs.readFileSync('tools/htrans_cron.js','utf8');
if(!h.includes("'kubranasai'].includes(b.key) && b.langs.includes('ur')")||!c.includes('htrans_gaps.json')){console.log('FAIL wiring');process.exit(1)}
console.log('OK ai_gap_rows_1227');
