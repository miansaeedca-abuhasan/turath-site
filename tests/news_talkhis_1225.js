const fs=require('fs');const n=JSON.parse(fs.readFileSync('news.json','utf8'));
const h=n.find(x=>x.id==='20261225d'),g=n.find(x=>x.id==='20261225e');
if(!h||!g||!h.kl||!h.kl.hi.includes('jami')||!g.kl.gu.includes('jami')||h.i.ur.length!==1||g.i.ur.length!==1||!/ہندی/.test(h.t.ur)||!/گجراتی/.test(g.t.ur)){console.log('FAIL');process.exit(1)}
const ix=fs.readFileSync('index.html','utf8');if(!ix.includes('"id":"20261225d"')||!ix.includes('"id":"20261225e"')){console.log('FAIL inline');process.exit(1)}console.log('ok');
