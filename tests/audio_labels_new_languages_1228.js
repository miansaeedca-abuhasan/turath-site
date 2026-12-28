const fs=require('fs');const s=fs.readFileSync(__dirname+'/../audio-en.js','utf8');
const codes=['it','nl','ja','zh','ko','vi','th','az','kk','sq','fil','tg','so','jv','ha','tt','tk','kmr','ckb','ug','sd','ml','mr','te','kn','as','my','si','wo','ce'];
for(const c of codes){const m=s.match(new RegExp('\\n    '+c+': (\\{[^\\n]*\\})'));if(!m){console.log('FAIL',c);process.exit(1)}
 const o=JSON.parse(m[1].replace(/,?$/,''));if(Object.keys(o).length!==8){console.log('FAIL size',c);process.exit(1)}}
try{new Function(s)}catch(e){console.log('SYNTAX',e.message);process.exit(1)}
console.log('OK');
