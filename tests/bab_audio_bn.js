// owner 28-11-2026: Bengali chapter-title audio (archive.org item book1-67_chapter1-end-bengali), files numbered by site chapter position
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:420,height:900}})).newPage();await p.addInitScript(()=>{localStorage.ui='bn'});
await p.goto('http://localhost:8765/index.html');await p.waitForFunction(()=>window.ENAUD&&ENAUD.bnUrl,null,{timeout:20000});
const r=await p.evaluate(()=>{const B='https://archive.org/download/book1-67_chapter1-end-bengali/';let n=0;const toc=[13,359,77,52,19,19,45,9,421,48,22,46,216,131,145,248,186,14,10,21,27,17,23,139,29,4,15,4,11,8,44,49,41,6,49,30,13,17,3,50,20,46,149,22,41,32,104,675,291,19,5,52,30,199,23,15,46,15,46,1135,467,55,91,16,113,51,100];
for(let k=1;k<=67;k++)for(let o=1;o<=toc[k-1];o++)if(ENAUD.bnUrl(k,o))n++;
return {n,a:ENAUD.bnUrl(1,1),b:ENAUD.bnUrl(48,28),c:ENAUD.bnUrl(48,29),d:ENAUD.bnUrl(60,13),e:ENAUD.bnUrl(60,1135),f:ENAUD.bnUrl(67,100),g:ENAUD.bnUrl(1,14),B}});
ck(r.n===6517,'total linked '+r.n);
ck(r.a===r.B+'book01_chapter0001.mp3','first '+r.a);ck(r.b===null&&r.d===null,'missing positions');
ck(r.c===r.B+'book48_chapter0029.mp3','48/29');ck(r.e===r.B+'book60_chapter1135.mp3'.replace('1135','1135'),'60 last '+r.e);
ck(r.f===r.B+'book67_chapter0100.mp3','67/100');ck(r.g===null,'over');
await p.route('https://archive.org/**',x=>x.fulfill({body:require('fs').readFileSync(__dirname+'/../audio/en/ch/1/02.mp3'),contentType:'audio/mpeg'}));
await p.goto('http://localhost:8765/#/c/2/4');await p.waitForTimeout(3500);
ck(await p.evaluate(()=>[...document.querySelectorAll('button.lbtn')].some(x=>x.textContent.includes('🔊'))),'chapter button in Bengali UI');
await p.evaluate(()=>[...document.querySelectorAll('button.lbtn')].find(x=>x.textContent.includes('🔊')).click());await p.waitForTimeout(1200);
const t=await p.evaluate(()=>document.querySelector('.enbar b')&&document.querySelector('.enbar b').textContent);ck(t==='অধ্যায়ের শিরোনাম','title label '+t);
const src=await p.evaluate(()=>document.querySelector('audio')?document.querySelector('audio').src:'');
console.log(bad?'FAIL':'OK bab_audio_bn');await b.close();process.exit(bad)})();
