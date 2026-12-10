#!/usr/bin/env python3
# owner 09-12-2026: takhrij lines of the Urdu Mu'jam books mixed Arabic-letter titles (المعجم الكبير, ي ك ة ى) with Urdu-letter titles -> two fonts. Everything in the takhrij (field k) is written with Urdu letter shapes and Urdu digits.
import re,json,glob,hashlib,os,datetime,sys
M=str.maketrans({'ي':'ی','ى':'ی','ك':'ک','ة':'ۃ','٠':'۰','١':'۱','٢':'۲','٣':'۳','٤':'۴','٥':'۵','٦':'۶','٧':'۷','٨':'۸','٩':'۹','ە':'ہ'})
DRY='--dry' in sys.argv
idx=open('coll/index.js',encoding='utf8').read();off=json.load(open('offline.json',encoding='utf8'));n=0
for k in ['mujamawsat','mujamsaghir']:
    for f in sorted(glob.glob('coll/%s_ur_*.js'%k)):
        t=open(f,encoding='utf8').read();a=t.index('[[');b=t.rindex(']]')+2;rows=json.loads(t[a:b]);ch=0
        for r in rows:
            if len(r)>3 and isinstance(r[3],dict) and isinstance(r[3].get('k'),str):
                v=r[3]['k'].translate(M)
                if v!=r[3]['k']:r[3]['k']=v;ch+=1
        n+=ch
        if ch and not DRY:
            t2=t[:a]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+t[b:]
            h=hashlib.md5(t2.encode()).hexdigest();fn=os.path.basename(f);nf=re.sub(r'_[0-9a-f]{6}\.js$','_'+h[:6]+'.js',fn)
            open('coll/'+nf,'w',encoding='utf8').write(t2)
            if nf!=fn:os.remove(f)
            idx=idx.replace(fn,nf)
            for g in off['groups']:
                for x in g['f']:
                    if x[0]=='coll/'+fn:g['b']+=len(t2.encode())-x[3];x[0]=x[2]='coll/'+nf;x[1]=h[:10];x[3]=len(t2.encode())
if not DRY:
    open('coll/index.js','w',encoding='utf8').write(idx);off['v']=datetime.datetime.now(datetime.UTC).strftime('%Y%m%d%H%M')
    open('offline.json','w',encoding='utf8').write(json.dumps(off,ensure_ascii=False,separators=(',',':')))
print('rows changed',n)
