const {chromium}=require('playwright');let bad=0;const ok=(c,m)=>{console.log((c?'ok ':'FAIL ')+m);if(!c)bad++};
(async()=>{const b=await chromium.launch();const cx=await b.newContext({viewport:{width:900,height:900}});await cx.addInitScript(()=>{localStorage.setItem('tk_founder','1');localStorage.ui='ur';localStorage.newsDay=new Date().toDateString()});
const p=await cx.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8765/#/h/1732?one');await p.waitForTimeout(3500);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
const lk=await p.evaluate(()=>[...document.querySelectorAll('a.itr-safar')].map(a=>a.textContent));
ok(lk.some(t=>t==='سلف صالحین، ائمہ و محدثین کے اسفار کا نقشہ'),'link title renamed');
// refs found in the detailed study (any hadith that has some)
const cnt=await p.evaluate(async()=>{let tot=0,ex=0;for(const n of [1732,1,2,3,10,50,100,500]){try{const r=await window.drRefs(n);tot+=r.length;if(r.length)ex++;}catch(e){}}return {tot,ex};});
ok(cnt.tot>0,'refs are read out of the detailed study ('+cnt.tot+')');
await p.locator('.isntree button.btn').first().click();await p.waitForSelector('.itr-n',{timeout:20000});await p.waitForTimeout(2500);
const f=await p.evaluate(()=>({n:getComputedStyle(document.querySelector('.itr-name')).fontFamily,r:(document.querySelector('.itr-rk')||{}).lang,rf:document.querySelector('.itr-rk')?getComputedStyle(document.querySelector('.itr-rk')).fontFamily:''}));
ok(/Amiri/.test(f.n),'narrator names in the Arabic font');ok(f.r==='ar'&&/Amiri/.test(f.rf),'rank words in the Arabic font');
await p.goto('http://localhost:8765/#/safar');await p.waitForTimeout(3000);
const t=await p.evaluate(()=>document.title+'|'+(document.querySelector('#t1')||{}).textContent);ok(/سلف صالحین، ائمہ و محدثین کے اسفار کا نقشہ/.test(t),'map page title');
ok(await p.evaluate(()=>SAFAR_STEP_MS>=5000),'map steps are slow');
ok(!er.length,'no page errors '+er.join(';'));await b.close();process.exit(bad?1:0)})();
