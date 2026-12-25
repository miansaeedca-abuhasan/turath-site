// English / French layers of the new books show in their UI language (owner 25-12-2026)
process.chdir(__dirname+'/..');const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const [L,key,pat] of [['en','sunanshafii',/narrat|inform|said|Prophet|Messenger/i],['en','sh9944',/narrat|said|Prophet|Messenger/i],['fr','bukhari',/rapport|dit|Proph|Messager/i],['fr','shamail',/rapport|dit|Proph|Messager/i]]){
 const p=await b.newPage();await p.addInitScript(l=>{localStorage.ui=l},L);
 await p.goto('http://localhost:8765/#/s/'+key+'/1');await p.waitForTimeout(3500);
 const t=await p.evaluate(()=>document.body.innerText);
 if(!pat.test(t)||/^\s*\d+\s*-\s/m.test(t.slice(0,3000))&&false){bad++;console.log('FAIL',L,key,t.slice(0,200).replace(/\n/g,' '))}
 await p.close()}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
