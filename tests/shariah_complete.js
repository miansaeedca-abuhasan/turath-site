// Al-Shari'ah (Ajurri) sh13035: the hadith WITHOUT a printed number in EPUB 13035 (and the opening of the book) are rows too (owner 01-12-2026: hadith 1, 3, 5-8 …)
const fs=require('fs'),vm=require('vm'),{chromium}=require('playwright');let bad=[];const ck=(c,m)=>{if(!c)bad.push(m)};
(async()=>{
let R;vm.runInNewContext(fs.readFileSync('coll/index.js','utf8'),{COLLS:a=>{R=a}});const b=R.find(x=>x.key==='sh13035');
ck(b.count===2062,'2062 rows (1990 numbered + 72 from the EPUB): '+b.count);
let rows=[];for(const f of b.files.ar)vm.runInNewContext(fs.readFileSync('coll/'+f[2],'utf8'),{COLLDATA:(a,l,r)=>{rows.push(...r)}});
ck(rows.length===2062&&rows.every((r,i)=>r[0]===i+1),'ids sequential');
const an={};for(const [n,v,c] of b.an._r)for(let i=0;i<c;i++)an[n+i]=v+i;const byNum={};for(const k in an)byNum[an[k]]=+k;
for(const n of [1,2,3,4,9,25,49,75,152,172,185,290,293,301,457,591,594,626,682,743,911,1041,1674,1683,1772])ck(byNum[n]&&rows[byNum[n]-1][1].length>100,'hadith '+n+' is a row');
ck(Object.keys(b.nn).length===50&&rows.length-Object.keys(b.nn).length===Object.keys(an).length,'50 rows without printed number are marked as notes, every other row has its number');
const D=x=>x.replace(/[\u064b-\u0652\u0670]/g,'');
ck(/^الشريعة/.test(D(rows[0][1]))&&/^قال محمد بن الحسين/.test(rows[byNum[1]-1][1]),'book opening and hadith 1');
ck(D(rows[byNum[3]-1][1]).includes('بحبوحة'),'hadith 3 is the Umar narration');
ck(!rows.some(r=>/⦗/.test(r[1])),'no page markers in the text');
// fragments cut at a page end are in front of their hadith
ck(/^واخبرنا ابو زكريا يحيي? بن محمد/.test(D(rows[byNum[71]-1][1]).replace('يحيى','يحي'))||/^وأخبرنا أبو زكريا يحيى بن محمد/.test(D(rows[byNum[71]-1][1])),'hadith 71 starts with its whole isnad: '+rows[byNum[71]-1][1].slice(0,60));
// word index: a rare name of the new row 6 finds it
let hit=null;const fnv=w=>{let h=0x811c9dc5;for(let i=0;i<w.length;i++){h^=w.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0}return h%512};
const w='القراطيسي';let S;vm.runInNewContext(fs.readFileSync('coll/ix/'+fnv(w)+'.js','utf8'),{SIDX:(i,m,bk)=>{S=[m,bk]}});
const v=S[0][w],bi=S[1].indexOf('sh13035').toString(36);let ids=[];if(v)for(const p of String(v).split(';')){const [x,l]=p.split(':');if(x===bi){let pr=0;ids=l.split(',').map(t=>pr+=parseInt(t,36))}}
ck(ids.includes(6)&&ids.every(i=>/القراطيسي/.test(rows[i-1][1].normalize('NFKD').replace(/[ً-ْٰ]/g,''))),'word index points at the right rows: '+ids.slice(0,8));
const br=await chromium.launch(),p=await(await br.newContext({viewport:{width:430,height:900}})).newPage();
await p.addInitScript(()=>{try{localStorage.newsSeen='20261201a';localStorage.newsDay=new Date().toDateString();localStorage.lang='ur';localStorage.ui='ur';localStorage.nosplash='1'}catch(e){}});
await p.goto('http://localhost:8765/index.html#/s/sh13035/1');await p.waitForSelector('.mt.ar',{timeout:30000});await p.waitForTimeout(1500);
const l=await p.$$eval('.card',e=>e.slice(0,9).map(c=>{const n=c.querySelector('.hn,.qnote');return n?n.textContent.trim():'?'}));
ck(l.join(' ')==='٭ ٭ ٭ ٭ 1- ٭ 2- 3- 4-','first cards show: '+l.join(' '));
await br.close();console.log(bad.length?'FAIL '+bad.join(' | '):'PASS shariah_complete');process.exit(bad.length?1:0)})();
