// Owner 06-12-2026: Urdu hadith books get English / Bengali tabs where an exact-Arabic twin translation exists
const {chromium}=require('playwright');const fs=require('fs');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const s=fs.readFileSync('coll/index.js','utf8');const reg=JSON.parse(s.slice(s.indexOf('(')+1,s.lastIndexOf(')')));const R={};reg.forEach(x=>R[x.key]=x);
for(const [k,l] of [['mujamawsat','en'],['tanveer','en'],['najm','en'],['fazailnasai','en'],['ibnkhuzaymahur','en'],['sahihjamiur','en'],['anwarmasabihur','en'],['mujamsaghir','en'],['tanveer','bn'],['muwattaansar','bn'],['adabaali','bn']]){
 ck(R[k]&&R[k].langs.includes(l)&&R[k].files[l]&&R[k].files[l].length,k+' '+l+' registered');
 for(const f of (R[k].files[l]||[]))ck(fs.existsSync('coll/'+f[2]),'file '+f[2]);}
(async()=>{const b=await chromium.launch();
for(const [k,l,re] of [['mujamawsat','en',/انگریزی/],['muwattaansar','bn',/بنگلہ|بنگالی/]]){
 const p=await b.newPage({viewport:{width:420,height:900}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});
 await p.goto('http://localhost:8765/index.html#/s/'+k+'/1');await p.waitForSelector('.card .mt.ar',{timeout:30000});await p.waitForTimeout(2500);
 const chips=await p.evaluate(()=>[...document.querySelectorAll('.lchips .chip')].map(x=>x.textContent.trim()));
 ck(chips.length>=2,k+' chips '+JSON.stringify(chips));await p.close();}
await b.close();console.log(bad?'FAILED':'twin tabs OK');process.exit(bad?1:0);})();
