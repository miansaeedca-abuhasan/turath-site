// Hayat as-Sahaba: Urdu + English + Arabic (owner 28-12-2026)
const fs=require('fs'),{chromium}=require('playwright');
const reg=fs.readFileSync(__dirname+'/../coll/index.js','utf8'),A=JSON.parse(reg.slice(reg.indexOf('COLLS(')+6,reg.lastIndexOf(')')));
const bad=[];const K=k=>A.find(e=>e.key===k);
const exp={hayatussahabaur:['ur',873,49],hayatussahabaen:['en',2751,23]};
for(const [k,[l,n,s]] of Object.entries(exp)){const e=K(k);if(!e){bad.push('missing '+k);continue}
 if(e.count!==n)bad.push(k+' count '+e.count);if(e.sections.length!==s)bad.push(k+' sections '+e.sections.length);
 if(e.vols.length!==3)bad.push(k+' vols');
 let last=0;for(const sec of e.sections){if(sec[2]!==last+1)bad.push(k+' gap at sec '+sec[0]);last=sec[3]}
 if(last!==n)bad.push(k+' sections end '+last);
 let rows=0,txt='';for(const f of e.files[l]){const t=fs.readFileSync(__dirname+'/../coll/'+f[2],'utf8');txt+=t;rows+=JSON.parse(t.slice(t.indexOf(',[[')+1,t.lastIndexOf(')'))).length}
 if(rows!==n)bad.push(k+' rows '+rows);
 if(/[➀-➉①-⑳]/.test(txt))bad.push(k+' stray mark glyphs');
 if(l==='ur'&&/[”“]/.test(txt))bad.push('ur quotes');}
// owner's corrected notes file 28-12-2026
{const e=K('hayatussahabaur');let all='';for(const f of e.files.ur)all+=fs.readFileSync(__dirname+'/../coll/'+f[2],'utf8');
 const i=all.indexOf('خالد بن سعید بن العاص رضی اللہ عنہ کو دعوت دینا');const seg=all.slice(i,all.indexOf('"fn":',i)+900);
 if((seg.slice(0,seg.indexOf('"fn":')).match(/ \(\d\)/g)||[]).length!==4)bad.push('khalid marks');
 if(!/\(4\) اخرجہ الحاکم \(ج ۳ ص ۳۴۹\)/.test(seg))bad.push('khalid note 4');
 const en=K('hayatussahabaen');let ea='';for(const f of en.files.en)ea+=fs.readFileSync(__dirname+'/../coll/'+f[2],'utf8');
 if(!ea.includes('No one can then set matters right.\\"(1)"'))bad.push('english dissension mark')}
const ar=K('sh8528');if(!ar||ar.count<7000)bad.push('sh8528 missing');
const sk=fs.readFileSync(__dirname+'/../index.html','utf8');
if(!/sahaba:\[[^\]]*'hayatussahabaur','hayatussahabaen'[^\]]*'sh8528'/.test(sk))bad.push('not in Sahaba folder');
(async()=>{const b=await chromium.launch(),p=await b.newPage();
for(const k of ['hayatussahabaur','hayatussahabaen']){await p.goto('http://localhost:8765/index.html#/s/'+k+'/2');await p.waitForTimeout(3500);
 const t=await p.evaluate(()=>document.body.innerText);if(t.length<800)bad.push(k+' reader empty')}
await b.close();console.log(bad.length?'FAIL '+bad.join(' | '):'OK')})();
