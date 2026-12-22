// Nepali Ahsanul Bayan: every ayah present, parts match the index
const fs=require('fs'),assert=require('assert');
let idx;global.QTAFSIRS=x=>{idx=x};eval(fs.readFileSync('quran/tafsir/index.js','utf8'));
const e=idx.list.find(t=>t.key==='ne_ahsanul');assert(e&&e.lang==='ne'&&e.parts===3);
const meta={};global.QMETA=x=>{};
const D={};global.QTAFSIR=(k,o)=>Object.assign(D,o);
for(let p=1;p<=3;p++)eval(fs.readFileSync(`quran/tafsir/ne_ahsanul_${p}.js`,'utf8'));
let n=0;for(let s=1;s<=114;s++){assert(D[s],'surah '+s);n+=D[s].length;D[s].forEach((r,i)=>{assert.strictEqual(r[0],i+1);assert(r[2].length>0);});}
assert.strictEqual(n,6236);console.log('ok',n);
