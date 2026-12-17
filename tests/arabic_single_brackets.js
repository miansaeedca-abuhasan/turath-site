// owner 15-12-2026: Arabic inside Urdu text has ONE « » – no (…) or «« »» or (« ») around it
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString());});
await p.goto('http://localhost:8765/#/s/seerah/1');await p.waitForTimeout(3000);
const T=['آپ کا یہ فرمان کہ ( فِی «جَذْرِ قُلُوبِ الرِّجَالِ») جذر','فرمان کہ(اَلْمَجَل) یہ باب','فرمان کہ ( «فِي جَذْرِ قُلُوبِ الرِّجَالِ» ) جذر سے مراد','فرمان کہ (( فِي جَذْرِ قُلُوبِ الرِّجَالِ )) جذر','کہ (فِي جَذْرِ قُلُوبِ الرِّجَالِ) جذر','کہ «« فِي جَذْرِ قُلُوبِ الرِّجَالِ »» جذر','(حدیث کے راوی علی بن محمد) نے کہا'];
const r=await p.evaluate(T=>T.map(x=>window.paraEl(x,'ur').textContent),T);console.log(r.join('\n'));
let bad=0;r.slice(0,6).forEach(x=>{if(/[()]/.test(x)||(x.match(/«/g)||[]).length!==1||(x.match(/»/g)||[]).length!==1)bad++;});
if(/کہاَل/.test(r[1])||!/کہ «?\u2060?اَلْمَجَل/.test(r[1]))bad++;
if(!/\(حدیث کے راوی علی بن محمد\)/.test(r[6]))bad++;
console.log(bad?'FAIL':'OK');await b.close();process.exit(bad?1:0)})();
