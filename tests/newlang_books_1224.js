// owner 24-12-2026: Gujarati Hayatus Sahaba + Muntakhab Ahadith, Hindi Quran Encyclopedia, Jami al-Aslayn, Adab bn/fr/hi Sahih tab
const fs=require('fs');let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
const s=fs.readFileSync('coll/index.js','utf8');const R=JSON.parse(s.slice(s.indexOf('COLLS(')+6,s.lastIndexOf(')')));const g=k=>R.find(x=>x.key===k);
const rows=(k,l)=>{let a=[];for(const f of g(k).files[l]){const t=fs.readFileSync('coll/'+f[2],'utf8');a=a.concat(JSON.parse(t.slice(t.indexOf('[['),t.lastIndexOf(']])')+2)))}return a};
const off=JSON.parse(fs.readFileSync('offline.json','utf8'));
for(const [k,l,n] of [['hayatussahabagu','gu',2560],['muntakhabahadithgu','gu',1619],['qench','hi',716],['jamialaslayn','ar',839]]){
 ok(g(k),k+' registered');const r=rows(k,l);ok(r.length===n,k+' rows '+r.length);ok(g(k).count===n,k+' count');
 ok(r.every((x,i)=>x[0]===i+1),k+' ids sequential');ok(r.every(x=>x[1]&&x[1].length>2),k+' no empty rows');
 const sec=g(k).sections;ok(sec[0][2]===1&&sec[sec.length-1][3]===n,k+' sections cover all rows');
 ok(off.groups.some(x=>x.id==='c_'+k&&x.f.length),k+' offline group');}
const m=rows('muntakhabahadithgu','ar');ok(m.length===1619,'muntakhab arabic rows');
ok(Object.keys(g('muntakhabahadithgu').nn).length===112,'muntakhab note rows');
const a=g('adab');ok(a.langs.join().indexOf('ar,ur,en,hi,bn,fr')===0,'adab langs');
for(const l of['bn','fr']){const r=rows('adab',l);ok(r.length===1303,'adab '+l);ok(r.filter(x=>x[3]&&x[3].u2).length===963,'adab '+l+' sahih tab')}
ok(rows('adab','hi').filter(x=>x[3]&&x[3].u2).length===901,'adab hi sahih tab');
ok(rows('adab','ur').length===1322&&rows('adab','en').length===1322,'adab ur/en untouched');
const h=fs.readFileSync('index.html','utf8');ok(/TWP=\[\['adab','sahihadabmufrad'\]/.test(h),'adab/sahih one row');
ok(h.includes('"qench":12')&&h.includes('"jamialaslayn":5'),'categories');
const nj=JSON.parse(fs.readFileSync('news.json','utf8')).find(x=>x.id==='20261224b');ok(nj&&nj.keys.length===4&&['ur','ar','en','bn','hi','gu','fr'].every(l=>nj.i[l].length===4),'news card');
console.log(bad?'FAILED':'ok');process.exit(bad?1:0);
