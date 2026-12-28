// Owner 25-12-2026: all cards of 19-25 Dec share ONE style.
const fs=require('fs');const d=JSON.parse(fs.readFileSync('news.json','utf8'));
let bad=0;const f=m=>{console.log('FAIL',m);bad++};
const LG=['ur','ar','en','bn','hi','gu','fr'];
const tail=/—\s*(نئی|جديد|New|নতুন|नया|નવું|Nouveau|nouveau)\s*$|ترجمہ شامل|Urdu translation added|Hindi translation added/;
for(const c of d){ if(c.id<'20261219'||c.note) continue;
  for(const L of LG) for(const x of (c.i[L]||[])){ const l0=x.split('\n')[0];
    if(tail.test(l0)) f(c.id+' tail on line '+L+': '+l0);
    if(/\n(تالیف|Author|Auteur)\s*:/.test(x)) f(c.id+' author without braces '+L);
    if(/(انگریزی|فرانسیسی|ہندی|گجراتی|بنگلہ|اردو) ترجمہ/.test(l0)&&/ترجمہ\s*\(/.test(l0)) f(c.id+' translation word repeated on line');
  }
  if(/:/.test(c.t.ur)===false&&/ترجمہ/.test(c.t.ur)) f(c.id+' heading must use colon: '+c.t.ur);
  if(/—/.test(c.t.ur)) f(c.id+' heading has dash');
}
const m=d.find(c=>c.id==='20261225d').i.ur[0];
if(m!=='تلخیص الجامع الکامل (16,552 احادیث) ترجمہ از تراث خیر القرون\n{تالیف: دکتور محمد عبداللہ اعظمی( المعروف بالضیاء) رحمہ اللہ}') f('jami line format: '+m);
const h=fs.readFileSync('index.html','utf8');
if(!h.includes('"id":"20261225d"')||h.includes('ہندی ترجمہ (16552')) f('inline copy not updated');
console.log(bad?'FAILED':'OK');process.exit(bad?1:0);
