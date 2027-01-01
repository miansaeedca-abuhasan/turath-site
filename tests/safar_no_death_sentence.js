const s=require('./_safar').raw();let bad=0;
for(const r of [/اس لیے یہاں وفات درج نہیں/,/حیات ہیں حفظہ اللہ/,/no death entry/,/so his death is recorded/,/اس لیے وفات درج کی گئی/]){const f=r.test(s);console.log((f?'FAIL ':'ok ')+r);if(f)bad=1}
JSON.parse(s);process.exit(bad)
