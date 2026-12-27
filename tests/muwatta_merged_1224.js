const {chromium}=require('playwright');const fs=require('fs');
(async()=>{let bad=0;const ok=(c,m)=>{if(!c){console.log('FAIL',m);bad=1}};
const t=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(t.slice(t.indexOf('COLLS(')+6,t.lastIndexOf(')')));
const m=A.find(e=>e.key==='muwattaansar');ok(m&&['ar','ur','en','bn','hi'].every(l=>m.langs.includes(l)),'langs');ok(m.trn2&&m.trn2.ur,'trn2');
const n=JSON.parse(fs.readFileSync('news.json','utf8')).find(c=>c.id==='20261224c');ok(n&&n.keys.length===0&&n.kl&&n.kl.bn.length===28,'kl.bn');
const b=await chromium.launch();
for(const [ui,must] of [['ur',1],['bn',1]]){const p=await (await b.newContext({viewport:{width:430,height:900}})).newPage();
await p.addInitScript(u=>{localStorage.lang=u;localStorage.ui=u;localStorage.newsDay=new Date().toDateString()},ui);
await p.goto('http://localhost:8765/index.html#/hb');await p.waitForTimeout(5000);
const r=await p.evaluate(()=>[...document.querySelectorAll('a.card')].filter(a=>/موطا امام مالک|মুওয়াত্তা ইমাম মালিক|^\d*Muwatta (Imam )?Malik/.test(a.textContent)).length);ok(r===1,ui+' one Muwatta row, got '+r);
const nw=await p.evaluate(()=>[...document.querySelectorAll('a.card')].filter(a=>/Muwatta|موطا امام/.test(a.textContent)&&a.querySelector('.newtag')).length);
if(ui==='bn'){const lu=await p.evaluate(()=>window.NEWS_NEW&&NEWS_NEW.has('lulumarjan'));ok(lu,'bn UI marks lulumarjan new')}
await p.close()}
await b.close();console.log(bad?'FAILED':'ok');process.exit(bad)})();
