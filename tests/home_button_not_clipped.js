// owner 02-12-2026: the raised round home button on the bottom bar must not be clipped (phone + website)
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch();
for(const [w,h] of [[420,900],[1280,800]]){
const p=await(await b.newContext({viewport:{width:w,height:h}})).newPage();
await p.addInitScript(()=>{try{localStorage.newsSeen='20261201b';localStorage.newsDay=new Date().toDateString();localStorage.ui='ur';localStorage.lang='ur'}catch(e){}});
await p.goto('http://localhost:8765/index.html#/hb');await p.waitForSelector('.bnav a.navhome',{timeout:20000});await p.waitForTimeout(1200);
const r=await p.evaluate(()=>{const a=document.querySelector('.bnav a.navhome'),n=a.querySelector('.nico'),cs=getComputedStyle(a);
let e=a,clip=[];while(e&&e!==document.body){const c=getComputedStyle(e);if(c.overflow!=='visible'||c.overflowY!=='visible')clip.push((e.className||e.tagName)+':'+c.overflowY);if(e.classList&&e.classList.contains('bnav'))break;e=e.parentElement}
return {clip,top:n.getBoundingClientRect().top,navtop:document.querySelector('.bnav').getBoundingClientRect().top}});
ck(r.clip.length===0,w+' overflow clipping on '+r.clip);
await p.screenshot({path:'/tmp/claude-0/-home-claude/c78c1915-dfa8-5395-875d-805b90bb4e15/scratchpad/home_'+w+'.png',clip:{x:0,y:h-120,width:w,height:120}});
}
console.log(bad?'FAIL':'PASS home_button_not_clipped');await b.close();process.exit(bad)})();
