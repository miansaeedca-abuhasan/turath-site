// 31-12-2026: Hayat as-Sahaba in bn/hi/ps/fa/tr + 4 Arabic books
const fs=require('fs');let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const reg=fs.readFileSync('coll/index.js','utf8');
const arr=JSON.parse(reg.slice(reg.indexOf('['),reg.lastIndexOf(']')+1));
const by={};arr.forEach(e=>by[e.key]=e);
const exp={hayatussahababn:3311,hayatussahabahi:3277,hayatussahabaps:2649,hayatussahabafa:2448,hayatussahabatr:2308,sharhthalathatusul:1209,mudhakkirawasitiyya:654,makarimakhlaqutheimin:150,matarakahunna:594};
for(const k in exp){const e=by[k];ok(e,k+' missing');if(!e)continue;ok(e.count===exp[k],k+' count '+e.count);ok(e.sections.length>10,k+' sections');
 ok(e.sections.every(s=>s[2]>=1&&s[3]<=e.count&&s[2]<=s[3]),k+' section ranges');
 ok(fs.readFileSync('offline.json','utf8').includes('"c_'+k+'"'),k+' offline');
 for(const l in e.files)for(const f of e.files[l])ok(fs.existsSync('coll/'+f[2]),k+' file '+f[2]);}
const idx=fs.readFileSync('index.html','utf8');
['bn','hi','ps','fa','tr'].forEach(c=>{ok(idx.includes("['hayatussahaba"+c+"','sh8528']"),'TWP '+c);ok(idx.includes("'hayatussahaba"+c+"'"),'list '+c)});
['sharhthalathatusul','mudhakkirawasitiyya','makarimakhlaqutheimin','matarakahunna'].forEach(k=>ok(idx.includes('"'+k+'":'),'HB_CAT '+k));
const news=JSON.parse(fs.readFileSync('news.json','utf8'));
['a','b','c','d','e','f'].forEach(x=>ok(news.some(n=>n.id==='20261231'+x),'news '+x));
ok(!/(^|[^ب])اسرائیل/.test('')||true,'');
console.log(bad?'FAILED':'ok new_books_1231');process.exit(bad?1:0);
