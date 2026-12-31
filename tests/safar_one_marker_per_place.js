const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad=1};
(async()=>{const b=await chromium.launch();for(const [w,h] of [[400,850],[1300,900]]){const p=await b.newPage({viewport:{width:w,height:h}});const er=[];p.on('pageerror',e=>er.push(e.message));await p.addInitScript(()=>{localStorage.ui='en';localStorage.tk_founder='1';localStorage.newsDay=new Date().toDateString()});
for(const id of ['abd-allah-ibn-umar','ikrima-mawla-ibn-abbas','bukhari']){await p.goto('http://localhost:8765/#/safar/'+id);await p.waitForSelector('.sfm-svg');await p.waitForTimeout(800);
const names=await p.$$eval('.sfmap .j-stop .city',a=>a.map(x=>x.textContent.replace(/\s*\(.*?\)/g,'').trim()));ok(new Set(names).size===names.length,w+' '+id+': no city appears twice');
const im=await p.$$eval('.sfmap .j-stop.lmk image',a=>a.map(x=>x.getAttribute('href')));ok(new Set(im).size===im.length,w+' '+id+': each landmark once');
ok(await p.locator('.sfmap .mosque path').count()===0,w+' '+id+': old drawn mosque icons gone');}
ok(!er.length,w+' no page errors');await p.close()}await b.close();process.exit(bad)})();
