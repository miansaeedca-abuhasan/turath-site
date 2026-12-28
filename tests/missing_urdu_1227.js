// owner 27-12-2026: empties filled from missing_urdu_filled.json
const fs=require('fs');
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));
const L={tirmidhi:0,hakim:0,bukhari:0,muslim:0,shamail:0,sh9771:0,darimi:0,ibnmajah:0,kubranasai:0,nasai:0};
let bad=0;
for(const k in L){const e=A.find(x=>x.key===k);let n=0,empty=0;
 for(const f of e.files.ur){const t=fs.readFileSync('coll/'+f[2],'utf8');const rows=eval('(function(){var C=function(a,b,r){return r};return '+t.replace(/^COLLDATA/,'C')+'})()');
  n+=rows.length;empty+=rows.filter(r=>!String(r[1]).trim()).length;}
 if(empty){console.log('FAIL empty urdu',k,empty);bad++}}
if(bad)process.exit(1);console.log('OK missing_urdu_1227');
