const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad=1};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:400,height:850}});const er=[];p.on('pageerror',e=>er.push(e.message));await p.addInitScript(()=>{localStorage.ui='ur';localStorage.tk_founder='1';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/#/safar/ibn-rajab');await p.waitForSelector('.sfmap svg');await p.waitForTimeout(2000);
const r=await p.evaluate(async()=>{const o={};for(const k of['kaaba','golden','prophet']){const im=new Image();im.src='safar/'+k+'.webp';await im.decode();o[k]=[im.naturalWidth,im.naturalHeight]}return o});
ok(Math.abs(r.kaaba[0]/r.kaaba[1]-325/420)<.01&&Math.abs(r.golden[0]/r.golden[1]-450/420)<.01&&Math.abs(r.prophet[0]/r.prophet[1]-308/420)<.01,'three landmark pictures have the sizes the map expects');
ok(await p.locator('.sfmap image[href="safar/kaaba.webp"],.sfmap image[href="safar/golden.webp"],.sfmap image[href="safar/prophet.webp"]').count()===3,'Makkah, Bayt al-Maqdis, Madinah show the landmarks');
ok(await p.locator('.sfmap .j-stop.flagstop').count()>0,'other cities keep their flags');
ok(!er.length,'no page errors');await b.close();process.exit(bad)})();
