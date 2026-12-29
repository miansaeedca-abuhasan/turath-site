const {chromium}=require('playwright'),fs=require('fs');
const src=fs.readFileSync(__dirname+'/../index.html','utf8').match(/function hlHits[\s\S]*?\n  }\n/)[0];
(async()=>{const b=await chromium.launch(),p=await b.newPage();
await p.setContent('<div id=c><div class="mt ar">قال: مَاتَ الْيَوْمَ حِبُّ رَسُولِ اللَّهِ ﷺ فَابْكُوا ثم كلام آخر</div></div>');
const n=await p.evaluate(s=>{eval(s+';window.H=hlHits');H(document.getElementById('c'),['مات','اليوم','حب','فابكوا'],false);return [...document.querySelectorAll('mark.qhit')].map(m=>m.textContent)},src);
console.log(JSON.stringify(n));
if(n.length!==4||!/مَاتَ/.test(n[0])||!/فَابْكُوا/.test(n[3])){console.log('FAIL');process.exit(1)}
console.log('OK');await b.close();})();
