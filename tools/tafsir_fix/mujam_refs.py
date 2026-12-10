#!/usr/bin/env python3
# owner 09-12-2026: verse references «(النور: ٦٣)» in the Urdu Mu'jam books -> «[سورۃ: ۶۳]» (same fixed style as everywhere). Only a bracket whose name is a real surah and whose number is a valid ayah.
# usage: python3 tools/tafsir_fix/mujam_refs.py [--dry] [key ...]   (then tools/rehash.py, sw.js bump)
import re,sys,json,os,glob,hashlib,datetime,collections
HERE=os.path.dirname(os.path.abspath(__file__))
sys.argv_save=sys.argv
src=open(os.path.join(HERE,'noor_refs.py'),encoding='utf8').read()
exec(src[:src.index("if __name__=='__main__':")])
RG=re.compile(r'\(\s*([^()\n:：\d]{2,25}?)\s*[:：]\s*('+NUM+r'(?:\s*[-–،,]\s*'+NUM+r')*)\s*\)')
def cv(m):
    i=lk(m.group(1).strip())
    if not i:return m.group(0)
    nums=[toint(x) for x in re.findall(NUM,m.group(2))]
    if any(x<1 or x>AYC[i-1] for x in nums):return m.group(0)
    body=re.sub(r'\s*[-–]\s*','-',m.group(2));body=re.sub(r'\s*[،,]\s*','، ',body)
    ST['ok']+=1;return '['+sname(i)+': '+body.translate(UD)+']'
def fx(t):return RG.sub(cv,t)
if __name__=='__main__':
    keys=[a for a in sys.argv[1:] if not a.startswith('--')] or ['mujamawsat','mujamsaghir']
    idx=open('coll/index.js',encoding='utf8').read();off=json.load(open('offline.json',encoding='utf8'))
    for k in keys:
        for f in sorted(glob.glob('coll/%s_ur_*.js'%k)):
            t=open(f,encoding='utf8').read();a=t.index('[[');b=t.rindex(']]')+2
            rows=json.loads(t[a:b]);ch=0
            for r in rows:
                for j in range(1,len(r)):
                    if isinstance(r[j],str):
                        n=fx(r[j])
                        if n!=r[j]:r[j]=n;ch+=1
                    elif isinstance(r[j],dict):
                        for kk,vv in list(r[j].items()):
                            if isinstance(vv,str) and kk!='k':
                                n=fx(vv)
                                if n!=vv:r[j][kk]=n;ch+=1
            if ch and not DRY:
                t2=t[:a]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+t[b:]
                h=hashlib.md5(t2.encode()).hexdigest();fn=os.path.basename(f);nf=re.sub(r'_[0-9a-f]{6}\.js$','_'+h[:6]+'.js',fn)
                open('coll/'+nf,'w',encoding='utf8').write(t2)
                if nf!=fn:os.remove(f)
                idx=idx.replace(fn,nf)
                for g in off['groups']:
                    for x in g['f']:
                        if x[0]=='coll/'+fn:g['b']+=len(t2.encode())-x[3];x[0]=x[2]='coll/'+nf;x[1]=h[:10];x[3]=len(t2.encode())
    # registry intro / sub text
    idx=fx(idx) if False else idx
    if not DRY:
        open('coll/index.js','w',encoding='utf8').write(idx);off['v']=datetime.datetime.now(datetime.UTC).strftime('%Y%m%d%H%M')
        open('offline.json','w',encoding='utf8').write(json.dumps(off,ensure_ascii=False,separators=(',',':')))
    print(dict(ST))
