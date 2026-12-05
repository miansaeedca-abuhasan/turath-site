// owner 04-12-2026: "(10، 12)" not "(10: 12)"; 19 single-reference hadith red; Word red numbers in short takhrij; hadith 9762 only 12 red
const fs=require('fs');global.window={};const H={};
global.TURATH_CHUNK=(c,a)=>{for(const h of a)H[h.num]=h};
for(const f of fs.readdirSync('data/h'))if(f.endsWith('.js'))eval(fs.readFileSync('data/h/'+f,'utf8'));
let bad=0;const F=m=>{console.log('FAIL',m);bad++};
const reds=s=>[...(s||'').matchAll(/([^]*)/g)].map(m=>m[1]).filter(x=>/\d/.test(x));
for(const n in H){for(const k of['takhrij','tks']){const t=(H[n][k]||'').replace(/[-]/g,'');
 if(/\(\d+\s*:\s*\d+[^()]*\)/.test(t)&&/^[\d\s:،\-–\/()]*$/.test((t.match(/\(\d+\s*:\s*\d+[^()]*\)/)||[''])[0]))F('colon '+n+' '+k)}}
for(const n of[366,411,412,438,441,481,501,695,775,842,945,1254,1329,1480,1743,1814,1961,1972,2083])
 if(!reds(H[n].takhrij).length||!reds(H[n].tks).length)F('19 '+n);
if(reds(H[9762].takhrij).join()!=='12'||reds(H[9762].tks).join()!=='12')F('9762 '+reds(H[9762].tks));
if(reds(H[1].tks).join()!=='1907')F('1');
if(reds(H[26].tks).join()!=='11')F('26 '+reds(H[26].tks));
if(bad)process.exit(1);console.log('PASS takhrij_comma_red');
