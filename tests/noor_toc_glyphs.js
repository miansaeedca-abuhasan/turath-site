// Tafsir Noor al-Huda contents: no InPage glyph letters (u i o e t y …) or honorific symbols in the per-para contents (owner 02-12-2026)
const fs=require('fs');let bad=0;
for(const f of fs.readdirSync('coll/ntoc').filter(f=>f.startsWith('tafsirnoor_'))){
  const t=fs.readFileSync('coll/ntoc/'+f,'utf8');
  const m=t.match(/(^|[^A-Za-z])[A-Za-z]($|[^A-Za-z])/g);
  if(m){bad++;console.log('FAIL glyph',f,m.slice(0,3));}
  if(/[ؓؒؑﷺ]/.test(t)){bad++;console.log('FAIL symbol',f);}
}
const all=fs.readdirSync('coll/ntoc').filter(f=>f.startsWith('tafsirnoor_')).map(f=>fs.readFileSync('coll/ntoc/'+f,'utf8')).join('');
for(const w of ['سیدنا عیسیٰ علیہ السلام','مریم و مسیح علیہما السلام','انبیاء علیہم السلام','رضی اللہ عنہم','رحمہ اللہ'])if(!all.includes(w)){bad++;console.log('FAIL missing',w);}
if(bad){process.exit(1)}console.log('OK');
