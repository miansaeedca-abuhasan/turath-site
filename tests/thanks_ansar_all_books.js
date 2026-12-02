// owner 02-12-2026: «شکر و ماخذ» lists EVERY book of Ansar as-Sunnah Publications that is in the registry (pub field), in ur / ar / en
const fs=require('fs'),vm=require('vm');let bad=[];
let reg=[];vm.runInNewContext(fs.readFileSync(__dirname+'/../coll/index.js','utf8'),{COLLS:a=>{reg=a},window:{},self:{},console});
const ans=reg.filter(b=>b.pub&&/انصار السن/.test(b.pub.ur||'')&&b.key!=='silsilaatraf');   // the Atraf index is deliberately not listed (existing owner rule, tests/thanks_ansar_columns.js)
const s=fs.readFileSync(__dirname+'/../thanks.html','utf8');
['ur','ar','en'].forEach(l=>{const sec=s.split(/<section class="/).slice(1).find(x=>x.startsWith(l+'"')&&x.includes('class="bk"'));
 const n=(sec.match(/<li>/g)||[]).length;if(n!==ans.length)bad.push(l+': '+n+' items, registry has '+ans.length)});
['muwattaansar','ibnwahbur','qiraatkhalfur','ibnabishaibaur','sharhsunnaur','jamulfawaid'].forEach(k=>{if(!ans.some(b=>b.key===k))bad.push('registry lacks '+k)});
console.log(bad.length?'FAIL '+bad.join('; '):'PASS thanks_ansar_all_books ('+ans.length+')');process.exit(bad.length?1:0);
