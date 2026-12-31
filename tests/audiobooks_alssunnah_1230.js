const fs=require('fs');let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
const ids={sbk:95,smu:106,smw:57,sab:49,sna:48,sib:38,sti:34,sah:290};
for(const [id,n] of Object.entries(ids)){
 let d;global.ABD=x=>{d=x};eval(fs.readFileSync('idb/ab_'+id+'.js','utf8'));
 ok(d&&d.p[0][2].length===n,id+' count '+d.p[0][2].length);
 ok(d.p[0][2].every(f=>/^[0-9a-f]{32}\.mp3$/.test(f[1])),id+' file names');
 ok(new Set(d.p[0][2].map(f=>f[1])).size===n,id+' unique');
}
const h=fs.readFileSync('index.html','utf8');
ok(/AVAIL = \[[^\]]*'sah'/.test(h)&&/FOLD = \[\['ar', \[[^\]]*'sti'/.test(h),'registered');
ok(/media-src https:\/\/alssunnah\.obs\.me-east-1\.myhuaweicloud\.com/.test(fs.readFileSync('_headers','utf8')),'CSP');
console.log(bad?'FAILED':'OK');process.exit(bad?1:0);
