// Owner 01-12-2026: two phrases of the Isra report (Fazail Urdu) corrected.
const fs=require('fs');const t=fs.readFileSync('coll/fazail_ur_1_3a07ac.js','utf8');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
ck(t.includes('رات ہی رات میں سیر کروائی گئی تو')&&!t.includes('رات و رات'),'raat hi raat');
ck(t.includes('کہا کیا آپ صلی اللہ علیہ وسلم نے یہ فرمایا')&&!t.includes('کہا کیا صلی اللہ'),'aap added');
console.log(bad?'FAILED':'OK');process.exit(bad?1:0)
