const fs=require('fs');const s=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(s.slice(s.indexOf('(')+1,s.lastIndexOf(')')));
const by={};A.forEach(b=>by[b.key]=b);
const EN={sh9944:35843,kubrabayhaqi:20828,majma:18929,sh21108:7124,sh22547:6107,sh10480:5171,sh13122:2963,musnadshafiiur:1819,humaydi:1346,sh13170:1594,daeefmajmua:1481,musnadshihab:1499,sh13071:1149,musnadishaq:979,sunanshafii:647,marasilabudawud:543,musnadibnmubarak:289,sahifahamamur:139,musnadibnumar:97,musnadumarabdulaziz:97,virtuesgooddeeds:93,musnadabdurrahman:52};
const FR={bukhari:7580,muslim:7551,abudawud:5272,nasai:5633,ibnmajah:4332,tayalisi:2891,riyad:1896,lulumarjan:1906,malik:1829,bulugh:1527,musnadshafiiur:1819,humaydi:1346,sh13170:1594,daeefmajmua:1481,musnadshihab:1499,sh13071:1149,musnadishaq:979,sunanshafii:647,shamail:402,marasilabudawud:543,musnadibnmubarak:289,sahifahamamur:139,musnadibnumar:97,musnadumarabdulaziz:97,virtuesgooddeeds:93,musnadabdurrahman:52};
let bad=[];
function rows(b,L){let out=[];for(const f of b.files[L]){const t=fs.readFileSync('coll/'+f[2],'utf8');out=out.concat(JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')'))));}return out}
for(const [L,M] of [['en',EN],['fr',FR]])for(const k in M){const b=by[k];if(!b||!b.langs.includes(L)){bad.push(k+' no '+L);continue}
 const r=rows(b,L).filter(x=>x[1]);if(r.length<M[k]){bad.push(k+' '+L+' rows '+r.length+'<'+M[k])}
 const lead=r.filter(x=>/^\s*§?\s*[\(\[]?\d+\s*[-–:\]\)\/]/.test(x[1])||/\[\d+\/\d+\]/.test(x[1])||/R[ée]f[ée]rence ?:/.test(x[1])).length;
 if(lead>r.length*0.003+1)bad.push(k+' '+L+' leading marker rows '+lead)}
if(by.ibnrajab50.langs.includes('fr'))bad.push('ibnrajab50 fr must not exist');
const N=JSON.parse(fs.readFileSync('news.json','utf8'));const ne=N.find(x=>x.id==='20261225b'),nf=N.find(x=>x.id==='20261225c');
if(!ne||!nf||!ne.kl.en.includes('sh9944')||!nf.kl.fr.includes('bukhari')||ne.i.ur.length!==22||nf.i.ur.length!==26||ne.i.ur.some(x=>/فرانسیسی/.test(x))||nf.i.ur.some(x=>/انگریزی/.test(x))||!/انگریزی/.test(ne.t.ur)||!/فرانسیسی/.test(nf.t.ur))bad.push('news cards');
const ix=fs.readFileSync('index.html','utf8');if(!ix.includes('"id":"20261225b"')||!ix.includes('"id":"20261225c"'))bad.push('inline news');
if(bad.length){console.log('FAIL',bad.join('; '));process.exit(1)}console.log('ok');
