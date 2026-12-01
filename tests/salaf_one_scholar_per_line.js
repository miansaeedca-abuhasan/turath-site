// Owner 30-11-2026: in the «سلف صالحین» biographies every scholar's saying stands on its own line.
const fs=require('fs');const S=fs.readFileSync('coll/index.js','utf8'),L=JSON.parse(S.slice(S.indexOf('(')+1,S.lastIndexOf(')')));
const e=L.find(x=>x.key==='siyar');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
let o=[];for(const f of e.files.ur){const t=fs.readFileSync('coll/'+f[2],'utf8');o=o.concat(JSON.parse(t.slice(t.indexOf('",[')+2,t.lastIndexOf(')'))))}
const s=e.sections.find(x=>x[0]===910),lines=o[s[2]-1][1].split('\n');
for(const n of ['احمد بن سعید رباطی نے کہا','ابو محمد دارمی نے کہا','نسائی نے کہا','قتیبہ بن سعید نے کہا','عبداللہ بن احمد بن شبویہ کہتے ہیں'])
  ck(lines.some(l=>l.startsWith(n)),'own line: '+n);
// no line holds two different «<name> نے کہا:» openings of named scholars one after the other
ck(!lines.some(l=>/۔ (?:احمد بن سعید رباطی|ابو محمد دارمی|نسائی) نے کہا:/.test(l)),'no glued scholars');
ck(lines.length>=60,'many lines: '+lines.length);
console.log(bad?'FAILED':'OK');process.exit(bad?1:0);
