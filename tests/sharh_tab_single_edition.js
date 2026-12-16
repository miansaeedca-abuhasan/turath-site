const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:430,height:1100}});await c.addInitScript(()=>{localStorage.ui='ur';localStorage.splT=Date.now()});const p=await c.newPage();
await p.goto('http://localhost:8765/#/s/musnadabuhurairaur/5');await p.waitForTimeout(6000);
const ok=await p.evaluate(()=>{const t=document.querySelector('button.ftab.e');if(!t)return 'no tab';t.click();return document.body.innerText.includes('جھوٹ بولنا بہت بڑا اخلاقی')&&document.body.innerText.includes('حواشی')?'ok':'no text'});
await b.close();if(ok!=='ok'){console.log('FAIL',ok);process.exit(1)}console.log('OK sharh tab')})()
