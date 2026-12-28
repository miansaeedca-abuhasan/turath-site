const fs=require('fs');const s=fs.readFileSync(__dirname+'/../index.html','utf8');
const codes=['it','nl','ja','zh','ko','vi','th','az','kk','sq','fil','tg','so','jv','ha','tt','tk','kmr','ckb','ug','sd','ml','mr','te','kn','as','my','si','wo','ce'];
for(const n of ['GP','IP','DP','DH','PM']){const m=s.match(new RegExp('const '+n+'=\\{[\\s\\S]*?\\};\\n'));
 for(const c of codes){if(!new RegExp('[,{]'+c+':\\[').test(m[0])){console.log('FAIL',n,c);process.exit(1)}}}
const k=s.indexOf('/*NEWINST*/');const seg=s.slice(k-9000,k);
for(const c of codes){if(!new RegExp(',\\s*'+c+':\\[').test(seg)){console.log('FAIL update',c);process.exit(1)}}
// syntax of inline scripts
const re=/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g;let x;while((x=re.exec(s))){try{new Function(x[1])}catch(e){console.log('SYNTAX',e.message);process.exit(1)}}
console.log('OK');
