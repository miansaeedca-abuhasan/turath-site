// Owner 06-12-2026: Jami at-Tirmidhi second Urdu translation (Gondalvi) as a tab next to Faryawai's; 75 new Arabic rows; only2 rows
const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
let reg;global.COLLS=a=>{reg=a};require('../coll/index.js');const b=reg.find(x=>x.key==='tirmidhi');
ck(b.trn2&&/گوندلوی/.test(b.trn2.ur)&&/فریوائی/.test(b.trn.ur),'translators');
ck(b.introUrOnly&&b.intro.length>=6,'front matter');
const rows=l=>{let r=[];global.COLLDATA=(k,L,x)=>{r=r.concat(x)};for(const f of b.files[l])require('../coll/'+f[2]);return r};
const A=rows('ar'),U=rows('ur');
ck(A.length===3999,'ar rows '+A.length);ck(A.some(r=>r[0]===391),'new row 391');
ck(U.filter(r=>r[3]&&r[3].u2).length>=3970,'u2 rows');ck(U.filter(r=>r[3]&&r[3].only2).length===90,'only2');
const u1=U.find(r=>r[0]===1);ck(/فرماتے ہیں/.test(u1[3].u2)&&/بِغَيْرِ/.test(u1[3].u2)&&!/[“”"]/.test(u1[3].u2),'hadith 1 u2 clean');
ck(!/\d/.test((u1[3].u2.match(/تخریج:.*/)||[''])[0].replace(/[۰-۹]/g,'')),'takhrij Urdu digits');
console.log(bad?'FAILED':'tirmidhi second translation OK');process.exit(bad?1:0);
