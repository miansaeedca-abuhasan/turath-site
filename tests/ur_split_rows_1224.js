const fs=require('fs');let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad=1}};
const t=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(t.slice(t.indexOf('COLLS(')+6,t.lastIndexOf(')')));
function rows(key,l){const e=A.find(x=>x.key===key),R={};for(const [a,b,f] of e.files[l]){const s=fs.readFileSync('coll/'+f,'utf8');for(const r of JSON.parse(s.slice(s.indexOf('[['),s.lastIndexOf(']]')+2)))R[r[0]]=r[1]}return R}
const u=rows('sh21108','ur');
ok(u[6]&&u[6].length>20&&!/^\s*٦|^\s*۶/.test(u[6]),'row 6 has its own translation');
ok(u[8]&&u[8].length>20,'row 8 has its own translation');
const m=rows('sh22547','ur');ok(m[1]&&m[1].startsWith('§باب'),'sh22547 row 1 has a heading line');ok(Object.keys(m).length>=6100,'sh22547 rows');
ok(!/ ۶ - /.test(u[5])&&!/ ۸ - /.test(u[7]),'no swallowed paragraph numbers in 5 / 7');
ok(Object.keys(u).length>=6856+100,'rows count');
console.log(bad?'FAILED':'ok');process.exit(bad)
