const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;const fail=m=>{bad++;console.log('FAIL',m)};
 const p=await b.newPage({viewport:{width:390,height:900}});
 await p.addInitScript(()=>{localStorage.ui='ur'});
 await p.goto('http://localhost:8765/#/s/shadharat?idx');await p.reload();await p.waitForTimeout(3500);
 let t=await p.innerText('body');
 if(!t.includes('صحابہ کرام رضی اللہ عنہم کے مزید اقوال'))fail('head1');
 if(!t.includes('متفرق حکمت آموز واقعات'))fail('head4');
 for(const [n,txt] of [[82,'اے ابنِ آدم'],[83,'فرماتے ہیں'],[84,'فرماتے ہیں'],[85,'']]){
  await p.goto('http://localhost:8765/#/s/shadharat/'+n);await p.waitForTimeout(3000);
  t=await p.innerText('body');
  if(!t.includes(txt))fail('sec '+n+' text');
  if(t.includes('not available'))fail('sec '+n+' missing translation');
  if(/[A-Za-z]{3,}/.test(t.replace(/Quran|Hadith|Seerah/g,'')))console.log('note latin in',n);
 }
 // old rows untouched
 await p.goto('http://localhost:8765/#/s/shadharat/3');await p.waitForTimeout(2500);
 t=await p.innerText('body');if(!t.includes('معاذ بن جبل'))fail('old section');
 await b.close();if(bad)process.exit(1);console.log('ok shadharat guldasta');})();
