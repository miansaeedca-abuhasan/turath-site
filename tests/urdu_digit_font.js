// owner 09-12-2026: U+06F0-06F9 shows in the Urdu (Jameel) shape in every Arabic font
const fs=require('fs');const h=fs.readFileSync('index.html','utf8');let bad=[];
for(const f of ['Amiri','Amiri Quran','Scheherazade New','Noto Naskh Arabic','KFGQPC Hafs','IndoPak Nastaleeq'])
 if(!h.includes('@font-face{font-family:"'+f+'";')||!new RegExp('font-family:"'+f+'";[^}]*unicode-range:U\\+06F0-06F9;src:url\\("fonts/JameelNooriNastaleeq').test(h))bad.push(f);
console.log(bad.length?'FAIL '+bad:'OK');if(bad.length)process.exit(1);
