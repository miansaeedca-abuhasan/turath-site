// Seerat Encyclopedia, revised 6-volume edition (owner 01-12-2026): replaces the old 10-file edition
const {chromium}=require('playwright'),fs=require('fs');(async()=>{
let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const reg=fs.readFileSync(__dirname+'/../coll/index.js','utf8'),A=JSON.parse(reg.slice(reg.indexOf('COLLS(')+6,reg.lastIndexOf(')'))),E=A.find(e=>e.key==='seeratency');
ok(E&&E.count===5047&&E.sections.length===76&&E.pg,'registry');ok(A.map(x=>x.key).indexOf('seeratency')>=A.length-400,'registry near end');
const rows=[];E.files.ur.forEach(x=>{const t=fs.readFileSync(__dirname+'/../coll/'+x[2],'utf8');rows.push(...JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')'))))});
ok(rows.length===5047&&rows.every((r,i)=>r[0]===i+1),'ids sequential');
const vols={};rows.forEach(r=>{const v=Math.floor(r[3].v/100000);vols[v]=(vols[v]||0)+1});
ok(JSON.stringify(vols)===JSON.stringify({0:1,1:958,2:881,3:820,4:783,5:859,6:745}),'rows per volume '+JSON.stringify(vols));
ok(rows.every((r,i)=>i===0||r[3].v>rows[i-1][3].v||Math.floor(r[3].v/100000)>Math.floor(rows[i-1][3].v/100000)),'pages ascend');
// babs per volume: 15/17/10/10/9/7 (+ vol 1 front part) and each opener row is a bab hero
const bab={};rows.forEach(r=>{if(r[3].bab){const v=Math.floor(r[3].v/100000);bab[v]=(bab[v]||0)+1}});
ok(JSON.stringify(bab)===JSON.stringify({1:15,2:17,3:10,4:10,5:9,6:7}),'babs '+JSON.stringify(bab));
rows.filter(r=>r[3].bab).forEach(r=>ok(/^باب \d+\n/.test(r[1]),'opener format p'+r[3].v));
// running heads / logo fragments / side tabs are gone
const noise=rows.slice(1).filter(r=>r[1].split('\n').some(l=>/^(محمد|الله|اللہ|باب\s*\d*|اللولو.*|)$/.test(l.trim())&&!r[3].bab));
ok(noise.length===0,'no header noise lines '+noise.slice(0,3).map(r=>r[3].v));
ok(!rows.some(r=>/[ﷺؓؒؑ]/.test(r[1])),'no honorific symbols');
ok(!rows.some(r=>/darussalamksa|@|فون:|ہیڈ آفس/.test(r[1])),'no addresses');
// contents: per volume babs, every entry points at a row of its own volume and page
const T=rows[0][3].toc;ok(T.length===6,'6 volumes in contents');
T.forEach((g,gi)=>g[1].forEach(b=>{ok(rows[b[2]-1]&&Math.floor(rows[b[2]-1][3].v/100000)===gi+1,'bab row in volume');b[3].forEach(e=>{const r=rows[e[1]-1];ok(r&&Math.floor(r[3].v/100000)===gi+1&&r[3].v%100000<=e[2],'entry row <= page vol'+(gi+1)+' p'+e[2])})}));
const n=s=>s.replace(/[ً-ٰٟ]/g,'').replace(/[^ء-يٮ-ۿ]/g,'').replace(/[يى]/g,'ی').replace(/ك/g,'ک').replace(/[ةهھۃ]/g,'ہ').replace(/[أإآ]/g,'ا');
let tot=0,hit=0;T.forEach(g=>g[1].forEach(b=>b[3].forEach(e=>{tot++;if(n(rows[e[1]-1][1]).includes(n(e[0])))hit++})));ok(hit/tot>0.88,'entries found on their own page '+hit+'/'+tot);
// pictures: 212 whole-page scans, thumb + large, rows carry them
const im=rows.filter(r=>r[3].im);ok(im.length===212,'212 picture rows '+im.length);
ok(im.every(r=>fs.existsSync(__dirname+'/../seerat/img/'+r[3].im[0])&&fs.existsSync(__dirname+'/../seerat/img/t/'+r[3].im[0])),'picture files');
ok(fs.readdirSync(__dirname+'/../seerat/img').filter(f=>f.endsWith('.jpg')).length===212,'only the new pictures installed');
const b=await chromium.launch();
for(const [w,h] of [[390,844],[1200,900]]){
 const p=await b.newPage({viewport:{width:w,height:h}});await p.addInitScript(()=>{localStorage.ui='ur';localStorage.nosplash='1';localStorage.tk_founder='{}'});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 const id=v=>rows.find(r=>r[3].v===v)[0];
 await p.goto('http://localhost:8765/index.html#/s/seeratency/n/1');await p.waitForTimeout(3000);
 await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
 const r1=await p.evaluate(()=>({tabs:document.querySelectorAll('.sr-vt').length,bab:document.querySelectorAll('.sr-tg').length}));
 ok(r1.tabs===6&&r1.bab>=1,w+' contents tabs/babs '+JSON.stringify(r1));
 await p.evaluate(()=>{document.querySelector('.sr-tg').open=true});await p.waitForTimeout(400);
 const g=await p.evaluate(()=>{const l=document.querySelector('.sr-tg .sr-tl');const c=getComputedStyle(l);return {cols:c.gridTemplateColumns.split(' ').length,n:l.children.length,vis:l.getBoundingClientRect().width>100}});
 ok(g.n>3&&g.vis,w+' entry list shown');ok(w<=480?g.cols===1:g.cols===2,w+' columns '+g.cols);
 await p.goto('http://localhost:8765/index.html#/s/seeratency/n/'+id(300038));await p.waitForTimeout(2500);
 await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(x=>x.remove()));
 const f=await p.evaluate(()=>{const i=document.querySelector('.sr-fz img');return {src:i&&i.getAttribute('src'),w:i&&i.getBoundingClientRect().width,det:!!document.querySelector('.sr-det')}});
 ok(f.src==='seerat/img/t/vol3_p0038.jpg'&&f.w>150,w+' inline picture '+JSON.stringify(f));
 await p.evaluate(()=>document.querySelector('.sr-fz').click());await p.waitForTimeout(800);
 ok(await p.evaluate(()=>!!document.querySelector('.sr-lbx img[src="seerat/img/vol3_p0038.jpg"]')),w+' zoom opens large file');
 await p.evaluate(()=>document.querySelector('.sr-zx').click());await p.waitForTimeout(300);
 ok(await p.evaluate(()=>!document.querySelector('.sr-lbx')&&!!document.querySelector('.sr-fz img')),w+' zoom closes, picture stays in place');
 await p.goto('http://localhost:8765/index.html#/s/seeratency/n/'+id(300031));await p.waitForTimeout(2500);
 ok(await p.evaluate(()=>!!document.querySelector('.sr-hero .sr-medal')&&/اسلامی ریاست/.test(document.querySelector('.sr-ht').textContent)),w+' chapter hero');
 ok(errs.length===0,w+' no page errors '+errs[0]);
}
ok(rows.some(r=>r[1].indexOf('کرنے اور نہ کرنے میں آخری عمل')>=0),'wrapped lines of one paragraph are joined (printed p.104 of vol 1)');
{const q=await b.newPage();await q.addInitScript(()=>{localStorage.tk_founder='1'});await q.goto('http://localhost:8765/index.html#/s/seeratency/n/2');await q.reload();await q.waitForTimeout(2500);
const cv=await q.evaluate(()=>({n:document.querySelectorAll('.sr-cover .sr-cvl').length,t:(document.querySelector('.sr-cvt')||{}).textContent,x:document.body.innerText.indexOf('DARUSSALAM')<0&&document.body.innerText.indexOf('جلد اوّل')<0,c:getComputedStyle(document.querySelector('.sr-cvl')).textAlign}));
ok(cv.n===4&&/سیرت/.test(cv.t)&&cv.x&&cv.c==='center','cover: centred, 4 starred lines, no publisher lines '+JSON.stringify(cv));
await q.goto('http://localhost:8765/index.html#/s/seeratency/n/3');await q.reload();await q.waitForTimeout(2500);
ok(await q.evaluate(()=>!!document.querySelector('.sr-mpi[src*="vol1_p0004"]')&&document.body.innerText.indexOf('محسن فارانی')<0),'page 4 is the owner picture');
await q.close();}
await b.close();console.log(bad?'FAILED '+bad:'OK seerat_encyclopedia_full');process.exit(bad?1:0)})()
