// owner 02-12-2026: letters الف/ب/ج/د sit in the exact centre of the ring (pixel-measured), «سوال نمبر» is centred in the pill, answer text centred in its bar
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad=1;console.log('FAIL',m)}else console.log('ok',m)};
(async()=>{const b=await chromium.launch();
for(const ui of ['ur','en']){const p=await(await b.newContext({viewport:{width:412,height:880},deviceScaleFactor:4})).newPage();
await p.addInitScript(u=>{localStorage.ui=u;localStorage.newsDay=String(new Date().toDateString())},ui);
await p.goto('http://localhost:8765/#/quiz');await p.waitForTimeout(2200);await p.evaluate(()=>document.querySelectorAll('.sheetbg').forEach(e=>e.remove()));
await p.click('.qzwk');await p.waitForTimeout(1000);await p.click('.qzcat');await p.waitForTimeout(1000);await p.click('.qzlv');await p.waitForTimeout(1800);
const rects=await p.evaluate(()=>[...document.querySelectorAll('.qzk')].map(e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}));
const png=(await p.screenshot()).toString('base64');
const res=await p.evaluate(async({png,rects})=>{const im=new Image();im.src='data:image/png;base64,'+png;await im.decode();const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);const k=4,out=[];
for(const [l,t,w,h] of rects){const cx=(l+w/2)*k,cy=(t+h/2)*k,rad=w*k*.27;let x0=1e9,x1=-1,y0=1e9,y1=-1;const d=g.getImageData(Math.floor(cx-rad),Math.floor(cy-rad),Math.ceil(rad*2),Math.ceil(rad*2));
for(let y=0;y<d.height;y++)for(let x=0;x<d.width;x++){const X=x+Math.floor(cx-rad),Y=y+Math.floor(cy-rad);if((X-cx)**2+(Y-cy)**2>rad*rad)continue;const i=(y*d.width+x)*4,r=d.data[i],gg=d.data[i+1],bb=d.data[i+2];
if((r<110&&gg>70&&bb<110&&gg>r+25)||(r>130&&gg<80&&bb<80)){x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}}
out.push(x1<0?null:[((x0+x1)/2-cx)/k,((y0+y1)/2-cy)/k])}return out},{png,rects});
res.forEach((o,i)=>ck(o&&Math.abs(o[1])<1.2&&Math.abs(o[0])<1.2,ui+' letter '+i+' ink offset css px '+JSON.stringify(o)));
await p.context().close()}
await b.close();console.log(bad?'FAILED':'OK quiz_centered');process.exit(bad)})();
