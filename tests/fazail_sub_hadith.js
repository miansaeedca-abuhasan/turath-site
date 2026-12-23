const fs=require('fs');
function rows(f){const t=fs.readFileSync(f,'utf8');return Object.fromEntries(JSON.parse(t.slice(t.indexOf('",[[')+2,t.lastIndexOf(']')+1)).map(r=>[r[0],r[1]]));}
const fz=fs.readdirSync('coll').filter(f=>/^fazail_(ur|ar)_1_/.test(f));
const ur=rows('coll/fazail_ur_1_0f0c3a.js'),ar=rows('coll/fazail_ar_1_2dc288.js');
const chk=[[542,'ابو طلحہ'],[543,'شقیق بن سلمہ'],[585,'ابن ابی ملیکہ'],[589,'ابومریم'],[595,'ککڑی'],[600,'عمروبن غالب']];
for(const [r,w] of chk){const n=(ur[r].match(new RegExp(w,'g'))||[]).length;if(n<1)throw new Error('missing '+w);
 if(ur[r].split(w)[1]===undefined)throw new Error('x');
 if(ur[r].split('«').length!==2)throw new Error('dup sub block in '+r);
 if(ar[r].split('\n').length<3)throw new Error('ar sub missing '+r);}
console.log('FAZAIL SUB OK');
