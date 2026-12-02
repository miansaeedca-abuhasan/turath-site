// owner 01-12-2026: the Urdu translation of Imam Tabrizi's muqaddima in Anwar al-Masabih has Urdu letter shapes (typed with Arabic ي ك ه it showed in the Arabic font)
const fs=require('fs');const s=fs.readFileSync('coll/index.js','utf8');
const i=s.indexOf('"key":"anwarmasabihur"');const j=s.indexOf('intro":',i)+7;
let d=0,k=j;for(;k<s.length;k++){if(s[k]=='[')d++;if(s[k]==']'){d--;if(!d){k++;break}}}
const intro=JSON.parse(s.slice(j,k));let bad=0;const t=(c,m)=>{if(!c){console.log('FAIL',m);bad++}};
const it=intro.find(x=>/تبريزي/.test(x[0].replace(/[ً-ْ]/g,'')));t(it&&it[1].length===9,'9 paragraphs');
t(/مقدمہ امام تبریزی/.test(it[1][3]),'heading');const urd=it[1].slice(4,8);
urd.forEach((p,n)=>{const y=(p.match(/[يك]/g)||[]).length,u=(p.match(/[ٹڈڑںےہھیکگچپژۃ]/g)||[]).length;t(u>p.length*0.2&&y<=8,'para '+(n+4)+' Urdu letters '+u+' arabic yeh/kaf '+y);t(!/\b(هي|هين|مين|كي|ليي)\b/.test(p),'no Arabic-letter function words '+(n+4));});
t(/ہیں/.test(urd[0])&&/اللہ ہی کے لیے/.test(urd[0]),'first sentence reads correctly');
console.log(bad?'FAILED':'OK anwar_muqaddima_urdu');process.exit(bad?1:0);
