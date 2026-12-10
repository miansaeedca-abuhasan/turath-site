const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage();
await p.goto('http://localhost:8765/#/s/siyar/103');await p.waitForSelector('.sbio-body',{timeout:20000});
const r=await p.evaluate(()=>{const d=document.createElement('span');d.className='arq';document.querySelector('.sbio-body').append(d);return getComputedStyle(d).color});
if(r==='rgb(0, 0, 0)'||!r)throw new Error('arq colour '+r);console.log('ARQCOLOUR OK',r);await b.close()})().catch(e=>{console.error(e);process.exit(1)});
