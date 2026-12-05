// every idb/pn file: length = rows of the library book, >=80% rows labelled, printed numbers never run far backwards, id listed in PNIDS
const fs=require('fs');
const cat=fs.readFileSync('idb/rcat.js','utf8');const B=JSON.parse(cat.slice(cat.indexOf('{'),cat.lastIndexOf('})')+1)).b;const C={};B.forEach(r=>C[r[0]]=r);
const html=fs.readFileSync('index.html','utf8');const ids=new Set(html.match(/PNIDS = new Set\(\[([\d,]+)\]\)/)[1].split(',').map(Number));
let bad=0,n=0;
for(const f of fs.readdirSync('idb/pn')){const id=+f.replace('.js','');n++;
 const a=JSON.parse(fs.readFileSync('idb/pn/'+f,'utf8').replace(/^RBPN\(\d+,/,'').replace(/\);$/,''));
 if(!C[id]||a.length!==C[id][4]){console.log('FAIL length',id,a.length,C[id]&&C[id][4]);bad=1}
 const lab=a.filter(v=>v).length;if(lab<0.8*a.length){console.log('FAIL coverage',id,lab,a.length);bad=1}
 let back=0,prev=0;for(const v of a){if(!v)continue;const x=Array.isArray(v)?v[0]:v;if(x<prev)back++;prev=Array.isArray(v)?v[1]:v}
 if(back>0.03*lab){console.log('FAIL order',id,back,lab);bad=1}
 if(!ids.has(id)){console.log('FAIL not in PNIDS',id);bad=1}}
if(bad)process.exit(1);console.log('OK printed-number files',n);
