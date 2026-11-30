// Salaf (siyar): every person is ONE box (never separate cards, no foreign heading); the detailed biographies
// (tools/salaf/bio) are one row with ✦-headed parts + footnotes; a name search lists the person first.
const {chromium}=require('playwright');let bad=0;const ck=(c,m)=>{if(!c){bad++;console.log('FAIL',m)}};
const fs=require('fs');const S=fs.readFileSync('coll/index.js','utf8'),L=JSON.parse(S.slice(S.indexOf('(')+1,S.lastIndexOf(')')));
const e=L.find(x=>x.key==='siyar');
const rd=(lg)=>{let o=[];for(const f of e.files[lg]){const t=fs.readFileSync('coll/'+f[2],'utf8');o=o.concat(JSON.parse(t.slice(t.indexOf('",[')+2,t.lastIndexOf(')'))))}return o};
const ar=rd('ar'),ur=rd('ur');
ck(ar.length===e.count&&ur.length===e.count&&e.kind.length===e.count,'row counts equal');
ck(ar.every((r,i)=>r[0]===i+1)&&ur.every((r,i)=>r[0]===i+1),'rows contiguous');
const secOf=n=>e.sections.find(x=>x[0]===n);const u=ur[secOf(57)[2]-1],a=ar[secOf(57)[2]-1];
ck(u[1].startsWith('§شخصیت کا خلاصہ')&&(u[1].match(/^§/gm)||[]).length>=10,'Uways row: header card + headed parts');
ck(u[3]&&u[3].fn&&/^\(1\) /m.test(u[3].fn)&&(u[1].match(/\(\d{1,2}\)/g)||[]).length===(u[3].fn.match(/^\(\d+\) /gm)||[]).length,'footnote marks = notes');
ck(!/[A-Za-z]{2}/.test(u[1]+u[3].fn),'no Latin letters');
ck(a[1].split('\n').length>=5&&/^مصدر: سیر/.test(a[2]),'Arabic source paragraphs + label');
ck(!/\{\{|\}\}|\x01|\x02/.test(u[1]+u[3].fn),'no build placeholders');
const sec=secOf(57);ck(sec[2]===sec[3]&&sec[1].includes('اویس'),'section 57 = the one row');
{const s=secOf(908),m=ur[s[2]-1];ck(s[2]===s[3]&&s[1].includes('مدینی'),'section 908 = the one row');ck(m[1].startsWith('§شخصیت کا خلاصہ')&&(m[1].match(/^§/gm)||[]).length>=9,'Ibn al-Madini: header card + headed parts');ck(m[3]&&m[3].fn&&(m[1].match(/\(\d{1,2}\)/g)||[]).length===(m[3].fn.match(/^\(\d+\) /gm)||[]).length,'Ibn al-Madini: marks = notes');ck(!/[A-Za-z]{2}|\{\{|\}\}/.test(m[1]+m[3].fn),'Ibn al-Madini: no Latin/placeholders');const am=ar[s[2]-1];ck(/^مصدر: سیر/.test(am[2])&&am[1].length>5000,'Ibn al-Madini Arabic row');}
{const s=secOf(909),m=ur[s[2]-1];ck(s[2]===s[3]&&s[1].includes('معین'),'section 909 = the one row');ck(m[1].startsWith('§شخصیت کا خلاصہ')&&(m[1].match(/^§/gm)||[]).length>=11,'Ibn Ma\'in: header card + headed parts');ck(m[3]&&m[3].fn&&(m[1].match(/\(\d{1,2}\)/g)||[]).length===(m[3].fn.match(/^\(\d+\) /gm)||[]).length,'Ibn Ma\'in: marks = notes');ck(!/[A-Za-z]{2}|\{\{|\}\}|[ﷺؓؒؑ]/.test(m[1]+m[3].fn),'Ibn Ma\'in: no Latin/placeholders/symbols');ck(/۱۱؍۷۱/.test(m[3].fn)&&/۱۱؍۹۵/.test(m[3].fn),'Ibn Ma\'in: printed volume/page notes');const am=ar[s[2]-1];ck(/^مصدر: سیر/.test(am[2])&&am[1].length>5000,'Ibn Ma\'in Arabic row');}
{const s=secOf(910),m=ur[s[2]-1];ck(s[2]===s[3]&&s[1].includes('راہویہ'),'section 910 = the one row');ck(m[1].startsWith('§شخصیت کا خلاصہ')&&(m[1].match(/^§/gm)||[]).length>=9,'Ishaq: header card + headed parts');ck(m[3]&&m[3].fn&&(m[1].match(/\(\d{1,2}\)/g)||[]).length===(m[3].fn.match(/^\(\d+\) /gm)||[]).length,'Ishaq: marks = notes');ck(!/[A-Za-z]{2}|\{\{|\}\}|[ﷺؓؒؑ]/.test(m[1]+m[3].fn),'Ishaq: no Latin/placeholders/symbols');const am=ar[s[2]-1];ck(/^مصدر: سیر/.test(am[2])&&am[1].length>5000,'Ishaq Arabic row');}
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:420,height:900}});
await pg.addInitScript(()=>{localStorage.ui='ur';localStorage.newsDay=String(new Date().toDateString())});
{const s=secOf(54),m=ur[s[2]-1];ck(s[2]===s[3]&&s[1].includes('خولانی'),'section 54 = the one row');ck(m[1].startsWith('§شخصیت کا خلاصہ')&&(m[1].match(/^§/gm)||[]).length>=9,'Abu Muslim: header card + headed parts');ck(m[3]&&m[3].fn&&(m[1].match(/\(\d{1,2}\)/g)||[]).length===(m[3].fn.match(/^\(\d+\) /gm)||[]).length,'Abu Muslim: marks = notes');ck(!/[A-Za-z]{2}|\{\{|\}\}|[ﷺؓؒؑ]/.test(m[1]+m[3].fn),'Abu Muslim: no Latin/placeholders/symbols');const am=ar[s[2]-1];ck(/^مصدر: سیر/.test(am[2])&&am[1].length>5000,'Abu Muslim Arabic row');}
{const s=secOf(56),m=ur[s[2]-1];ck(s[2]===s[3]&&s[1].includes('عامر'),'section 56 = the one row');ck(m[1].startsWith('§شخصیت کا خلاصہ')&&(m[1].match(/^§/gm)||[]).length>=9,'Amir: header card + headed parts');ck(m[3]&&m[3].fn&&(m[1].match(/\(\d{1,2}\)/g)||[]).length===(m[3].fn.match(/^\(\d+\) /gm)||[]).length,'Amir: marks = notes');ck(!/[A-Za-z]{2}|\{\{|\}\}|[ﷺؓؒؑ]/.test(m[1]+m[3].fn),'Amir: no Latin/placeholders/symbols');const am=ar[s[2]-1];ck(/^مصدر: سیر/.test(am[2])&&am[1].length>3000,'Amir Arabic row');}
{const s=secOf(66),m=ur[s[2]-1];ck(s[2]===s[3]&&s[1].includes('مسروق'),'section 66 = the one row');ck(m[1].startsWith('§شخصیت کا خلاصہ')&&(m[1].match(/^§/gm)||[]).length>=11,'Masruq: header card + headed parts');ck(m[3]&&m[3].fn&&(m[1].match(/\(\d{1,2}\)/g)||[]).length===(m[3].fn.match(/^\(\d+\) /gm)||[]).length,'Masruq: marks = notes');ck(!/[A-Za-z]{2}|\{\{|\}\}|[ﷺؓؒؑ]/.test(m[1]+m[3].fn),'Masruq: no Latin/placeholders/symbols');const am=ar[s[2]-1];ck(/^مصدر: سیر/.test(am[2])&&am[1].length>5000,'Masruq Arabic row');}
{const s=secOf(62),m=ur[s[2]-1];ck(s[2]===s[3]&&s[1].includes('اسود'),'section 62 = the one row');ck(m[1].startsWith('§شخصیت کا خلاصہ')&&(m[1].match(/^§/gm)||[]).length>=9,'Aswad: header card + headed parts');ck(m[3]&&m[3].fn&&(m[1].match(/\(\d{1,2}\)/g)||[]).length===(m[3].fn.match(/^\(\d+\) /gm)||[]).length,'Aswad: marks = notes');ck(!/[A-Za-z]{2}|\{\{|\}\}|[ﷺؓؒؑ]/.test(m[1]+m[3].fn),'Aswad: no Latin/placeholders/symbols');const am=ar[s[2]-1];ck(/^مصدر: سیر/.test(am[2])&&am[1].length>3000,'Aswad Arabic row');}
for(const no of [57,32,54,56,62,66,908,909,910]){
 await pg.goto('http://localhost:8765/index.html#/s/siyar/'+no);await pg.waitForSelector('.sbio',{timeout:30000});await pg.waitForTimeout(800);
 const r=await pg.evaluate(()=>({box:document.querySelectorAll('.sbio').length,cards:document.querySelectorAll('#list .card:not(.sbio)').length,t:document.querySelector('.sbio-t').innerText,sub:document.querySelectorAll('.sbio .subh').length,fn:document.querySelectorAll('.sbio .pfnbox').length}));
 ck(r.box===1&&r.cards===0,no+': one box, no separate cards '+JSON.stringify(r));ck(!/عمر بن خطاب/.test(r.t)||no===0,no+': title is the person ('+r.t+')');
 if(no===57)ck(r.sub>=10&&r.fn===1,'57 headings and one notes box');}
await pg.goto('http://localhost:8765/#/s/siyar');await pg.waitForFunction(()=>window.COLL&&COLL.bookSearch,null,{timeout:30000});await pg.waitForTimeout(2500);
await pg.evaluate(()=>COLL.bookSearch('siyar'));await pg.waitForSelector('.sheet input.filter');await pg.fill('.sheet input.filter','اویس قرنی');await pg.waitForSelector('.sheet .sbio-hit',{timeout:60000});
const h=await pg.evaluate(()=>[...document.querySelectorAll('.sheet .sbio-hit .sbio-t')].map(x=>x.innerText));
ck(/اویس قرنی/.test(h[0]||''),'search: the person first: '+h.join(' | '));ck(new Set(h).size===h.length,'search: one box per person');
await br.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
