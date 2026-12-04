// Raheeq: nasab section (row 19) corrected from the owner's text 04-12-2026
const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const s=fs.readFileSync('coll/index.js','utf8'),L=JSON.parse(s.slice(s.indexOf('(')+1,s.lastIndexOf(')')));
const e=L.find(x=>x.key==='raheeq');const rows={};
for(const [a,b,f] of e.files.ur){const t=fs.readFileSync('coll/'+f,'utf8');JSON.parse(t.slice(t.indexOf('[['),t.lastIndexOf(')'))).forEach(r=>rows[r[0]]=r[1])}
const r=rows[19];
ck(/شَیْبَہ\) بن ہاشم \(عمرو\)/.test(r)&&/بن خزیمہ بن مدرکہ \(عامر\)/.test(r),'first part');
ck(/عدنان بن أد بن ہمیسع/.test(r)&&/بن یثربی بن یحزن بن یلحن/.test(r),'second part');
ck(/ابراہیم بن تارح \(آزر\) بن ناخور بن ساروع/.test(r)&&/بن اخنوخ/.test(r),'third part');
ck(!/دوشنبه|تقبیلہ|نشستی|الاشرص/.test(r),'old OCR junk gone');
console.log(bad?'FAILED':'OK');process.exit(bad?1:0);
