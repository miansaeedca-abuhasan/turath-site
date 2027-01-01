const {chromium}=require('playwright');const fs=require('fs');
(async()=>{let bad=0;
// data: verses in the site's style
const t=fs.readdirSync('coll').filter(f=>f.startsWith('hayatussahabaur_ur_')).map(f=>fs.readFileSync('coll/'+f,'utf8')).join('');
const o=(t.match(/﴿/g)||[]).length,c=(t.match(/﴾/g)||[]).length;
if(o<500||o!==c){bad++;console.log('FAIL brackets',o,c)}
if(!/﴾ \[[^\]\n]{2,30}: [۰-۹]+(-[۰-۹]+)?\]/.test(t)){bad++;console.log('FAIL reference style')}
const b=await chromium.launch();
for(const vp of [{width:390,height:800},{width:1100,height:900}]){
const cx=await b.newContext({viewport:vp,serviceWorkers:'block'});await cx.addInitScript(()=>{localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString());localStorage.setItem('inst_dismiss',Date.now())});
const p=await cx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/#/s/hayatussahabaur/1');await p.waitForTimeout(2500);
const ok=await p.evaluate(()=>[...document.querySelectorAll('.qayah')].length);
console.log(vp.width,'verses shown on first page',ok);
await p.goto('http://localhost:8765/#/s/hayatussahabaur?idx');await p.waitForTimeout(1500);
await p.waitForSelector('#csearch',{timeout:15000});await p.fill('#csearch','نماز');await p.waitForSelector('.hitrow',{timeout:30000}).catch(()=>{});await p.waitForTimeout(800);
const n=await p.evaluate(()=>{const h=[...document.querySelectorAll('.hitrow')];return {n:h.length,h:h[0]?h[0].getBoundingClientRect().height:0,w:document.documentElement.scrollWidth}});
console.log(vp.width,JSON.stringify(n));
if(n.n<1){bad++;console.log('FAIL no hit rows')}
if(n.n>0&&(n.h>230||n.w>vp.width+2)){bad++;console.log('FAIL hit row too tall/wide')}
if(errs.length){bad++;console.log(errs)}
await cx.close()}
await b.close();process.exit(bad?1:0)})()
