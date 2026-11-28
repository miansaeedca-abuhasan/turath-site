// owner 28-11-2026: translator tab/name inside the book is short; the book list keeps the full registry name
const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}else console.log('ok',m)};
const src=fs.readFileSync(__dirname+'/../index.html','utf8');
const f=new Function(src.match(/const shortTr = [\s\S]*?return x; \};/)[0]+';return shortTr')();
for(const [a,b] of [['ابو ثمامہ محمد عبد اللہ سلیم','محمد عبداللہ سلیم'],['مولانا قاضی ملک محمد اسماعیل','قاضی محمد اسماعیل'],['مولانا محمد احمد ولد پیر','مولانا محمد احمد'],['مولانا محمد احمد دلپذیر','مولانا محمد احمد دلپذیر'],['Abu Thumamah Muhammad Abdullah Saleem','Muhammad Abdullah Saleem'],['الشيخ محمد صادق العمري','الشيخ محمد صادق العمري']])ck(f(a)===b,a+' => '+f(a));
ck((src.match(/shortTr\(/g)||[]).length>=4,'applied at the tab/row/switcher places');
const reg=fs.readFileSync(__dirname+'/../coll/index.js','utf8');ck(reg.includes('ابو ثمامہ محمد عبد اللہ سلیم'),'registry keeps the full name for the list');
console.log(bad?'FAILED':'OK');process.exit(bad?1:0)
