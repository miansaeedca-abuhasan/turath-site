// owner 28-11-2026: «اپڈیٹس» announces the section «متفرق pdf کتب» and every book in it; each line says the book is now in that section
const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
const n=JSON.parse(fs.readFileSync(__dirname+'/../news.json','utf8')),c=n.find(x=>x.id==='20261128a'),h=fs.readFileSync(__dirname+'/../index.html','utf8');
const nb=(h.match(/const MISC_PDF=\[([\s\S]*?)\];/)[1].match(/\.pdf'\]|-n'\]|_1007'\]|Mein\.pdf'\]/g)||[]).length;
ck(nb===8,'8 misc books: '+nb);
for(const l of ['ur','ar','en','bn','hi','gu','fr'])ck(c.i[l].length===8&&c.l.length===8,'lang '+l+' lines='+c.i[l].length);
ck(c.l[1]==='#/sec/misc'&&c.l.slice(2).every((x,i)=>x==='#/pdf/'+i),'links: section + each book');
ck(c.i.ur.slice(2).every(x=>/متفرق pdf کتب» میں شامل ہو چکی ہے/.test(x)),'every Urdu book line says it is now in the section');
ck(h.includes('"id":"20261128a"')&&h.includes('#/pdf/5'),'inline copy in index.html updated');
const c2=n.find(x=>x.id==='20261129a');ck(c2&&c2.l.join()==='#/pdf/6,#/pdf/7'&&['ur','ar','en','bn','hi','gu','fr'].every(l=>c2.i[l].length===2)&&/متفرق pdf کتب» میں شامل ہو چکی ہے/.test(c2.i.ur[0])&&h.includes('"id":"20261129a"'),'7th+8th book card 20261129a');
console.log(bad?'FAILED':'OK');process.exit(bad)
