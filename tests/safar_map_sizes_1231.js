const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let fail=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);fail++}else console.log('ok',m)};
for(const vp of [{width:400,height:800},{width:1280,height:900}]){
 const cx=await b.newContext({viewport:vp,serviceWorkers:'block'});await cx.addInitScript(()=>{localStorage.setItem('tk_founder','1');localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString())});
 const p=await cx.newPage();const sizes=[];
 for(const id of ['abu-hudhayfa-ibn-utba','bukhari','al-hasan-al-basri','malik']){
  await p.goto('http://localhost:8765/#/safar/'+id);await p.waitForSelector('.sfm-svg',{timeout:15000});await p.waitForTimeout(500);
  sizes.push(await p.evaluate(()=>{const s=document.querySelector('.sfm-svg'),sc=s.getBoundingClientRect().width/s.viewBox.baseVal.width,t=document.querySelector('text.city'),pn=document.querySelector('circle.pin');return {f:parseFloat(t.style.fontSize)*sc,pin:pn.getBoundingClientRect().width,nm:parseFloat(document.querySelector('text.num').style.fontSize)*sc};}));}
 const f=sizes.map(x=>x.f),pn=sizes.map(x=>x.pin);
 ok(Math.max(...f)-Math.min(...f)<1.2,'city name size equal in all maps '+vp.width+' '+f.map(x=>x.toFixed(1)));
 ok(Math.max(...pn)-Math.min(...pn)<2&&pn[0]>=18,'number circle equal '+pn.map(x=>x.toFixed(1)));
 ok(sizes.every(x=>x.nm>=10&&x.f>=12&&x.f<=18),'readable medium sizes');
 await cx.close();}
await b.close();process.exit(fail?1:0)})()
