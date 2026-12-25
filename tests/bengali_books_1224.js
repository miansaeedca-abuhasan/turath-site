const fs=require('fs'),assert=require('assert');
const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));
const want={lulumarjan:1900,tayalisi:2880,riyad:1890,marasilabudawud:543,daeefmajmua:1480,sh13170:1590,musnadshihab:1490,musnadshafiiur:1800,sahifahamamur:139,virtuesgooddeeds:93,bukhari:7500,muslim:7300,tirmidhi:3800,abudawud:5200};
for(const [k,n] of Object.entries(want)){const e=A.find(x=>x.key===k);assert(e,k);assert(e.langs.includes('bn'),k+' bn');
 let c=0;for(const f of e.files.bn){const t=fs.readFileSync('coll/'+f[2],'utf8');const r=JSON.parse(t.slice(t.indexOf('[['),t.lastIndexOf(']])')+2));c+=r.filter(x=>x[1]).length;}
 assert(c>=n,k+' '+c+'<'+n);}
const nw=JSON.parse(fs.readFileSync('news.json','utf8'));const nc=nw.find(x=>x.id==='20261224c');assert(nc&&nc.keys.length===28&&nc.keys.includes('bukhari'),'news card');
console.log('ok');
const mk=fs.readFileSync('coll/muntakhabahadithgu_gu_1_09aa56.js','utf8');assert(!/Computerised|FARID BOOK|faridbook/.test(mk),'publisher lines');
const c=nw.find(x=>x.id==='20261224c');assert(c.keys.length===28&&c.keys.includes('bukhari'),'new badge keys');
console.log('ok2');
