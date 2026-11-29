// owner 28-11-2026: «اپڈیٹس» announces the section «متفرق pdf کتب» and every book in it; each line says the book is now in that section
const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
const n=JSON.parse(fs.readFileSync(__dirname+'/../news.json','utf8')),c=n.find(x=>x.id==='20261128a'),h=fs.readFileSync(__dirname+'/../index.html','utf8');
const nb=(h.match(/const MISC_PDF=\[([\s\S]*?)\];/)[1].match(/\.pdf'\]|-n'\]/g)||[]).length;
ck(nb===6,'6 misc books: '+nb);
for(const l of ['ur','ar','en','bn','hi','gu','fr'])ck(c.i[l].length===8&&c.l.length===8,'lang '+l+' lines='+c.i[l].length);
ck(c.l[1]==='#/sec/misc'&&c.l.slice(2).every((x,i)=>x==='#/pdf/'+i),'links: section + each book');
ck(c.i.ur.slice(2).every(x=>/متفرق pdf کتب» میں شامل ہو چکی ہے/.test(x)),'every Urdu book line says it is now in the section');
ck(h.includes('"id":"20261128a"')&&h.includes('#/pdf/5'),'inline copy in index.html updated');
console.log(bad?'FAILED':'OK');process.exit(bad)
