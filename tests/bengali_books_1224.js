const fs=require('fs'),assert=require('assert');
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));
const want={lulumarjan:1906,tayalisi:2891,riyad:1896,marasilabudawud:543,daeefmajmua:1499,sh13170:1594,musnadshihab:1499,musnadshafiiur:1819,sahifahamamur:139,virtuesgooddeeds:93,bukhari:3000,muslim:5000,tirmidhi:2400,abudawud:5000};
for(const [k,n] of Object.entries(want)){const e=A.find(x=>x.key===k);assert(e,k);assert(e.langs.includes('bn'),k+' bn');
 let c=0;for(const f of e.files.bn){const t=fs.readFileSync('coll/'+f[2],'utf8');const r=JSON.parse(t.slice(t.indexOf('[['),t.lastIndexOf(']])')+2));c+=r.filter(x=>x[1]).length;}
 assert(c>=n,k+' '+c+'<'+n);}
const nw=JSON.parse(fs.readFileSync('news.json','utf8'));assert(JSON.stringify(nw).includes('20261224c'),'news card');
console.log('ok');
