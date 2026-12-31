// 31-12-2026: every number in the isnad-tree notes is a link that opens that hadith
const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1100,height:900},serviceWorkers:'block'})).newPage();
await p.addInitScript(()=>{localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('tk_founder','1');localStorage.setItem('newsDay',new Date().toDateString())});
await p.goto('http://localhost:8765/#/h/1116?one');await p.waitForTimeout(7000);
await p.evaluate(()=>{const e=[...document.querySelectorAll('button,a,span,div')].find(x=>x.children.length==0&&/شجرہ دکھائیں/.test(x.textContent));e&&e.click()});await p.waitForTimeout(9000);
const n=await p.$$eval('p.note a.rlink',a=>a.map(x=>x.textContent));ok(n.length>=8,'links '+n.length);
for(const i of [0,6,7]){await p.locator('p.note a.rlink').nth(i).click();await p.waitForTimeout(2500);
 ok(await p.evaluate(()=>/[\u064b-\u0652]/.test((document.querySelector('.refbox:not([hidden])')||{innerText:''}).innerText)),'opens hadith '+i);}
await b.close();console.log(bad?'FAILED':'ok isnad_tree_note_links');process.exit(bad?1:0)})();
