// 31-12-2026: in the isnad tree notes one book = one bracket with all numbers; Urdu name of the twin when the UI is Urdu
const fs=require('fs');const h=fs.readFileSync('index.html','utf8');let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
ok(/const grp = l =>/.test(h)&&/T\.nodata \+ ' ' \+ grp\(nd\)/.test(h)&&/T\.nobook \+ ' ' \+ grp\(nb\)/.test(h),'grouped lists');
ok(/const uiNm = r =>/.test(h)&&/nmx = uiNm\(c\)/.test(h),'Urdu twin name');
(async()=>{const {chromium}=require('playwright');const b=await chromium.launch();const c=await b.newContext({viewport:{width:1100,height:900},serviceWorkers:'block'});const p=await c.newPage();
await p.addInitScript(()=>{localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('tk_founder','1');localStorage.setItem('newsDay',new Date().toDateString())});
await p.goto('http://localhost:8765/#/h/1116?one');await p.waitForTimeout(7000);
await p.evaluate(()=>{const e=[...document.querySelectorAll('button,a,span,div')].find(x=>x.children.length==0&&/شجرہ دکھائیں/.test(x.textContent));e&&e.click()});await p.waitForTimeout(9000);
const t=await p.evaluate(()=>document.body.innerText);
ok(/\(569، 570\)/.test(t),'569، 570 together');ok(!/569،\s*جامع/.test(t),'no repeated book name');ok(/خلق افعال العباد \(اردو ترجمہ\)/.test(t)&&!/للبخاري 92/.test(t),'Urdu name');
await b.close();console.log(bad?'FAILED':'ok isnad_tree_note_grouped');process.exit(bad?1:0)})();
