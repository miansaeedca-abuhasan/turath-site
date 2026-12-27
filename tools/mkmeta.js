// data/meta.js = everything in data/d1..d10 EXCEPT the 36 MB of hadith text, so the app can start without them.
// Run through tools/rehash.py after any change to data/d*.js.
global.window=global;const fs=require('fs');process.chdir(__dirname+'/..');
for(let i=1;i<=10;i++)eval(fs.readFileSync('data/d'+i+'.js','utf8'));
const D=TURATH_DATA,M={};for(const k of Object.keys(D))if(k!=='hadith')M[k]=D[k];
const refs={};D.hadith.forEach(h=>{if(h.refs&&h.refs.length)refs[h.num]=h.refs});
const LANGN={bn:['تلخیص الجامع الکامل — বাংলা','Talkhis Al-Jame Al-Kamil — বাংলা'],hi:['تلخیص الجامع الکامل — हिन्दी','Talkhis Al-Jame Al-Kamil — हिन्दी'],gu:['تلخیص الجامع الکامل — ગુજરાતી','Talkhis Al-Jame Al-Kamil — ગુજરાતી'],fr:['تلخیص الجامع الکامل — Français','Talkhis Al-Jame Al-Kamil — Français'],ne:['تلخیص الجامع الکامل — नेपाली','Talkhis Al-Jame Al-Kamil — नेपाली'],rur:['تلخیص الجامع الکامل — Roman Urdu','Talkhis Al-Jame Al-Kamil — Roman Urdu'],ta:['تلخیص الجامع الکامل — தமிழ்','Talkhis Al-Jame Al-Kamil — தமிழ்'],id:['تلخیص الجامع الکامل — Indonesia','Talkhis Al-Jame Al-Kamil — Indonesia'],tr:['تلخیص الجامع الکامل — Türkçe','Talkhis Al-Jame Al-Kamil — Türkçe'],de:['تلخیص الجامع الکامل — Deutsch','Talkhis Al-Jame Al-Kamil — Deutsch'],bs:['تلخیص الجامع الکامل — Bosanski','Talkhis Al-Jame Al-Kamil — Bosanski'],es:['تلخیص الجامع الکامل — Español','Talkhis Al-Jame Al-Kamil — Español'],pt:['تلخیص الجامع الکامل — Português','Talkhis Al-Jame Al-Kamil — Português'],ru:['تلخیص الجامع الکامل — Русский','Talkhis Al-Jame Al-Kamil — Русский'],fa:['تلخیص الجامع الکامل — فارسی','Talkhis Al-Jame Al-Kamil — فارسی']};
const FULLB={key:'jamik',name:'الجامع الكامل في الحديث الصحيح الشامل',name_en:'Al-Jame Al-Kamil (full, Arabic)',kind:'full'};
const VIRT=(D.langs||[]).map(l=>{if(!LANGN[l])throw new Error('add the name of language '+l+' to tools/mkmeta.js');return{key:'jami_'+l,name:LANGN[l][0],name_en:LANGN[l][1],kind:'lang',lang:l}});
M.booksList=D.books.slice(0,1).concat([FULLB],VIRT,D.books.slice(1));
fs.writeFileSync('data/meta.js','window.TURATH_META='+JSON.stringify(M)+';window.TURATH_REFS='+JSON.stringify(refs)+';');
console.log('meta.js',Math.round(fs.statSync('data/meta.js').size/1e3)+' KB');
