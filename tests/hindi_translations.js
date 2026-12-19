// Hindi translation tabs of 12 existing books (owner 19-12-2026) + «नया» badge in the Hindi UI
const fs=require('fs');
const s=fs.readFileSync('coll/index.js','utf8');
const reg=JSON.parse(s.slice(s.indexOf('(')+1,s.lastIndexOf(')')));
const R={};reg.forEach(x=>R[x.key]=x);
const MIN={bukhari:7200,muslim:7300,abudawud:5200,tirmidhi:3800,nasai:5500,ibnmajah:4300,mishkat:5800,riyad:1890,adab:1200,sh13170:1500,sh13071:1100,humaydi:1100,bulugh:1300,malik:1800,tayalisi:2800,shamail:400,musnadishaq:950,musnadshafiiur:1800,sahihjamiur:8200,lulumarjan:1900,bahjatqulub:99,fathrabbani:86,hisnmuslim:276,daeefmajmua:1499,musnadibnumar:97,musnadibnmubarak:289,musnadabdurrahman:52,musnadumarabdulaziz:97,musnadshihab:1499,sahifahhammam:139,sahihadabmufrad:999,sunanshafii:648,virtuesgooddeeds:93};
let bad=0;const fail=m=>{console.log('FAIL',m);bad++};
for(const k in MIN){
  const x=R[k];if(!x||!(x.langs||[]).includes('hi')||!x.files.hi){fail(k+' no hi');continue}
  let n=0,pr=0;
  for(const f of x.files.hi){
    const t=fs.readFileSync('coll/'+f[2],'utf8');
    const rows=JSON.parse(t.slice(t.indexOf('[',t.indexOf(',',t.indexOf(',')+1)),t.lastIndexOf(')')));
    n+=rows.length;
    for(const r of rows){if(/ﷺ|"n|\\n/.test(r[1]))pr++;if(r[0]<1||r[0]>x.count)fail(k+' id out of range '+r[0])}
  }
  if(n<MIN[k])fail(k+' only '+n);
  if(pr)fail(k+' leftover marks '+pr);
}
const ix=fs.readFileSync('index.html','utf8');
if(!/HI_NEW/.test(ix)||!/'नया'/.test(ix))fail('Hindi new badge missing');
console.log(bad?'HINDI FAIL':'HINDI OK');process.exit(bad?1:0);
