// owner 15-12-2026: no ؑ ؒ ؓ symbols in Urdu book text (outside ﴿ ﴾)
const fs=require('fs');const idx=fs.readFileSync('coll/index.js','utf8');let bad=0;
for(const f of fs.readdirSync('coll').filter(x=>/_ur_\d+_[0-9a-f]{6}\.js$/.test(x)&&idx.includes(x))){
 const t=fs.readFileSync('coll/'+f,'utf8').replace(/﴿[^﴾]*﴾/g,'');const m=t.match(/[ؑ-ؓ]/g);if(m){bad+=m.length;console.log(f,m.length);}}
console.log(bad?'FAIL '+bad:'OK');process.exit(bad?1:0);
