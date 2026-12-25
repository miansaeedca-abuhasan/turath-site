// owner 22-12-2026: ﴿ ﴾ never holds an Urdu translation (only Arabic verses)
const fs=require('fs'),assert=require('assert');
const FW=new Set('اور کہ کے ہیں ہے کو سے میں نے کی وہ تم جو پر ہم اس تو کر ہو نہ بے شک یہ کا کہو کریں کیا ہوں تھا تھے گا گی گے'.split(' '));
let bad=0;
for(const f of fs.readdirSync('coll').filter(x=>/_ur_\d+_/.test(x))){
  const s=fs.readFileSync('coll/'+f,'utf8');
  for(const m of s.matchAll(/﴿([^﴿﴾\n"]{3,}?)﴾/g)){const c=m[1];if(c.trim().startsWith('’’'))continue;if((c.match(/[\u064b-\u0652\u0670]/g)||[]).length>=2)continue;
    if((c.match(/[ےںٹڈڑگپچھژ]/g)||[]).length>=2||(c.match(/[\u0600-\u06ff]+/g)||[]).filter(w=>FW.has(w)).length>=2){bad++;if(bad<4)console.log(f,c.slice(0,60));}}}
assert.strictEqual(bad,0);console.log('ok');
