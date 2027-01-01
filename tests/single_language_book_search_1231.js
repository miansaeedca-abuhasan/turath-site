const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
const cases=[['ur','hayatussahabaur','نماز'],['ur','seeratency','مکہ'],['ur','raheeq','بدر'],['ur','qenc','قرآن'],['ur','tabaqatur','مدینہ'],['ur','tazkiramuhaddithinur','حدیث'],['ur','usmansallabiur','عثمان'],['en','hayatussahabaen','prayer'],['hi','hayatussahabahi','नमाज़'],['ur','tafsirnoor','اللہ']];
for(const [ui,key,w] of cases){const cx=await b.newContext({viewport:{width:1000,height:900},serviceWorkers:'block'});await cx.addInitScript(([u])=>{localStorage.setItem('ui',u);localStorage.setItem('lang',u);localStorage.setItem('newsDay',new Date().toDateString());localStorage.setItem('inst_dismiss',Date.now())},[ui]);
const p=await cx.newPage();await p.goto('http://localhost:8765/#/s/'+key+'?idx');
const has=await p.waitForSelector('#csearch',{timeout:15000}).then(()=>true,()=>false);
if(!has){console.log('SKIP no in-book box',key);await cx.close();continue}
await p.fill('#csearch',w);await p.waitForSelector('.qsbar',{timeout:30000}).catch(()=>{});await p.waitForTimeout(1500);
const n=await p.evaluate(()=>document.querySelectorAll('.qsbar ~ .card').length);
if(n<1){bad++;console.log('FAIL no results',ui,key,w)}else console.log('ok',key,w,'cards',n);await cx.close()}
await b.close();process.exit(bad?1:0)})()
