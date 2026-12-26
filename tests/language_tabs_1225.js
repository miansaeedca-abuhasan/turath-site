const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=[];
await p.goto('http://localhost:8765/');
const go=async(u,k)=>{await p.evaluate(u=>{localStorage.clear();localStorage.setItem('lang',u);localStorage.setItem('ui',u);localStorage.setItem('newsSeen','x')},u);await p.goto('http://localhost:8765/#/s/'+k+'/1');await p.reload();await p.reload();await p.waitForTimeout(3500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(e=>e.click()))};
// 1 adab (Urdu UI): two Urdu translators, then ONE tab per other language named by the language
await go('ur','adab');
const t=await p.evaluate(()=>[...document.querySelector('.trwrap').querySelectorAll(':scope > .trrow > .trtabs > .trbtn')].map(x=>x.lang+':'+x.textContent));
if(t.filter(x=>x.startsWith('ur:')).length!==2)bad.push('adab ur needs 2 Urdu tabs '+t);
for(const l of ['en','hi','bn','fr','rur','ta','id','tr','de','bs'])if(t.filter(x=>x.startsWith(l+':')).length!==1)bad.push('adab one tab for '+l+' '+t);
if(t.some(x=>/الادب المفرد|منیب|ارشد/.test(x)&&!x.startsWith('ur:')))bad.push('wrong label '+t);
await p.locator('.trbtn[lang="hi"]').first().click();await p.waitForTimeout(500);
const hi=await p.evaluate(()=>{const w=document.querySelector('.trwrap');return [...w.querySelectorAll('.trpanel')].find(x=>!x.hidden).innerText.slice(0,40)});
if(!/[\u0900-\u097F]/.test(hi))bad.push('hindi tab shows '+hi);
// 2 mishkat: publisher tabs stay, languages chips added
await go('ur','mishkat');
if(await p.locator('.lchips .chip[lang],.lchips .chip').count()<2)bad.push('mishkat no language chips');
const en=p.locator('.lchips button.chip',{hasText:'انگریزی'}).first();
if(await en.count()){await en.click();await p.waitForTimeout(3500);if(await p.locator('.xtr[lang="en"]').count()<1)bad.push('mishkat english not shown');}else bad.push('mishkat no english chip');
// 3 one book, two references in one bracket
await go('ur','adab');
const tk=await p.evaluate(()=>document.querySelector('.ptakh').innerText);
if(!/بخاری\(527، 5970\)/.test(tk)&&!/بخاری\(527،5970\)/.test(tk))bad.push('takhrij not merged: '+tk);
if(/(بخاری\([^)]*\)[^)]*بخاری\()/.test(tk))bad.push('same book twice: '+tk);
console.log(bad.length?'FAIL '+bad.join('\n'):'ok language tabs');await b.close();process.exit(bad.length?1:0)})()
