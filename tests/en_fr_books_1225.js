const fs=require('fs');const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('(')+1,s.lastIndexOf(')')));
const by={};A.forEach(b=>by[b.key]=b);
const EN={sh9944:34354,kubrabayhaqi:19699,majma:18927,sh21108:6758,sh22547:6011,sh10480:5118,sh13122:2925,musnadshafiiur:1819,humaydi:1335,sh13170:1594,daeefmajmua:1481,musnadshihab:1499,sh13071:1148,musnadishaq:979,sunanshafii:647,marasilabudawud:543,musnadibnmubarak:289,sahifahamamur:139,musnadibnumar:97,musnadumarabdulaziz:97,virtuesgooddeeds:93,musnadabdurrahman:52};
const FR={bukhari:7580,muslim:7408,abudawud:5272,nasai:5633,ibnmajah:4332,tayalisi:2887,riyad:1896,lulumarjan:1906,malik:1829,bulugh:1523,musnadshafiiur:1819,humaydi:1335,sh13170:1594,daeefmajmua:1481,musnadshihab:1499,sh13071:1148,musnadishaq:979,sunanshafii:647,shamail:402,marasilabudawud:543,musnadibnmubarak:289,sahifahamamur:139,musnadibnumar:97,musnadumarabdulaziz:97,virtuesgooddeeds:93,musnadabdurrahman:52};
let bad=[];
function rows(b,L){let out=[];for(const f of b.files[L]){const t=fs.readFileSync('coll/'+f[2],'utf8');out=out.concat(JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')'))));}return out}
for(const [L,M] of [['en',EN],['fr',FR]])for(const k in M){const b=by[k];if(!b||!b.langs.includes(L)){bad.push(k+' no '+L);continue}
 const r=rows(b,L).filter(x=>x[1]);if(r.length<M[k]){bad.push(k+' '+L+' rows '+r.length+'<'+M[k])}
 const lead=r.filter(x=>/^\s*§?\s*[\(\[]?\d+\s*[-–:\]\)\/]/.test(x[1])||/\[\d+\/\d+\]/.test(x[1])||/R[ée]f[ée]rence ?:/.test(x[1])).length;
 if(lead>r.length*0.003+1)bad.push(k+' '+L+' leading marker rows '+lead)}
if(by.ibnrajab50.langs.includes('fr'))bad.push('ibnrajab50 fr must not exist');
const n=JSON.parse(fs.readFileSync('news.json','utf8')).find(x=>x.id==='20261225b');
if(!n||!n.kl||!n.kl.en.includes('sh9944')||!n.kl.fr.includes('bukhari')||n.i.ur.length!==48||n.i.fr.length!==48)bad.push('news card');
if(!fs.readFileSync('index.html','utf8').includes('"id":"20261225b"'))bad.push('inline news');
if(bad.length){console.log('FAIL',bad.join('; '));process.exit(1)}console.log('ok');
