// owner 02-12-2026: Kitab az-Zuhd wa ar-Raqa'iq (Ibn al-Mubarak, Urdu) from the corrected JSON
const fs=require('fs'),vm=require('vm');let bad=[];
let reg=[];vm.runInNewContext(fs.readFileSync(__dirname+'/../coll/index.js','utf8'),{COLLS:a=>{reg=a},window:{},self:{},console});
const b=reg.find(x=>x.key==='zuhdmubarakur');if(!b){console.log('FAIL no book');process.exit(1)}
if(b.count!==1209)bad.push('count '+b.count);
if(b.sections.length!==48)bad.push('sections '+b.sections.length);
const load=l=>{let rows=[];for(const f of b.files[l]){vm.runInNewContext(fs.readFileSync(__dirname+'/../coll/'+f[2],'utf8'),{COLLDATA:(k,lg,r)=>{rows=rows.concat(r)}})}return rows};
const ar=load('ar'),ur=load('ur');
if(ar.length!==1209||ur.length!==1209)bad.push('rows '+ar.length+"/"+ur.length);
ar.forEach((r,i)=>{if(r[0]!==i+1)bad.push('id '+i)});
ur.forEach(r=>{if(!r[1]||r[1].length<10)bad.push('empty ur '+r[0])});
if(!/صَلَّى اللَّهُ/.test(ar.map(r=>r[1]).join('')))bad.push('no vocalized honorific');
if(/[ﷺؓؒؑ]/.test(ur.map(r=>r[1]).join('')))bad.push('symbols');
if(b.an&&Object.keys(b.an).length)bad.push('an should be empty');
ur.forEach(r=>{if(r[0]>=497&&r[0]<=530&&r[1].length<20)bad.push('gap row '+r[0])});
if(!/خَبَاثُ/.test(ar[496][1]))bad.push('497 arabic');if(!/كُلُّ الْعَيْشِ/.test(ar[529][1]))bad.push('530 arabic');
if(ur[353][1].indexOf('ہمسائے')<0)bad.push('354 translation');
if(ur[832][1].indexOf('حبیب بن عبید')<0||/حبیب بن عبید/.test((ur[832][3]||{}).k||''))bad.push('833 translation');
console.log(bad.length?'FAIL '+bad.join('; '):'PASS zuhd_mubarak_full');process.exit(bad.length?1:0);
