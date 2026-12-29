const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/index.html#/mqd');await p.waitForSelector('article.mdk-tk .mdk-body',{timeout:20000});
const r=await p.evaluate(()=>({h:document.querySelectorAll('.mdk-tk h3.mdk-h').length,toc:document.querySelectorAll('.mdk-tk .mdk-toc a').length,fn:document.querySelectorAll('.mdk-tk .pfnbox').length,marks:document.querySelectorAll('.mdk-tk p:not(.pfn) sup.fnm').length,notes:document.querySelectorAll('.mdk-tk .pfn sup.fnm').length,t:document.querySelector('.mdk-tk').innerText}));
const bad=[];if(r.h<20)bad.push('headings '+r.h);if(r.toc<20)bad.push('toc');if(r.marks!==38||r.notes!==38)bad.push('marks '+r.marks+'/'+r.notes);
if(/[ﷺﷻؓؒ]/.test(r.t))bad.push('symbols');if(!/صلى الله عليه وسلم/.test(r.t))bad.push('durood');if(/\{\{|\uE000/.test(r.t))bad.push('raw marks');
await p.goto('http://localhost:8765/index.html#/');
if(errs.length)bad.push('errors '+errs[0]);
if(bad.length){console.log('FAIL',bad.join('; '));process.exit(1)}console.log('OK');await b.close();})();
