const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
 const want={gu:'કિતાબુલ વહી',hi:'किताबुल वही',bn:'ওহীর কিতাব'};
 for(const ui of ['gu','hi','bn']){
  const p=await b.newPage({viewport:{width:390,height:900}});
  await p.addInitScript(u=>{localStorage.ui=u;localStorage.book='jami'},ui);
  await p.goto('http://localhost:8765/#/');await p.reload();await p.waitForTimeout(3500);
  // the Talkhis tile of the home page (goBook) must open the list in the reader's language
  await p.evaluate(()=>{const t=[...document.querySelectorAll('.tile,a,button')].find(x=>x.querySelector&&x.querySelector('img[src*="talkhis"]'));if(t)t.click();});
  await p.waitForTimeout(3500);
  let t=await p.innerText('body');
  await p.goto('http://localhost:8765/#/c/1/0');await p.waitForTimeout(3500);
  const t2=await p.innerText('body');
  const bk=await p.evaluate(()=>localStorage.book);
  if(bk!=='jami_'+ui){bad++;console.log('FAIL book',ui,bk)}
  if(!t2.includes(want[ui])){bad++;console.log('FAIL chapter title',ui)}
  if(ui!=='bn'&&/\(English\)/.test(t2)&&!t2.includes('English')){}
  if((ui==='gu'||ui==='hi')&&/Play the whole chapter/.test(t2)){bad++;console.log('FAIL audio label english',ui)}
  const r=await p.evaluate(async()=>{const k=(await localApi('toc?book=jami_'+localStorage.ui)).kitabs;return [k.length,k.reduce((s,x)=>s+x.chapters.length,0)]});
  if(r[0]!==67||r[1]!==6538){bad++;console.log('FAIL toc counts',ui,r)}
  await p.close();}
 await b.close();if(bad)process.exit(1);console.log('ok talkhis ui titles');})();
