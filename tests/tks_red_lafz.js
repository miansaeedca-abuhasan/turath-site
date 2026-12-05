// Talkhis takhrij (tks): the number of the reference whose wording is the hadith's wording is red (tools/tks_red_lafz.py); text itself unchanged
const fs=require('fs');process.chdir(__dirname+'/..');const H={};
global.TURATH_CHUNK=(c,r)=>r.forEach(h=>{if(h.num>0)H[h.num]=h});
for(const f of fs.readdirSync('data/h'))eval(fs.readFileSync('data/h/'+f,'utf8'));
const red=t=>(t.match(/[^]*?/g)||[]).filter(x=>/\d/.test(x)).map(x=>x.replace(/[()]/g,''));
const bad=[];const chk=(n,r)=>{const g=red(H[n].tks).join('|');if(g!==r)bad.push(n+' red numbers "'+g+'" expected "'+r+'"')};
chk(261,'1436');chk(300,'758');chk(301,'758');chk(13038,'1619');chk(13000,'1410');
if(!/رواه مسلم \(1436، 121\)\.$/.test(H[261].tks))bad.push('261 exact form '+JSON.stringify(H[261].tks));
const n=Object.values(H).filter(h=>red(h.tks||'').length).length;if(n<15700)bad.push('hadith with a red number in tks: '+n);
console.log(bad.length?'FAIL '+bad.join('; '):'PASS tks_red_lafz ('+n+')');process.exit(bad.length?1:0);
