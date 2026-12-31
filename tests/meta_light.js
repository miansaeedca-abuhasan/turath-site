// startup must stay light: data/meta.js small, the 2.8 MB references file (data/refs.js) not fetched on the home page
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
ok(fs.statSync('data/meta.js').size<400000,'meta.js under 400 KB ('+fs.statSync('data/meta.js').size+')');
const cx=await b.newContext();await cx.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=new Date().toDateString()});
const p=await cx.newPage();const urls=[];p.on('request',r=>urls.push(r.url()));const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/');await p.waitForTimeout(3500);
ok(!urls.some(u=>/data\/refs\.js/.test(u)),'home does not fetch refs.js');
ok(await p.evaluate(()=>new Promise(r=>{window.needRefs().then(()=>r(!!window.TURATH_REFS&&Object.keys(window.TURATH_REFS).length>10000))})),'needRefs loads the references on demand');
ok(errs.length===0,'no page errors '+errs.join(';'));
await b.close();process.exit(bad?1:0)})();
