// owner 24-12-2026: Sahih Ibn Hibban – printed number = the [N] at the end of the Arabic row; Urdu row = source entry of the same number
const assert=require('assert');
global.COLLS=a=>{global.R=a};require('../coll/index.js');
const b=R.find(x=>x.key=='ibnhibban');const AR={},UR={};
global.COLLDATA=(k,l,r)=>r.forEach(x=>(l=='ar'?AR:UR)[x[0]]=x[1]);
for(const l of['ar','ur'])for(const f of b.files[l])require('../coll/'+f[2]);
const r=b.an._r;const pn=i=>{for(const [s,p,c] of r)if(i>=s&&i<s+c)return p+i-s;return null};
let bad=0,n=0;
for(const i in AR){const m=[...AR[i].slice(-160).matchAll(/\[\s*([0-9٠-٩]+)\s*\]/g)];if(m.length&&pn(+i)!=null){n++;if(pn(+i)!=+m[m.length-1][1].replace(/[٠-٩]/g,c=>c.charCodeAt(0)-1632))bad++}}
assert(n>7000,'numbered rows '+n);assert.strictEqual(bad,0);
assert.strictEqual(pn(1),157);assert.strictEqual(pn(2),158);assert.strictEqual(pn(6),166);
assert(/عبداللہ بن محمد ازدی/.test(UR[2].slice(0,80)),'row 2 urdu');
assert(Object.keys(UR).length>7300);
console.log('ok');
