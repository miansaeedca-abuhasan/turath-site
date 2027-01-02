// Isnad tree: narrator boxes are small (owner 02-01-2027)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:900}});let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.tk_founder='1';localStorage.newsDay=new Date().toDateString()});
await p.goto('http://localhost:8765/#/h/1116');await p.waitForTimeout(3500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
await p.click('.isntree .lbtn');await p.waitForTimeout(7000);
const r=await p.evaluate(()=>{const c=document.querySelector('.itr-cap'),n=c.querySelector('.itr-name');return{h:c.getBoundingClientRect().height,w:c.getBoundingClientRect().width,f:parseFloat(getComputedStyle(n).fontSize)}});
ok(r.h<62,'box height '+r.h);ok(r.f<=15,'name font '+r.f);ok(r.w<520,'box width '+r.w);
console.log(bad?'FAILED':'PASS');await b.close();process.exit(bad?1:0)})();
