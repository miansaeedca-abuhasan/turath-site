const fs=require('fs');
const B=JSON.parse(fs.readFileSync('data/borders.json'));
const D=JSON.parse(fs.readFileSync('data/imams_journeys.json')).imams;
function inRing(x,y,r){let c=false;for(let i=0,j=r.length-1;i<r.length;j=i++){const a=r[i],b=r[j];if((a[1]>y)!=(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c;}return c;}
function onLand(lng,lat){let n=0;B.land.forEach(r=>{if(inRing(lng,lat,r))n++;});return n%2==1;}
function dist(lng,lat){let m=1e9;B.land.forEach(r=>r.forEach(c=>{const d=Math.hypot(c[0]-lng,c[1]-lat);if(d<m)m=d;}));return m;}
let bad=0;
D.forEach(i=>(i.stops||[]).forEach(s=>{if(typeof s.lat!='number')return;if(!onLand(s.lng,s.lat)&&dist(s.lng,s.lat)>0.25&&!/Sea/.test(s.city.en)){bad++;console.log('SEA',i.id,s.city&&s.city.en,s.lat,s.lng);}}));
if(!fs.readFileSync('safar-map.js','utf8').includes('GEO.land'))bad++;
console.log(bad?'FAIL '+bad:'OK');process.exit(bad?1:0);
