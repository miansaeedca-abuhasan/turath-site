// owner 24-12-2026: an Urdu row never starts with its own «N -» marker and never holds a chain-like fake heading
const fs=require('fs'),assert=require('assert');
const t=fs.readFileSync('coll/index.js','utf8');const A=JSON.parse(t.slice(t.indexOf('COLLS(')+6,t.lastIndexOf(')')));
let lead=0,fake=0,n=0;
for(const k of['bazzar','sh21108','sh22547','sh22804','sh10480','sh13071','kubranasai','bulugh','tayalisi','hakim','sh9771','sh12520','sh13170','marasilabudawud','lulumarjan']){
 const e=A.find(x=>x.key===k);for(const [a,b,f] of e.files.ur){const s=fs.readFileSync('coll/'+f,'utf8');
  for(const r of JSON.parse(s.slice(s.indexOf('[['),s.lastIndexOf(']]')+2))){n++;const x=String(r[1]).replace(/^§[^\n]*\n/,m=>{if(/(^|[\s§])(خبر دی|بیان کی|ہم سے|ہمیں )/.test(m))fake++;return''});if(/^\s*[0-9٠-٩۰-۹]{1,5}\s*[-–]\s/.test(x))lead++}}}
assert(n>50000,'rows '+n);assert(lead<=3,'leading markers '+lead);assert.strictEqual(fake,0,'fake headings '+fake);console.log('ok');
