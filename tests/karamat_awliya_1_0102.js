// كرامات الأولياء للالكائي (sh13150) added from the owner's EPUB 13150 (02-01-2027)
const fs=require('fs');let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const reg=fs.readFileSync('coll/index.js','utf8');const arr=JSON.parse(reg.slice(reg.indexOf('['),reg.lastIndexOf(']')+1));
const e=arr.find(x=>x.key==='sh13150');ok(e,'registry');
if(e){ok(e.count===379,'count '+e.count);ok(e.sections.every(s=>s[2]>=1&&s[3]<=e.count&&s[2]<=s[3]),'sections');ok(e.pg&&fs.existsSync('coll/pg/'+e.pg),'page labels');
 ok(!e.sections.some(s=>/\[\s*$/.test(s[1])),'cut section label');
 let rows=[];for(const f of e.files.ar){const s=fs.readFileSync('coll/'+f[2],'utf8');rows=rows.concat(JSON.parse(s.slice(s.indexOf(',[[')+1,s.lastIndexOf(')'))));}
 ok(rows.length===379,'rows');ok(!rows.some(r=>/^الصفحة: ?\d+$/.test(r[1])),'page footer rows');ok(!rows.some(r=>/ﷺ/.test(r[1])),'symbol');
 ok(!rows.some(r=>/^§.*\[\s*$/.test(r[1])),'cut heading');}
const idx=fs.readFileSync('index.html','utf8');ok(idx.includes('"sh13150":10'),'HB_CAT');
const news=JSON.parse(fs.readFileSync('news.json','utf8'));ok(news.some(n=>n.id==='20270101a'&&n.keys.includes('sh13150')),'news');
ok(fs.readFileSync('offline.json','utf8').includes('"c_sh13150"'),'offline');
console.log(bad?'FAILED':'ok karamat_awliya_1_0102');process.exit(bad?1:0);
