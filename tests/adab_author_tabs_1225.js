const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=[];
await p.goto('http://localhost:8765/');
const C={ur:['امام بخاری','امام بخاری و صححہ البانی'],hi:['इमाम बुख़ारी','इमाम बुख़ारी व सहहहु अल्बानी'],bn:['ইমাম বুখারী','ইমাম বুখারী; আলবানী কর্তৃক সহীহকৃত']};
for(const u of Object.keys(C)){await p.evaluate(u=>{localStorage.setItem('lang',u);localStorage.setItem('ui',u)},u);await p.goto('http://localhost:8765/#/s/adab/1');await p.reload();await p.reload();await p.waitForTimeout(4500);
await p.evaluate(u=>{document.documentElement.dataset.u=u},u);const t=await p.evaluate(()=>[...document.querySelectorAll('.trwrap')].map(w=>[...w.querySelectorAll(':scope > .trrow > .trtabs > .trbtn')].filter(x=>x.lang===document.documentElement.dataset.u).map(x=>x.textContent)));
if(!t.length){bad.push(u+' no tabs');continue}
const dbl=t.filter(x=>x.length===2),sgl=t.filter(x=>x.length===1);
if(!dbl.length||dbl.some(x=>x[0]!==C[u][0]||x[1]!==C[u][1]))bad.push(u+' double tabs wrong '+JSON.stringify(dbl[0]));
if(u==='ur'||true){if(!sgl.length||sgl.some(x=>x[0]!==C[u][0]))bad.push('ur single tabs wrong '+JSON.stringify(t.slice(0,8)));
 if(t.length-dbl.length-sgl.length)bad.push('other tab counts');if(u==='ur'&&(sgl.length<5||dbl.length<5))bad.push('counts '+sgl.length+'/'+dbl.length);}
if(t.some(x=>x.some(y=>/Arshad|ارشد|منیب|Munib/.test(y))))bad.push(u+' translator name left');}
console.log(bad.length?'FAIL '+bad.join('\n'):'ok adab author tabs');await b.close();process.exit(bad.length?1:0)})()
