// owner 24-12-2026: Mustadrak – Dhahabi note is a footnote (mark + box), not glued into the text; Urdu note has no stray hadith number
const fs=require('fs'),assert=require('assert');
let ar=0,glued=0,ur=0;
for(const f of fs.readdirSync('coll')){
 if(/^hakim_ar_/.test(f)){const s=fs.readFileSync('coll/'+f,'utf8');glued+=(s.match(/\[التعليق - من تلخيص الذهبي\]/g)||[]).length;ar+=(s.match(/"fn":"\(1\) من تلخيص الذهبي/g)||[]).length}
 if(/^hakim_ur_/.test(f)){const s=fs.readFileSync('coll/'+f,'utf8');ur+=(s.match(/تعلیق \(تلخیص الذہبی سے\):\s*[0-9٠-٩۰-۹]+\s*-/g)||[]).length}}
assert.strictEqual(glued,0);assert(ar>5000,'fn rows '+ar);assert.strictEqual(ur,0);console.log('ok');
