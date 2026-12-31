const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad=1};
const raw=require('fs').readFileSync('data/imams_journeys.json','utf8');
ok(!/فلا وفاة له|death is null|left null/.test(raw),'no "no death here / null" wording in data');
(async()=>{const b=await chromium.launch();for(const ui of ['ur','ar','en']){const p=await b.newPage();await p.addInitScript(u=>{localStorage.ui=u;localStorage.tk_founder='1';localStorage.newsDay=new Date().toDateString()},ui);
for(const id of ['al-hakim','bukhari','muhammad-taqi-usmani','muhammad-ibn-hadi-al-madkhali']){await p.goto('http://localhost:8765/#/safar/'+id);await p.waitForSelector('.sfm-svg');await p.waitForTimeout(300);
const t=await p.evaluate(()=>document.querySelector('.sfr').innerText);ok(!/null|undefined/.test(t),ui+' '+id+' no null text')}
await p.close()}await b.close();process.exit(bad)})();
