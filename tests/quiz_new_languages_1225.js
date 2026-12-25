const fs=require('fs');
function load(l){let d;global.QUIZDATA=(a,b)=>{d=b};eval(fs.readFileSync('quiz/data_'+l+'.js','utf8'));return d}
const en=load('en');
const LANGS=['tr','de','bs','id','rur'];
for(const L of LANGS){
 const tr=load(L);
 for(const w of ['a','k'])for(const c of ['seerah','sahaba','adhkar']){
  if(tr[w][c].length!==150)throw new Error('count '+L+w+c);
  tr[w][c].forEach((q,i)=>{if(q.length!==6||q[5]!==en[w][c][i][5])throw new Error('shape '+L+w+c+i)});
  const same=tr[w][c].filter((q,i)=>q[0]===en[w][c][i][0]).length;
  if(same>8)throw new Error('untranslated prompts '+L+w+c+' '+same);
 }
}
const h=fs.readFileSync('index.html','utf8');
const m=h.match(/NLC\.includes\(ui\) \? \((\[[^\]]*\])\.includes\(ui\)/);
if(!m)throw new Error('loader');
const list=JSON.parse(m[1].replace(/'/g,'"'));
for(const L of LANGS)if(!list.includes(L))throw new Error('loader lacks '+L);
console.log('ok quiz '+LANGS.join(','));
