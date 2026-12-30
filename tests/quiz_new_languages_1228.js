// quiz banks of the new interface languages: same structure and refs as English, no empty strings, code in loader list
const fs=require('fs');
const LANGS=['it','nl','ja','zh','ko','vi','th','az','kk','sq','fil','tg','so','jv','ha','tt','tk','kmr','ckb','ug','sd','ml','mr','te','kn','te','as','my','si','wo','ce'];
const rd=c=>{let d;global.QUIZDATA=(l,x)=>{d=x};delete require.cache[require.resolve('../quiz/data_'+c+'.js')];require('../quiz/data_'+c+'.js');return d};
const en=rd('en');
const html=fs.readFileSync(__dirname+'/../index.html','utf8');
const m=html.match(/\[('tr'[^\]]*)\]\.includes\(ui\)/);
if(!m)throw new Error('loader list not found');
for(const c of LANGS){
  const d=rd(c);
  if(!m[1].includes("'"+c+"'"))throw new Error(c+' not in loader list');
  for(const w in en)for(const k in en[w]){
    const a=en[w][k],b=d[w]&&d[w][k];
    if(!b||a.length!==b.length)throw new Error(c+' '+w+k+' length');
    a.forEach((r,i)=>{const s=b[i];if(s.length!==r.length||s[s.length-1]!==r[r.length-1])throw new Error(c+' row '+i);s.forEach(x=>{if(!x||!String(x).trim())throw new Error(c+' empty '+i)})});
  }
}
console.log('OK');
