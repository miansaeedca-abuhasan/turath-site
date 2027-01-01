const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
for(const [w,h] of [[390,800],[1100,850]]){
const cx=await b.newContext({viewport:{width:w,height:h},serviceWorkers:'block'});await cx.addInitScript(()=>{localStorage.setItem('tk_founder','1');localStorage.setItem('ui','ur');localStorage.setItem('lang','ur');localStorage.setItem('newsDay',new Date().toDateString())});
const p=await cx.newPage();
for(const id of ['suhayl-ibn-amr','abu-jandal-ibn-suhayl','nawfal-ibn-al-harith']){
await p.goto('http://localhost:8765/#/safar/'+id);await p.waitForSelector('.sfm-svg',{timeout:20000});await p.waitForTimeout(900);
const r=await p.evaluate(()=>{const vb=document.querySelector('.sfm-svg').viewBox.baseVal;const st=[...document.querySelectorAll('.j-stop')];const pos=e=>{const t=e.querySelector('g[transform]');const m=(t.getAttribute('transform')||'').match(/translate\(([-\d.]+)[ ,]([-\d.]+)/);return m?[+m[1],+m[2]]:null};
const hd=st.find(e=>/حدیبیہ/.test(e.textContent)),mk=st.find(e=>/مکہ/.test(e.textContent));if(!hd||!mk)return null;const a=pos(hd),c=pos(mk);return {d:Math.hypot(a[0]-c[0],a[1]-c[1]),vw:vb.width,west:a[0]<c[0]-0.22*vb.width}});
if(!r){console.log('skip',id);continue}
if(r.d>0.33*r.vw||r.west){bad++;console.log('FAIL Hudaybiyya icon far from Makkah / across the sea',w,id,JSON.stringify(r))}else console.log('ok',w,id,Math.round(r.d/r.vw*100)+'%')}
// the route line is drawn while the traveller moves
await p.goto('http://localhost:8765/#/safar/suhayl-ibn-amr');await p.waitForSelector('.sfm-svg');await p.waitForTimeout(900);
const nx=p.locator('button,a').filter({hasText:/^اگلا$/}).first();await nx.click();await p.waitForTimeout(500);
const mid=await p.evaluate(()=>{const s=document.querySelector('.j-seg[data-seg="0"]');return {off:parseFloat(s.style.strokeDashoffset||'0'),len:s.getTotalLength()}});
await p.waitForTimeout(3300);
const end=await p.evaluate(()=>{const s=document.querySelector('.j-seg[data-seg="0"]');return {done:s.classList.contains('done'),off:s.style.strokeDashoffset}});
if(!(mid.off>0&&mid.off<mid.len)||!end.done){bad++;console.log('FAIL line not drawn progressively',w,JSON.stringify(mid),JSON.stringify(end))}else console.log('ok line drawn with the traveller',w);
await cx.close()}
await b.close();process.exit(bad?1:0)})()
