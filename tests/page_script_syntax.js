const s=require('fs').readFileSync(__dirname+'/../index.html','utf8');let bad=0;
[...s.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].forEach((x,i)=>{try{new Function(x[1])}catch(e){console.log('script',i,e.message);bad++}});
console.log(bad?'FAIL':'OK');process.exit(bad?1:0);
