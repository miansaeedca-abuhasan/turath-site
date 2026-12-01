// owner 01-12-2026: contents of every Urdu-translated book = light coloured cards (Seerat Encyclopedia style); multi-volume books have volume tabs; durood in Seerat bab cards plain red
const {chromium}=require('playwright');(async()=>{let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const b=await chromium.launch();
async function open(k,ui){const p=await b.newPage({viewport:{width:420,height:900}});await p.addInitScript(u=>{localStorage.ui=u;localStorage.nosplash='1'},ui);await p.goto('http://localhost:8765/index.html#/s/'+k+'?idx');await p.waitForTimeout(3000);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(e=>e.remove()));return p;}
for(const [k,n] of [['bukhari',97],['muslim',55],['dalailur',674],['shuabimanur',77],['tabaqatur',83]]){
 const p=await open(k,'ur');const r=await p.evaluate(()=>({c:document.querySelectorAll('a.pcard').length,t:document.querySelectorAll('.pc-vt').length,vis:[...document.querySelectorAll('a.pcard')].filter(a=>!a.hidden).length}));
 ok(r.c===n,k+' cards '+r.c+' expected '+n);
 if(['dalailur','shuabimanur','tabaqatur'].includes(k)){ok(r.t>=7&&r.vis<r.c,k+' volume tabs '+r.t+' visible '+r.vis);
  await p.click('.pc-vt:nth-child(2)');const v2=await p.evaluate(()=>[...document.querySelectorAll('a.pcard')].filter(a=>!a.hidden).map(a=>+a.getAttribute('href').split('/').pop()));
  const st=await p.evaluate(k=>bookOf(k).vols,k).catch(()=>null);ok(v2.length>0&&Math.min(...v2)>1,k+' tab 2 shows later sections');}
 else ok(r.t===0,k+' single volume: no tabs');
 await p.close();}
{const p=await open('bukhari','en');ok(await p.evaluate(()=>!document.querySelector('a.pcard')),'English UI unchanged');await p.close();}
{const p=await b.newPage({viewport:{width:420,height:900}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1'});await p.goto('http://localhost:8765/index.html#/s/seeratency/1');await p.waitForTimeout(3000);
 await p.evaluate(()=>{const d=document.querySelector('.sr-tgh:has(.saw)');if(d)d.scrollIntoView()});
 const c=await p.evaluate(()=>{const e=document.querySelector('.sr-tgh .saw');if(!e)return null;const s=getComputedStyle(e);return {col:s.color,sh:s.textShadow,w:s.fontWeight}});
 ok(c&&c.col==='rgb(204, 0, 0)'&&c.sh==='none'&&+c.w<600,'durood in bab card is plain red '+JSON.stringify(c));await p.close();}
await b.close();if(bad){console.log('FAILED',bad);process.exit(1)}console.log('OK contents_cards_ur')})();
