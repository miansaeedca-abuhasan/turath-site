const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const cx=await b.newContext({viewport:{width:400,height:850},serviceWorkers:'block'});await cx.addInitScript(()=>{localStorage.setItem('tk_founder','1');localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString())});
const p=await cx.newPage();let bad=0;
for(const id of ['ahmad-ibn-hanbal','muhammad-abdullah-al-azami','abu-hudhayfa-ibn-utba','ibn-al-imad-al-hanbali']){await p.goto('http://localhost:8765/#/safar/'+id);await p.waitForSelector('.sfm-svg',{timeout:20000});await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const h=document.querySelector(".sfmap");return {sw:h.scrollWidth,cw:h.clientWidth,ov:getComputedStyle(h).overflowX,doc:document.documentElement.scrollWidth}});
if(r.doc>402||(r.sw>r.cw+2&&r.ov!=="auto")){bad++;console.log('FAIL phone map wider than screen',id,JSON.stringify(r));}else console.log('ok fits phone width',id);}
await b.close();process.exit(bad?1:0)})()
