// owner 15-12-2026: every hadith/book card has «تصحیح» for founder/editor (not public); editor save waits for approval
const {chromium}=require('playwright');
(async()=>{const br=await chromium.launch(),bad=[];
for(const role of ['public','founder']){
 const ctx=await br.newContext(),pg=await ctx.newPage();
 await pg.addInitScript(r=>{try{localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString());if(r==='founder')localStorage.setItem('tk_founder',JSON.stringify({n:'t',r:'editor'}))}catch(e){}},role);
 await pg.route('**/api/owner?a=me',x=>x.fulfill({json:{ok:true,user:'t',role:'editor'}}));
 await pg.route('**/api/owner',x=>x.fulfill({json:{ok:true,pending:true}}));
 await pg.goto('http://localhost:8765/index.html#/s/muwattaansar/1');await pg.waitForSelector('article.card',{timeout:25000});
 await pg.waitForTimeout(800);
 const fx=await pg.$$('article.card .acts .rowfix, article.card .rowfix');
 if(role==='public'&&fx.length)bad.push('fix shown to public');
 if(role==='founder'){ if(fx.length<1)bad.push('no fix button on cards');
  else{await fx[0].click();await pg.waitForSelector('.rpbox textarea',{timeout:5000}).catch(()=>bad.push('no window'));
   const n=await pg.$$eval('.rpbox select option',o=>o.length);if(n<1)bad.push('no language list');}}
 await ctx.close();}
await br.close();console.log(bad.length?'FAIL '+bad.join(' | '):'PASS');process.exit(bad.length?1:0);})();
