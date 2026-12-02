// Tafsir Noor al-Huda: words broken by a stray space are joined (owner 02-12-2026)
const fs=require('fs'),path=require('path');
let all='';for(const f of fs.readdirSync('coll'))if(/^tafsirnoor_ur_\d+_/.test(f))all+=fs.readFileSync('coll/'+f,'utf8');
const bad=[/إسرآئ ?یل/,/نےا س /,/براء ت /,/ رسو ل /,/ طر ف/,/،ا س /];
let fail=0;
for(const r of bad){const m=all.match(r);if(m){console.log('FAIL',r,m[0]);fail++}}
for(const w of ['بنی اسرائیل','پیدا کیا','کرنے والے']){if(!all.includes(w)){console.log('FAIL missing',w);fail++}}
console.log(fail?'FAILED':'ok noor_split_words');process.exit(fail?1:0);
