// Mustadrak: Dhahabi notes are footnotes (mark + ext.fn), not inline text
const fs=require('fs'),vm=require('vm');
const reg=fs.readFileSync('coll/index.js','utf8');let R;vm.runInNewContext(reg,{COLLS:x=>R=x});
const h=R.find(r=>r.key==='hakim');let bad=0,fn=0;
for(const f of h.files.ur){let D;vm.runInNewContext(fs.readFileSync('coll/'+f[2],'utf8'),{COLLDATA:(k,l,d)=>D=d});
 for(const r of D){if(r[3]&&r[3].fn)fn++;if(/\[تعلیق|تعلیق \(تلخیص الذہبی سے\):/.test(r[1]))bad++;}}
if(bad||fn<4500){console.log('FAIL inline',bad,'fn',fn);process.exit(1)}console.log('ok',fn);
