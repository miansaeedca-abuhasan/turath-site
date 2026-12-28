// owner 28-12-2026: more interface languages (texts in tools/ui_new/txt/<code>.txt). Each: strings shown, in the picker in order, dir right.
const {chromium}=require('playwright');const fs=require('fs');
const CODES=['it','nl','ja','zh','ko','vi','th','az','kk','sq','fil','tg','so','jv','ha','tt','tk','kmr','ckb','ug','sd','ml','mr','te','kn','as','my','si','wo','ce'];const RTL=['ckb','ug','sd'];
(async()=>{const b=await chromium.launch();let bad=0;
for(const c of CODES){
 const lines=fs.readFileSync('tools/ui_new/txt/'+c+'.txt','utf8').split('\n');if(lines[lines.length-1]==='')lines.pop();
 if(lines.length!==314){console.log('FAIL',c,'lines',lines.length);bad++;continue}
 const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.addInitScript(([c])=>{try{localStorage.ui=c;localStorage.newsSeen='20261228f';localStorage.rptnote_en=1;localStorage.rptnote_ur=1}catch(e){}},[c]);
 await p.goto('http://localhost:8765/#/');await p.waitForTimeout(2500);
 const r=await p.evaluate(c=>({ui:ui,k0:T('kSearch'),k313:T('quizT'),dir:document.documentElement.dir,lang:document.documentElement.lang,inList:UI_LANGS.map(x=>x[0]),ord:UI_LANGS.slice(0,4).map(x=>x[0]).join()}),c);
 if(r.k0!==lines[0]||r.k313!==lines[313]){console.log('FAIL',c,'strings',r.k0,'|',r.k313);bad++}
 if(!r.inList.includes(c)){console.log('FAIL',c,'not in picker');bad++}
 if(r.ord!=='ar,ur,rur,en'){console.log('FAIL order',r.ord);bad++}
 if(r.dir!==(RTL.includes(c)?'rtl':'ltr')){console.log('FAIL',c,'dir',r.dir);bad++}
 if(errs.length){console.log('FAIL',c,'errors',errs[0]);bad++}
 await p.close()}
await b.close();console.log(bad?'FAILED':'OK');process.exit(bad?1:0)})();
