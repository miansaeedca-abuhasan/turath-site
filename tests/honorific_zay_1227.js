const fs=require('fs');let bad=0;
const chk=(f,re,why)=>{if(re.test(fs.readFileSync(f,'utf8'))){console.log('FAIL',f,why);bad=1}};
for(let i=1;i<=8;i++){chk('data/ne'+i+'.js',/रदियल्लाहु|रमदान|वुदू/,'ne');chk('data/hi'+i+'.js',/रदियल्लाहु/,'hi');chk('data/gu'+i+'.js',/રદિયલ્લાહુ/,'gu')}
chk('data/ne1.js',/^(?![\s\S]*रजियल्लाहु)/,'ne has no रजियल्लाहु');
for(const f of fs.readdirSync('coll'))if(/_(ne|hi|gu)_\d+_/.test(f))chk('coll/'+f,/रदियल्लाहु|રદિયલ્લાહુ/,'coll');
const R=(l,re,why)=>{let t='';for(let i=1;i<=8;i++)t+=fs.readFileSync('data/'+l+i+'.js','utf8');if(re.test(t)){console.log('FAIL',l,why);bad=1}};
R('ne',/वसल्लम (ले|लाई|बाट)(?![\u0900-\u097f])/,'glued suffix');R('kmr',/\bfedl|\bfadl|\bqadî\b/i,'kmr spelling');R('uz',/al-fadl\b/i,'uz');R('rur',/\bhadrami\b/i,'rur');R('tr',/(^|[^a-zçğıöşüâî])kazı(?![a-zçğıöşüâî])/i,'tr');R('kk',/рамадан/,'kk');
if(bad)process.exit(1);console.log('ok honorific zay')
