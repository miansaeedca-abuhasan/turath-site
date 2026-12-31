const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let fail=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);fail++}else console.log('ok',m)};
 const errs=[];
 // public reader: no tree box
 let p=await (await b.newContext()).newPage();p.on('pageerror',e=>errs.push(e.message));
 await p.goto("http://localhost:8765/#/h/1732?one");await p.waitForTimeout(4000);
 ok(await p.locator('.isntree').count()===0,'public: no tree box');
 // founder
 const cx=await b.newContext();await cx.addInitScript(()=>{try{localStorage.setItem('tk_founder','1')}catch(e){}});
 p=await cx.newPage();p.on('pageerror',e=>errs.push(e.message));
 await p.goto("http://localhost:8765/#/h/1732?one");await p.waitForSelector('.isntree',{timeout:15000});
 ok(true,'founder: tree box present');
 await p.locator('.isntree button.btn').first().click();
 await p.waitForSelector('.itr-n',{timeout:20000});
 const n=await p.locator('.itr-n').count(),lf=await p.locator('.itr-leaf').count();
 console.log('nodes',n,'leaves',lf);
 ok(n>0&&lf>0,'tree has narrators and book leaves');ok(/جرير/.test(await p.locator('.itr-n').first().innerText()),'root is the Companion (Jarir b. Abdullah), not the book shaykh');
 ok((await p.locator('.itr-rev').innerText()).length>0,'review mark');
 await p.locator('.itr-modes .trbtn').nth(1).click();ok(await p.locator('.itr-simple').count()===0,'detailed mode');
 await p.locator('.itr-leaf').first().click();await p.waitForTimeout(1500);
 ok(await p.locator('.isntree .refbox:not([hidden])').count()===1,'leaf opens source');
 ok(errs.length===0,'no page errors '+errs.slice(0,2).join('|'));
 await b.close();process.exit(fail?1:0)})();
