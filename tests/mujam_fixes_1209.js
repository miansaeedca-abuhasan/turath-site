// owner 09-12-2026: Mu'jam books – verse refs [سورۃ: ۶۳], takhrij in one letter shape, English chip named by language
const fs=require('fs'),g=require('path');let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
for(const k of ['mujamawsat','mujamsaghir']){let all='',tk='';
 for(const f of fs.readdirSync('coll').filter(x=>x.startsWith(k+'_ur_'))){const t=fs.readFileSync('coll/'+f,'utf8');all+=t;
  for(const m of t.matchAll(/"k":"([^"]*)"/g))tk+=m[1];}
 ok((all.match(/\((النور|النساء|الاحقاف|احقاف|الأحقاف): ?[٠-٩۰-۹]{1,3}\)/g)||[]).length<4,k+' round verse ref left');
 ok(/\[[^\]]{2,15}: [۰-۹]+\]/.test(all),k+' square refs present');
 ok(!/[يكةى٠-٩]/.test(tk),k+' takhrij has Arabic letter shapes/digits');}
const h=fs.readFileSync('index.html','utf8');
ok(/\(l === ui \? \(\(b\.trn/.test(h),'chip label rule');
if(bad){process.exit(1)}console.log('OK');
