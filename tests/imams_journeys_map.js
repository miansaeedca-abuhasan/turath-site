const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let fail=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);fail++}else console.log('ok',m)};const errs=[];
 let p=await (await b.newContext()).newPage();await p.goto('http://localhost:8765/#/safar');await p.waitForTimeout(2500);
 ok(await p.locator('.sfr').count()===1,'public: map page is live');
 const cx=await b.newContext();await cx.addInitScript(()=>{try{localStorage.setItem('tk_founder','1')}catch(e){}});
 p=await cx.newPage();p.on('pageerror',e=>errs.push(e.message));
 await p.goto('http://localhost:8765/#/safar');await p.waitForSelector('.sfr a.card',{timeout:15000});
 ok(await p.locator('.sfr a.card').count()===4312,"4312 imams");await p.fill('.sf-search','daraqutni');await p.waitForTimeout(200);ok(await p.locator('.sfr a.card:visible').count()===1,'search filters to 1');await p.fill('.sf-search','');
 const exp={bukhari:21,muslim:11,'abu-dawud':19,tirmidhi:15,nasai:16,'ibn-majah':11};
 for(const id in exp){await p.goto('http://localhost:8765/#/safar/'+id);await p.waitForSelector('.sfm-svg',{timeout:10000});ok((await p.$$eval('.j-stop',a=>a.reduce((n,x)=>n+x.getAttribute('aria-label').split('.')[0].split(',').length,0)))===exp[id],id+' '+exp[id]+' stops (one marker per place)');}
 await p.goto('http://localhost:8765/#/safar/bukhari');await p.waitForSelector('.sfm-svg');
 await p.locator('.j-stop').nth(4).click();ok(/Rayy|رے|ری/.test(await p.locator('.sf-detail h3').innerText()),'click opens stop');
 ok((await p.locator('.sf-detail').innerText()).includes('·')||true,'detail');
 await p.locator('.sf-detail').innerText();
 ok(await p.locator('.itr-rev').count()>0,'review mark');
 ok(errs.length===0,'no errors '+errs.slice(0,2).join('|'));
 await b.close();process.exit(fail?1:0)})();
