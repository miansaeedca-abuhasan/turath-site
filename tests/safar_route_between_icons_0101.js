const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
for(const vp of [{width:400,height:860},{width:1100,height:900}])for(const id of ['suhayl-ibn-amr','nawfal-ibn-al-harith','hatib-ibn-abi-balta']){
const cx=await b.newContext({viewport:vp,serviceWorkers:'block'});await cx.addInitScript(()=>{localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('tk_founder','1');localStorage.setItem('newsDay',new Date().toDateString());localStorage.setItem('inst_dismiss',Date.now()+1e9)});const p=await cx.newPage();
await p.goto('http://localhost:8765/#/safar/'+id);await p.waitForSelector('.sfm-svg',{timeout:20000});await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const segs=[...document.querySelectorAll('.j-seg')].map(s=>s.getTotalLength());return {n:segs.length,min:Math.min(...segs),tiny:segs.filter(x=>x<12).length}});
console.log(vp.width,id,JSON.stringify(r));
if(r.n&&r.tiny>0){bad++;console.log('FAIL route piece shorter than 12px: the line cannot be seen moving')}
await cx.close()}
await b.close();process.exit(bad?1:0)})()
