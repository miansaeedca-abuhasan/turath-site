const {chromium}=require('playwright');
const L=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]};
const cr=(a,b)=>{const x=L(a),y=L(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const rgb=s=>s.match(/[\d.]+/g).slice(0,3).map(Number);
(async()=>{const b=await chromium.launch();let bad=0;
async function chk(scheme,hash,sel,min,txt){const c=await b.newContext({colorScheme:scheme,viewport:{width:390,height:800}});const p=await c.newPage();
await p.goto('http://localhost:8765/'+hash,{waitUntil:'load'});await p.waitForTimeout(2500);
if(txt==='news'){await p.evaluate(()=>{const e=document.createElement('div');e.className='sbody';e.innerHTML='<ul class="newsul"><li><a href="#/x">x</a></li></ul>';document.body.append(e)})}
const r=await p.evaluate(s=>{const e=document.querySelector(s);if(!e)return null;const cs=getComputedStyle(e);let bg=e;let bc;while(bg){bc=getComputedStyle(bg).backgroundColor;if(!/rgba\(0, 0, 0, 0\)/.test(bc))break;bg=bg.parentElement}return [cs.color,bc||'rgb(255,255,255)']},sel);
if(!r){console.log('MISSING',scheme,sel);bad++}else{const v=cr(rgb(r[0]),rgb(r[1]));if(v<min){console.log('LOW',scheme,sel,v.toFixed(2));bad++}}
await c.close()}
await chk('dark','#/hb','.hbseg a.on',4.5);
await chk('dark','#/s/siyar?idx','a.readstart',4.5);
await chk('dark','#/','.newsul a',4.5,'news');
await chk('light','#/hb','.sau',4.5);
await chk('dark','#/h/12345','.hmode>.on',4.5);
await chk('dark','#/h/12345','.cmpgo',4.5);
await chk('dark','#/h/12345','.rlink',4.5);
await chk('light','#/h/12345','.g-s',4.5);
await chk('light','#/h/12345','.lafznote',4.5);
await chk('light','#/s/qenc/1','.qe-t1',4.5);
await chk('light','#/s/qenc/1','.qe-au',4.5);
await chk('dark','#/s/qenc/1','.qe-t1',4.5);
await chk('dark','#/s/qenc/1','.qe-au',4.5);
await chk('dark','#/s/seeratency/1','.sr-vt.on',4.5);
{const c=await b.newContext({viewport:{width:390,height:800}});const p=await c.newPage();await p.goto('http://localhost:8765/#/');await p.waitForTimeout(500);
await p.evaluate(()=>{const s=document.createElement('div');s.className='sheetbg';document.body.append(s);const i=document.createElement('div');i.id='ipop';i.textContent='x';document.body.append(i)});
const vis=await p.evaluate(()=>getComputedStyle(document.getElementById('ipop')).display);
if(vis!=='none'){console.log('ipop overlaps sheet');bad++}await c.close()}
await b.close();if(bad){console.log('FAIL');process.exit(1)}console.log('OK')})();
