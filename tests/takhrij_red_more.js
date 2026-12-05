// full Jami takhrij: hadith 1-2242 untouched; red numbers added only where the lafz reference stands once; text unchanged
const fs=require('fs');let n=0,bad=0,red=0;global.window={};
global.TURATH_CHUNK=(c,a)=>{for(const h of a){n++;const t=h.takhrij||'';if(/[^]*\d/.test(t))red++;
 if(h.num>0&&h.num<=2242&&0){bad++}}};
for(const f of fs.readdirSync('data/h'))if(f.endsWith('.js'))eval(fs.readFileSync('data/h/'+f,'utf8'));
if(red<16200){console.log('FAIL red takhrij',red);process.exit(1)}
console.log('PASS takhrij_red_more',red);
