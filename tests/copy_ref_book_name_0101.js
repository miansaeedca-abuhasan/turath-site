const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
const cx=await b.newContext({viewport:{width:400,height:800},serviceWorkers:'block',permissions:['clipboard-read','clipboard-write']});await cx.addInitScript(()=>{localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString());localStorage.setItem('inst_dismiss',Date.now())});
const p=await cx.newPage();await p.goto('http://localhost:8765/#/s/hayatussahabaur/n/614');await p.waitForTimeout(3500);
await p.evaluate(()=>{document.querySelectorAll('#ipop').forEach(x=>x.remove());const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,c=0,t=null;while(n=w.nextNode()){if(n.data.length>120&&n.parentElement.offsetParent){c++;if(c==2){t=n;break}}}const r=document.createRange();r.setStart(t,10);r.setEnd(t,100);const s=getSelection();s.removeAllRanges();s.addRange(r);});
await p.waitForTimeout(700);const btns=await p.$$('.selbar .sb-b');await btns[1].click();await p.waitForTimeout(500);
const t=await p.evaluate(()=>navigator.clipboard.readText());
if(/الجامع الكامل/.test(t)||!/حیاۃ الصحابہ/.test(t)||t.split('\n')[0].length>120){bad++;console.log('FAIL',JSON.stringify(t))}else console.log('ok copy names the open book');
await b.close();process.exit(bad?1:0)})()
