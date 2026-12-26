const fs=require('fs');
const t=fs.readFileSync(__dirname+'/../daily.js','utf8');
const H=/[\u064B-\u0652]/;
let bad=0;
for(const m of t.matchAll(/«([^»]{1,300})»/g)){const s=m[1];if(H.test(s)&&/[\u06C1\u06BE\u06CC\u06A9\u06D2\u06C3]/.test(s)){bad++;console.log('BAD',s)}}
if(bad){console.log('FAIL');process.exit(1)}
if(!/«\u0633\u064F\u0628\u0652\u062D\u064E\u0627\u0646\u064E \u0627\u0644\u0644\u0651\u064E\u0647\u0650 \u0648\u064E\u0628\u0650\u062D\u064E\u0645\u0652\u062F\u0650\u0647\u0650»/.test(t)){console.log('FAIL missing');process.exit(1)}
for(const f of fs.readdirSync(__dirname+'/../quiz').filter(x=>/^data_/.test(x))){const q=fs.readFileSync(__dirname+'/../quiz/'+f,'utf8');if(/«[^»]*[\u064B-\u0652][^»]*[\u06CC\u06C1\u06C3][^»]*»/.test(q)){console.log('FAIL quiz',f);process.exit(1)}}
console.log('ok');
