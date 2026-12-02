const fs=require('fs');
const s=fs.readFileSync('coll/index.js','utf8');
const i=s.indexOf('"key":"tafsirnoor"');const j=s.indexOf('intro":',i)+7;
let d=0,k=j;for(;k<s.length;k++){if(s[k]=='[')d++;if(s[k]==']'){d--;if(!d){k++;break}}}
const intro=JSON.parse(s.slice(j,k));const all=intro.flatMap(x=>x[1]);
let bad=0;const t=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
t(all.filter(p=>p.startsWith('﴿')&&/\[[^\]]+: [۰-۹]+\]$/.test(p)).length>=6,'verses with refs');
t(!all.some(p=>/[ً-ْ]\s*\)\)|\(\([؀-ۿ]/.test(p)),'no (( ))');
t(all.some(p=>p.startsWith('«خَيْرُكُمْ')&&p.endsWith('»')),'hadith in « »');
t(all.some(p=>/جامع ترمذی \(۲۹۲۶\)/.test(p)),'ref digits');
t(all.some(p=>p.startsWith('’’اور یقیناً')),'translation quotes');
console.log(bad?'FAILED':'OK noor intro');process.exit(bad?1:0);
