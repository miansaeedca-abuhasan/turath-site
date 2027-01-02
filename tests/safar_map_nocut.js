const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
const ids=require('./_safar')().imams.map(i=>i.id);
for(const [w,h] of [[390,844],[1100,800]]){const cx=await b.newContext({viewport:{width:w,height:h}});await cx.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=new Date().toDateString();localStorage.setItem('tk_founder','1')});
let p=await cx.newPage();let cnt=0;
for(const id of ids){if(++cnt%250===0){await p.close();p=await cx.newPage();}await p.goto('http://localhost:8765/#/safar/'+id);try{await p.waitForSelector('.j-stop',{timeout:8000});}catch(e){bad++;console.log('FAIL no map',w,id);continue;}
const r=await p.evaluate(()=>{const s=document.querySelector('.sfm-svg'),vb=s.viewBox.baseVal,out=[],bb=[];
document.querySelectorAll('.j-stop .mark').forEach(m=>{const q=m.getBBox(),c=m.parentNode.getCTM?null:null;const t=m.parentNode.transform.baseVal.consolidate().matrix;bb.push([t.e+t.a*q.x,t.f+t.d*q.y,t.e+t.a*(q.x+q.width),t.f+t.d*(q.y+q.height)]);});
bb.forEach(q=>{if(q[0]<vb.x||q[2]>vb.x+vb.width||q[1]<vb.y||q[3]>vb.y+vb.height)out.push('cut');});
for(let i=0;i<bb.length;i++)for(let j=i+1;j<bb.length;j++){const a=bb[i],c=bb[j];const ox=Math.min(a[2],c[2])-Math.max(a[0],c[0]),oy=Math.min(a[3],c[3])-Math.max(a[1],c[1]);if(ox>6&&oy>6)out.push('overlap');}
return out;});
if(r.length){bad++;console.log('FAIL',w,id,r.join(','));}}
await cx.close();}
console.log(bad?'FAILED '+bad:'ok map not cut, icons not overlapping');await b.close();process.exit(bad?1:0)})();
