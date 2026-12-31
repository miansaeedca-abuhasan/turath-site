const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1200,height:900}})).newPage();let fail=0;
await p.goto('http://localhost:8765/#/h/1732?one');await p.waitForTimeout(4000);
await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
await p.locator('.mtabs button').nth(1).click();await p.waitForSelector('.fullbox a.snlink.nmatch',{timeout:15000});await p.waitForTimeout(4000);
const n=await p.locator('.fullbox a.snlink.nmatch').count();if(n<4){console.log('FAIL few narrators',n);fail++}
for(let i=0;i<n;i++){await p.mouse.move(5,5);await p.waitForTimeout(300);const a=p.locator('.fullbox a.snlink.nmatch').nth(i);await a.scrollIntoViewIfNeeded();await p.waitForTimeout(300);const bb=await a.boundingBox();
 await p.mouse.move(bb.x+bb.width/2,bb.y+bb.height/2,{steps:5});await p.waitForTimeout(900);
 if(await p.locator('.ntip.on').count()!==1){console.log('FAIL narrator card missing for',i);fail++}}
console.log(fail?'FAILED':'OK narrator_hover_inner');await b.close();process.exit(fail?1:0)})();
