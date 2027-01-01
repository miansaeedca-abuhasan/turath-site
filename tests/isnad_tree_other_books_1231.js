const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
 for(const fo of [true,false]){
 const cx=await b.newContext({viewport:{width:420,height:900}});await cx.addInitScript(f=>{if(f)localStorage.setItem('tk_founder','1');localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString());localStorage.setItem('inst_dismiss',Date.now())},fo);
 const p=await cx.newPage();
 for(const k of ['bukhari','muslim']){
  await p.goto('http://localhost:8765/#/s/'+k+'/n/1');await p.waitForTimeout(3500);
  const n=await p.locator('.isntree a.itr-safar').count();
  console.log(k,'founder',fo,'links',n);
  if(fo&&n!==1){bad++;console.log('FAIL');} if(!fo&&n!==0){bad++;console.log('FAIL');}
 }
 await cx.close();}
 await b.close();process.exit(bad?1:0)})()
