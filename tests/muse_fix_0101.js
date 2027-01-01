// Muse corrections of 01-01-2027: no foreign-script letters / broken characters / tanzil links left in the corrected layers
const fs=require('fs');const REG=(t=>JSON.parse(t.slice(t.indexOf('COLLS(')+6,t.lastIndexOf(')'))))(fs.readFileSync('coll/index.js','utf8'));
const txt=(k,l)=>REG.find(e=>e.key===k).files[l].map(f=>fs.readFileSync('coll/'+f[2],'utf8')).join('\n');
const bad=(k,l,re,what)=>{const t=txt(k,l);if(re.test(t))throw new Error(k+' '+l+' still has '+what)};
bad('hakim','rur',/[\u0A80-\u0AFF]/,'Gujarati letters');
bad('darimi','rur',/[\u0A80-\u0AFF]/,'Gujarati letters');
bad('hakim','rur',/\ufffd/,'broken char');
bad('hakim','ne',/\ufffd|[\u0A80-\u0AFF]/,'broken/Gujarati');
bad('muslim','ur',/tanzil\.net/,'tanzil link');
bad('sh9771','ur',/[\u0900-\u097F]/,'Devanagari in Urdu');
bad('nasai','ne',/[\u0980-\u09FF\u0400-\u04FF]|\[RAHUN\]/,'Bengali/Cyrillic/[RAHUN]');
for(const k of['abudawud','ibnmajah','shamail','tirmidhi','hakim'])bad(k,'gu',/\ufffd/,'broken char');
console.log('ok');
