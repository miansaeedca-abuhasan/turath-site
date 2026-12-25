const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;const fail=m=>{bad++;console.log('FAIL',m)};
 const cfg={gu:{intro:'અલ્લાહ તઆલા ને ફ઼રમાયા',disc:'હદીસ પર ચર્ચા',bar:'તલ્ખીસ',pm:'નમાઝ'},hi:{intro:'अल्लाह तआला ने फ़रमाया',disc:'चर्चा',bar:'तलख़ीस',pm:'नमाज़'}};
 for(const ui of ['gu','hi']){
  const p=await b.newPage({viewport:{width:390,height:900}});const er=[];p.on('pageerror',e=>er.push(e.message));
  await p.addInitScript(u=>{localStorage.ui=u;localStorage.book='jami_'+u},ui);
  await p.goto('http://localhost:8765/#/c/1/8');await p.reload();await p.waitForTimeout(4500);
  let t=await p.innerText('body');
  if(!t.includes(cfg[ui].intro))fail(ui+' chapter intro translation');
  if(t.includes('Get ready for the prayer'))fail(ui+' prayer message english');
  await p.goto('http://localhost:8765/#/c/1');await p.reload();await p.waitForTimeout(3500);
  t=await p.innerText('body');if(!t.includes(cfg[ui].bar))fail(ui+' bar title not native');
  await p.goto('http://localhost:8765/#/h/3');await p.waitForTimeout(3500);
  t=await p.innerText('body');if(/Nearby hadiths/.test(t))fail(ui+' nearby english');
  if(!t.includes(cfg[ui].disc)&&ui==='gu')fail(ui+' discussion label');
  if(!t.includes(ui==='gu'?'અબૂ હુરૈરહ':'अबू हुरैरह'))fail(ui+' discussion text');
  if(er.length)fail(ui+' errors '+er[0]);
  await p.close();}
 await b.close();if(bad)process.exit(1);console.log('ok talkhis hi gu complete');})();
