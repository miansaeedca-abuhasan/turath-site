// owner 02-12-2026: Mishkat gets the Urdu translation + takhrij (Abu Anas Muhammad Sarwar Gohar, vol 1 + 2 + 3) as a tab; Arabic/English rows untouched
const {chromium}=require('playwright');const fs=require('fs'),vm=require('vm');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
let reg=[];vm.runInNewContext(fs.readFileSync(__dirname+'/../coll/index.js','utf8'),{COLLS:a=>{reg=a}});
const m=reg.find(b=>b.key==='mishkat');
ck(m.count===6057&&m.files.ar&&m.files.en,'arabic rows 5306 + 750 new (Adab/Riqaq), count 6056');
ck(m.langs.includes('ur')&&m.trn&&/سرور گوہر/.test(m.trn.ur),'ur lang + translator name');
let n=0,k=0;for(const [a,b,f] of m.files.ur){let t=fs.readFileSync(__dirname+'/../coll/'+f,'utf8');const rows=JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')')));rows.forEach(r=>{n++;if(r[3]&&r[3].k)k++;if(/[A-Za-z]/.test(r[1]))bad=1})}
ck(n>=6050&&k>=5290,'rows with Urdu '+n+', takhrij '+k);
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:412,height:900}})).newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsDay=String(new Date().toDateString())});
await p.goto('http://localhost:8765/index.html#/s/mishkat/1');await p.waitForTimeout(4500);
const t=await p.evaluate(()=>document.body.innerText);
ck(t.includes('سیدنا عمر بن خطاب رضی اللہ عنہ بیان کرتے ہیں'),'urdu translation shown');ck(/ابو انس محمد سرور گوہر|محمد سرور گوہر/.test(t),'translator name on tab');
await b.close();console.log(bad?'FAIL':'PASS mishkat_urdu_second_translation');process.exit(bad)})();
