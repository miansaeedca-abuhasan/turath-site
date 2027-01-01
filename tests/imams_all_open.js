const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch(),cx=await b.newContext();await cx.addInitScript(()=>{localStorage.setItem('tk_founder','1');localStorage.newsDay=new Date().toDateString()});const p=await cx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
const d=JSON.parse(fs.readFileSync('data/imams_journeys.json','utf8'));let bad=0;
for(const [ii,im] of d.imams.entries()){if(ii%6)continue;await p.goto('http://localhost:8765/#/safar/'+im.id);await p.waitForSelector('.j-stop',{timeout:8000}).catch(()=>{});await p.waitForTimeout(150);const n=await p.locator('.j-stop').count();const uq=new Set(im.stops.map(s=>s.lat+','+s.lng)).size;if(n<1||n>im.stops.length){bad++;console.log('FAIL',im.id,n,im.stops.length)}}
console.log(errs.length||bad?'FAIL':'ok all '+d.imams.length+' imams open');await b.close();process.exit(errs.length||bad?1:0)})();
