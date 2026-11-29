// owner 29-11-2026: the founder can delete a book of «متفرق pdf کتب»; numbering updates by itself and its news line disappears; old links keep their ids
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{const b=await chromium.launch();
const mk=async founder=>{const ctx=await b.newContext({viewport:{width:420,height:900}});const p=await ctx.newPage();
 await p.addInitScript(f=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.newsSeen='20261129a';localStorage.newsDay=new Date().toDateString();if(f)localStorage.tk_founder=JSON.stringify({n:'x'});},founder);
 let saved=null,del=[];
 await p.route('**/api/owner?a=pub*',r=>r.fulfill({contentType:'application/json',body:JSON.stringify({misc_del:del})}));
 await p.route('**/api/owner?a=save',r=>{saved=JSON.parse(r.request().postData());del=saved.v;r.fulfill({contentType:'application/json',body:'{"ok":true}'})});
 return {p,get saved(){return saved}};};
// public reader: no delete buttons
let X=await mk(false);await X.p.goto('http://localhost:8765/index.html#/sec/misc');await X.p.waitForSelector('.mrow');
ck(await X.p.$$eval('.mdel',a=>a.length)===0,'public: no delete button');ck(await X.p.$$eval('.mrow',a=>a.length)===48,'public: 48 books');
// founder
X=await mk(true);const p=X.p;await p.goto('http://localhost:8765/index.html#/sec/misc');await p.waitForSelector('.mrow .mdel');
ck(await p.$$eval('.mdel',a=>a.length)===48,'founder: delete button on every book');
const name3=await p.$eval('.mrow:nth-child(4) .ct',x=>x.textContent);   // 3rd book (bar is first child)
await p.click('.mrow:nth-child(4) .mdel');ck(/پکا/.test(await p.$eval('.mrow:nth-child(4) .mdel',x=>x.textContent)),'first tap asks to confirm');
await p.click('.mrow:nth-child(4) .mdel');await p.waitForTimeout(800);
ck(JSON.stringify(X.saved&&X.saved.v)==='[2]'&&X.saved.k==='misc_del','saved misc_del=[2]');
ck(await p.$$eval('.mrow',a=>a.length)===47,'47 books left');
ck(await p.$$eval('.mrow .snum',a=>a.map(x=>x.textContent).join(','))===Array.from({length:47},(_,i)=>i+1).join(','),'numbers run 1..47 again');
ck(!(await p.$$eval('.mrow .ct',a=>a.map(x=>x.textContent))).includes(name3),'deleted name is gone');
ck(await p.$$eval('.mrow a',a=>a.map(x=>x.getAttribute('href')).includes('#/pdf/3')&&!a.map(x=>x.getAttribute('href')).includes('#/pdf/2')),'other books keep their ids');
// news line removed
const nl=await p.evaluate(async()=>{await OWNER.load();OWNER.applyNews();const c=NEWS.find(n=>n.id==='20261129a');return [c.l.includes('#/pdf/2'),c.l.length,c.i.ur.length]});
ck(nl[0]===false&&nl[1]===nl[2],'news: line and link of the deleted book are gone ('+nl+')');
await p.goto('http://localhost:8765/index.html#/pdf/2');await p.waitForTimeout(1500);ck(/#\/sec\/misc/.test(await p.evaluate(()=>location.hash)),'old link of a deleted book goes back to the folder');
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad)})();
