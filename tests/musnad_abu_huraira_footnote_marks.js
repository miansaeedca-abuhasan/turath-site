// Musnad Abu Hurayra (Urdu): every sharh footnote has its mark in the text (placed as in the printed page), notes in ONE box, tap pairs by running index
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:430,height:1100}});await c.addInitScript(()=>{localStorage.ui='ur';localStorage.splT=Date.now()});const p=await c.newPage();
let bad=[];
for(const n of [5,67,100]){
await p.goto('http://localhost:8765/#/s/musnadabuhurairaur/'+n);await p.waitForTimeout(5000);
const r=await p.evaluate(()=>{const t=document.querySelector('button.ftab.e');if(!t)return {err:'no tab'};t.click();const box=document.querySelector('.pfnrun'),all=[...document.querySelectorAll('.pfnrun sup.fnm')],marks=[...document.querySelectorAll('sup.fnm[data-fi]')].filter(x=>!x.closest('.pfnrun'));
 const raw=document.body.innerText.includes('[[');return {notes:all.length,marks:marks.length,raw,box:!!box,firstTwin:all.length&&marks.length?(()=>{const a=all[1]||all[0];a.click();return document.querySelector('.fnhi')===marks.find(m=>m.dataset.fi===a.dataset.fi)})():null}});
console.log(n,JSON.stringify(r));
if(r.err||!r.box||r.raw||r.notes!==r.marks||!r.notes||!r.firstTwin)bad.push(n)}
await b.close();if(bad.length){console.log('FAIL',bad);process.exit(1)}console.log('OK footnote marks')})()
