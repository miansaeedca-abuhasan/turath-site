// owner 16-12-2026: «ومسلم (2891، 23)» – two numbers of one book in a takhrij bracket are separated by a comma, never a colon
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:412,height:900}})).newPage();
await p.addInitScript(()=>{localStorage.ui='ur';localStorage.lang='ur';localStorage.book='jamik';localStorage.newsDay=String(new Date().toDateString())});
await p.goto('http://localhost:8765/index.html#/h/15746?one');await p.waitForTimeout(7000);
const s=(await p.evaluate(()=>document.body.innerText)).split('\n').filter(l=>/2891/.test(l)).slice(0,1).join('|');
ck(/2891/.test(s),'takhrij of 15746 is shown: '+s.slice(0,80));
ck(!/\d\s*:\s*\d/.test(s),'no digit:digit in takhrij');
console.log(s);ck(/2891\s*،\s*23/.test(s),'«2891، 23» written with a comma');
await b.close();console.log(bad?'FAIL':'PASS takhrij_colon_numbers');process.exit(bad)})();
