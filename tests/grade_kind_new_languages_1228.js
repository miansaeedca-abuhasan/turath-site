const fs=require('fs');const s=fs.readFileSync(__dirname+'/../index.html','utf8');
const codes=['it','nl','ja','zh','ko','vi','th','az','kk','sq','fil','tg','so','jv','ha','tt','tk','kmr','ckb','ug','sd','ml','mr','te','kn','as','my','si','wo','ce'];
for(const c of codes){const m=s.match(new RegExp('Object\\.assign\\(I\\.'+c+',(\\{"grade":[^\\n]*?\\})\\);'));
 if(!m){console.log('FAIL missing',c);process.exit(1)}
 const o=JSON.parse(m[1]);
 if(Object.keys(o.grade).length!==4||Object.keys(o.kind).length!==9||Object.keys(o.field).length!==16||o.tjNames.length!==18){console.log('FAIL size',c);process.exit(1)}}
const re=/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g;let x;while((x=re.exec(s))){try{new Function(x[1])}catch(e){console.log('SYNTAX',e.message);process.exit(1)}}
console.log('OK');
