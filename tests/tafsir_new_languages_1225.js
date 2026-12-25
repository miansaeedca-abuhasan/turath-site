// 25-12-2026: Ibn Kathir (Bangla) and as-Saadi (Persian, Turkish) — the SAME tafsirs we already have, in other languages (owner: only Salafi scholars; Turkish «Ibn Kathir» file is only an ayah translation and is NOT a tafsir)
const {chromium}=require('playwright'),fs=require('fs');let bad=[];const R=__dirname+'/../';
const s=fs.readFileSync(R+'quran/tafsir/index.js','utf8'),J=JSON.parse(s.slice(s.indexOf('(')+1,s.lastIndexOf(')')));
const want={bn_ibnkathir:[6,'bn'],fa_saadi:[3,'fa'],tr_saadi:[2,'tr']};
for(const k in want){const t=J.list.find(x=>x.key===k);if(!t){bad.push('no '+k);continue}
 if(t.parts!==want[k][0]||t.lang!==want[k][1])bad.push('registry '+k);
 if(Object.keys(t.where).length!==114)bad.push('where '+k);
 const cov={};
 for(let i=1;i<=t.parts;i++){const f=fs.readFileSync(R+`quran/tafsir/${k}_${i}.js`,'utf8');const d=JSON.parse(f.slice(f.indexOf(',')+1,f.lastIndexOf(')')));
  for(const sn in d){if(t.where[sn]!==i)bad.push(k+' where mismatch '+sn);let last=0;for(const g of d[sn]){if(g[0]<=last||g[1]<g[0]||!g[2].trim())bad.push(k+' bad passage '+sn+':'+g[0]);last=g[1];cov[sn]=(cov[sn]||0)+g[1]-g[0]+1}}}
 const ay=[7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6];
 let miss=0;for(let n=1;n<=114;n++)if((cov[n]||0)!==ay[n-1])miss++;
 if(miss>0)bad.push(k+' surahs with uncovered ayahs '+miss);
 if(fs.readFileSync(R+'offline.json','utf8').indexOf('"t_'+k+'"')<0)bad.push('offline '+k)}
(async()=>{const b=await chromium.launch(),p=await(await b.newContext({viewport:{width:430,height:900}})).newPage();
await p.addInitScript(()=>{try{localStorage.newsSeen='20261225e';localStorage.newsDay=new Date().toDateString();localStorage.lang='ur';localStorage.ui='ur'}catch(e){}});
await p.goto('http://localhost:8765/index.html#/q/tafsir');await p.waitForSelector('a.tfrow',{timeout:25000});await p.waitForTimeout(2500);
const h=await p.evaluate(()=>[...document.querySelectorAll('#qv a.tfrow')].map(a=>a.getAttribute('href')));
for(const k in want)if(!h.includes('#/q/tafsir/'+k))bad.push('hub misses '+k);
const g=await p.evaluate(()=>[...document.querySelectorAll('#qv p.tfgrp')].map(x=>x.textContent));
if(!g.some(x=>x.includes('فارسی'))||!g.some(x=>x.includes('ترکی')))bad.push('group names '+g.join('|'));
await p.goto('http://localhost:8765/index.html#/q/tafsir/fa_saadi/1/2');await p.waitForSelector('.qtr.fa',{timeout:25000});
const d=await p.evaluate(()=>{const e=document.querySelector('.qtr.fa');return e.getAttribute('dir')});if(d!=='rtl')bad.push('fa dir '+d);
await p.goto('http://localhost:8765/index.html#/q/tafsir/bn_ibnkathir/2/5');await p.waitForSelector('.qtr.bn',{timeout:25000});
console.log(bad.length?'FAIL '+bad.join('|'):'PASS tafsir_new_languages_1225');await b.close();process.exit(bad.length?1:0)})();
