const fs=require('fs');const n=JSON.parse(fs.readFileSync('news.json','utf8'));const c=n.find(x=>x.id==='20261225a');
if(!c||!c.kl||!c.kl.hi.includes('jami')||!c.kl.gu.includes('jami')||c.i.ur.length!==2){console.log('FAIL');process.exit(1)}
if(!fs.readFileSync('index.html','utf8').includes('"id":"20261225a"')){console.log('FAIL inline');process.exit(1)}console.log('ok');
