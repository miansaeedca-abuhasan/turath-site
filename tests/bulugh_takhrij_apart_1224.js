const fs=require('fs');let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad=1}};
const t=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(t.slice(t.indexOf('COLLS(')+6,t.lastIndexOf(')')));
const e=A.find(x=>x.key==='bulugh');const [a,b,f]=e.files.ar[0];const s=fs.readFileSync('coll/'+f,'utf8');
const R=JSON.parse(s.slice(s.indexOf('[['),s.lastIndexOf(']]')+2));const r=R.find(x=>x[0]===1447);
ok(r&&!/\d\s?\.\s?\d+\s-\s/.test(r[1])&&!/رواه البخاري/.test(r[1]),'1447 text has no takhrij');
ok(r[3]&&/رواه البخاري/.test(r[3].k),'1447 takhrij is in k');
ok(R.filter(x=>x[3]&&x[3].k).length>=1200,'takhrij rows');
console.log(bad?'FAILED':'ok');process.exit(bad)
