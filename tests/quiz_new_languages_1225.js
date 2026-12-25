const fs=require('fs');
function load(l){let d;global.QUIZDATA=(a,b)=>{d=b};eval(fs.readFileSync('quiz/data_'+l+'.js','utf8'));return d}
const en=load('en'),tr=load('tr');
for(const w of ['a','k'])for(const c of ['seerah','sahaba','adhkar']){
 if(tr[w][c].length!==150)throw new Error('count '+w+c);
 tr[w][c].forEach((q,i)=>{if(q.length!==6||q[5]!==en[w][c][i][5])throw new Error('shape '+w+c+i)});
 const same=tr[w][c].filter((q,i)=>q[0]===en[w][c][i][0]).length;
 if(same>8)throw new Error('untranslated prompts '+w+c+' '+same);
}
if(!/NLC\.includes\(ui\) \? \(\['tr'\]/.test(fs.readFileSync('index.html','utf8')))throw new Error('loader');
console.log('ok quiz tr');
