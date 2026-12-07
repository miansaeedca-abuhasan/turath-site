// owner 07-12-2026: every book row (prose books like Raheeq too) has a report button; the founder also sees «تصحیح»
const {chromium}=require('playwright');
(async()=>{const br=await chromium.launch(),bad=[];
for(const founder of [false,true]){
 const ctx=await br.newContext(),pg=await ctx.newPage();
 await pg.addInitScript(f=>{try{localStorage.setItem('lang','ur');if(f)localStorage.setItem('tk_founder','1')}catch(e){}},founder);
 await pg.goto('http://localhost:8765/index.html#/s/raheeq/2');await pg.waitForSelector('.bkitem',{timeout:20000});
 const rp=await pg.$$('.bkitem .rowtools .rpt'),fx=await pg.$$('.bkitem .rowtools .rowfix');
 if(rp.length<1)bad.push('no report button (founder='+founder+')');
 if(founder&&fx.length<1)bad.push('no fix button');
 if(!founder&&fx.length)bad.push('fix button shown to public');
 await ctx.close();}
await br.close();console.log(bad.length?'FAIL '+bad.join(' | '):'PASS');process.exit(bad.length?1:0);})();
