// Tuhfat al-Muslim (Alawi): the one real Urdu footnote of the file (hadith 2, printed p.168) was glued into the takhrij in Arabic-letter spelling.
const fs=require('fs'),g=fs.readdirSync('coll').filter(f=>/^muslim_ur_1_/.test(f))[0];
const s=fs.readFileSync('coll/'+g,'utf8'),rows=JSON.parse(s.slice(s.indexOf(',[[')+1,s.lastIndexOf(')')));
const x=rows.find(r=>r[0]===1)[3];let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
ok(!/[هك]ي|طهكانا|صيغه/.test(x.k),'takhrij has no Arabic-letter Urdu tail');
ok(/وهو في \(\(جامع الأصول\)\) برقم \(۸۲۰۰\)$/.test(x.k),'takhrij ends at the Jami al-Usul reference');
ok(/\n§حاشیہ\nاور «فليتبوأ» امر کا صیغہ ہے/.test(x.f2)&&/ٹھکانا جہنم بنائے۔$/.test(x.f2),'note is in the sharh tab under «حاشیہ» in Urdu letters');
console.log(bad?'FAILED':'PASS');process.exit(bad?1:0);
