// owner 15-12-2026: Musnad Abu Hurayra (Urdu) musnadabuhurairaur: 100 hadith, ids sequential, printed numbers, no (( )), no stray Latin, takhrij short
const fs=require('fs'),vm=require('vm');let bad=[];
let reg=[];vm.runInNewContext(fs.readFileSync(__dirname+'/../coll/index.js','utf8'),{COLLS:a=>{reg=a},window:{},self:{},console});
const b=reg.find(x=>x.key==='musnadabuhurairaur');if(!b){console.log('FAIL not in registry');process.exit(1)}
if(b.count!==100)bad.push('count '+b.count);if(b.sections.length!==100)bad.push('sections '+b.sections.length);
const rows={ar:[],ur:[]};
['ar','ur'].forEach(l=>b.files[l].forEach(f=>{vm.runInNewContext(fs.readFileSync(__dirname+'/../coll/'+f[2],'utf8'),{COLLDATA:(k,lg,r)=>{rows[l]=rows[l].concat(r)}})}));
['ar','ur'].forEach(l=>{if(rows[l].length!==100)bad.push(l+' rows '+rows[l].length);rows[l].forEach((r,i)=>{if(r[0]!==i+1)bad.push(l+' id '+i)})});
if(b.an['57']!=='57/1'||b.an['58']!=='57/2'||b.an['64']!=='65'&&b.an['64']!=='63')bad.push('an '+JSON.stringify([b.an['57'],b.an['58'],b.an['64']]));
if(b.an['21'])bad.push('an 21 should not exist');
rows.ur.forEach(r=>{const t=JSON.stringify(r);if(/\(\(|\)\)/.test(t))bad.push('(( in '+r[0]);if(/[ؓؒؑﷺ]/.test(t))bad.push('symbol '+r[0]);
 const k=(r[3]||{}).k||'';if(/[۰-۹]/.test(k)&&/حديث:/.test(k)===false&&/\([۰-۹]/.test(k))bad.push('urdu digits takhrij '+r[0])});
if(!/^سیدنا ابو ہریرہ رضی اللہ عنہ فرماتے ہیں/.test(rows.ur[0][1]))bad.push('first row text');
if(!/^حَدَّثَنَا عَبْدُ الْأَعْلَى/.test(rows.ar[0][1]))bad.push('first arabic');
if(!/صحيح مسلم \(617\/185\)/.test(rows.ur[0][3].k))bad.push('takhrij 1: '+rows.ur[0][3].k);
console.log(bad.length?'FAIL '+bad.join('; '):'PASS musnad_abu_huraira_full');process.exit(bad.length?1:0);
