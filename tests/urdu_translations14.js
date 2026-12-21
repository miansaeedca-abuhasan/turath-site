const fs=require('fs');const s=fs.readFileSync('coll/index.js','utf8');const R=JSON.parse(s.slice(s.indexOf('(')+1,s.lastIndexOf(')')));const M={};R.forEach(x=>M[x.key]=x);
const MIN={bulugh:1300,marasilabudawud:540,sh12520:7400,sh22804:5200,sh9771:4700,sh13122:2800,tayalisi:2800,lulumarjan:1900,sh13170:1500,sh13071:1100,ibnhibban:7150,bazzar:10300,sh10480:4800,sh21108:6700,sahifahamamur:139,hakim:8700,sh22547:5900,kubranasai:10600,majma:18500,sh9944:37000,mujamkabir:21100,ahmad:27200,kubrabayhaqi:21000,abdrazzaq:18400,daeefmajmua:1499,virtuesgooddeeds:93};
let bad=0;for(const k in MIN){const x=M[k];if(!x||!(x.langs||[]).includes('ur')||!x.files.ur){console.log('FAIL',k);bad++;continue}let n=0;for(const f of x.files.ur){const t=fs.readFileSync('coll/'+f[2],'utf8');n+=JSON.parse(t.slice(t.indexOf('[',t.indexOf(',',t.indexOf(',')+1)),t.lastIndexOf(')'))).length;}
if(n<MIN[k]){console.log('FAIL rows',k,n);bad++}}
if(M.sahifahhammam){console.log('FAIL dup sahifahhammam');bad++}
console.log(bad?'FAILED':'URDU14 OK');process.exit(bad?1:0);
