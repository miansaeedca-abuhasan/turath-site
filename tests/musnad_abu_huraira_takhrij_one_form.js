const fs=require('fs');process.chdir(__dirname+'/..');let bad=0,n=0;
for(const f of fs.readdirSync('coll').filter(f=>/^musnadabuhurairaur_ur_\d+_/.test(f))){const s=fs.readFileSync('coll/'+f,'utf8');const j=JSON.parse(s.slice(s.indexOf(',[[')+1,s.lastIndexOf(')')));
for(const r of j){const k=r[3]&&r[3].k;if(!k)continue;n++;if(/كتاب\s(?!السنة)|حديث\s*:|[^\d(]:\s*\d/.test(k.replace(/۔.*$/,''))){bad++;console.log('LONG',r[0],k.slice(0,120))}}}
if(bad){console.log('FAIL',bad);process.exit(1)}console.log('OK',n,'takhrij in one form «book (number)»')
