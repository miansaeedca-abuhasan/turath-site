const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let fail=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);fail++}else console.log('ok',m)};
for(const vp of [{width:400,height:800},{width:1280,height:900}]){
 const cx=await b.newContext({viewport:vp,serviceWorkers:'block'});await cx.addInitScript(()=>{localStorage.setItem('tk_founder','1');localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString())});
 const p=await cx.newPage();
 await p.goto('http://localhost:8765/#/safar/abu-hudhayfa-ibn-utba');await p.waitForSelector('.sfm-svg',{timeout:15000});await p.waitForTimeout(800);
 const r=await p.evaluate(()=>{const h=document.querySelector('.sfmap').innerHTML;return {palm:/#2e7d4f/.test(h),mt:/#c8a15e/.test(h),wave:/opacity="\.10"/.test(h),compass:/rgba\(253,246,223,\.88\)/.test(h),pr:document.querySelector('circle.pin').getBoundingClientRect().width,borders:document.querySelectorAll('.map-border').length,ctry:document.querySelectorAll('.map-country').length,lm:document.querySelectorAll('.j-stop image').length}});
 ok(!r.palm&&!r.mt&&!r.wave&&!r.compass,'no decorations '+vp.width);ok(r.pr>=16&&r.pr<=26,'number circles 16-26px on screen ('+r.pr+')');ok(r.borders>5,'borders');ok(r.ctry>0,'country names');ok(r.lm>=2,'3D landmarks kept');
 await cx.close();}
const d=require('../data/imams_journeys.json').imams;ok(d.length===2662,'2662');
const bd=d.find(x=>x.id==='abu-hudhayfa-ibn-utba').stops.find(s=>/Badr/.test(s.city.en));ok(bd.lat>23&&bd.lat<24.5&&bd.lng>38&&bd.lng<39.5,'Badr coords in Hijaz');
await b.close();process.exit(fail?1:0)})()
