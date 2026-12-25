// every «(N احادیث)» in the 19-25 Dec «اپڈیٹس» cards must equal the rows that really carry text in that language layer
const fs=require('fs');
const news=JSON.parse(fs.readFileSync('news.json','utf8'));
const s=fs.readFileSync('coll/index.js','utf8');const REG={};JSON.parse(s.slice(s.indexOf('(')+1,s.lastIndexOf(')'))).forEach(b=>REG[b.key]=b);
const H={'20261225f':'rur','20261225g':'ta','20261225h':'id','20261225i':'tr','20261225j':'de','20261225k':'bs','20261225b':'en','20261225c':'fr','20261224c':'bn','20261223a':'ur','20261220a':'ur','20261219a':'hi'};
const cnt=(k,L)=>{let n=0;for(const f of (REG[k].files[L]||[])){const t=fs.readFileSync('coll/'+f[2],'utf8');const d=JSON.parse(t.slice(t.indexOf('[['),t.lastIndexOf(']')+1));n+=d.filter(x=>x.length>1&&String(x[1]).split('\n').some(l=>l.trim()&&!l.startsWith('§'))).length;}return n;};
let bad=0;
for(const c of news){const L=H[c.id];if(!L||!c.l)continue;
 c.i.ur.forEach((x,j)=>{const m=/^#\/s\/([^/]+)/.exec(c.l[j]);if(!m||!REG[m[1]]||!REG[m[1]].files[L])return;
  const g=/\(([\d,]+) احادیث\)/.exec(x.split('\n')[0]);const n=cnt(m[1],L);
  if(!g||+g[1].replace(/,/g,'')!==n){bad++;console.log('FAIL',c.id,m[1],g&&g[1],n);}});}
// the inline copy in index.html must carry the same lines
const h=fs.readFileSync('index.html','utf8');
for(const c of news){if(!H[c.id])continue;if(!h.includes(JSON.stringify(c.i.ur[0]).slice(1,-1).replace(/\\n/g,'\\n'))&&!h.includes(c.i.ur[0].split('\n')[0])){bad++;console.log('FAIL inline',c.id);}}
if(bad)process.exit(1);console.log('ok news counts 1225');
