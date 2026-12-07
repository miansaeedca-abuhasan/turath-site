const fs=require('fs'),vm=require('vm');
let all='';
for(const f of fs.readdirSync('coll').filter(x=>x.startsWith('raheeq_ur_'))){
 const s=fs.readFileSync('coll/'+f,'utf8');vm.runInNewContext(s,{COLLDATA:(k,l,r)=>{all+=r.map(x=>x[1]).join('\n')}});}
let bad=0;const ck=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
for(const w of ['بو عبد','عید منان','علمی نے','باشم','بیمہ کی بات'])ck(!all.includes(w),w);
ck((all.match(/﴿/g)||[]).length===131&&(all.match(/﴾/g)||[]).length===131,'verses 131');
ck(all.includes('سیدنا'),'sayyidna');
process.exit(bad?1:0);
