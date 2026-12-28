const fs=require('fs');const s=fs.readFileSync(__dirname+'/../index.html','utf8');
const m=s.match(/const NFW=(\{.*?\});const NFJ/s);const d=JSON.parse(m[1]);
const codes=['it','nl','ja','zh','ko','vi','th','az','kk','sq','fil','tg','so','jv','ha','tt','tk','kmr','ckb','ug','sd','ml','mr','te','kn','as','my','si','wo','ce'];
for(const c of codes){const w=d[c];if(!w||Object.keys(w).length!==40){console.log('FAIL',c);process.exit(1)}
 if(!w.inb.includes('{b}')){console.log('FAIL inb',c);process.exit(1)}}
console.log('OK');
