#!/usr/bin/env python3
"""owner 15-12-2026: takhrij of the Jami-derived sub-books (seerah fazail fitan) ends with «).» ; a closing bracket that was stored as «(» is repaired."""
import json,re,glob,os,sys,hashlib,datetime
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
KEYS=sys.argv[1:] or ['seerah','fazail','fitan']
DG='0-9٠-٩۰-۹'
def fix(t):
    if not isinstance(t,str) or not t.strip():return t
    tail=re.search(r'[\s]*$',t).group(0);core=t[:len(t)-len(tail)]
    m=re.search(r'(['+DG+r'])\((\.?)$',core)
    if m:return core[:m.start()]+m.group(1)+').'+tail
    if core.endswith(')'):
        return core+('.'+tail if '' not in tail else tail+'.')
    return t
if __name__=='__main__':
    idx=open('coll/index.js',encoding='utf8').read();off=json.load(open('offline.json',encoding='utf8'));tot=0
    live=set(re.findall(r'"([a-z0-9_]+_[a-z]{2}_\d+_[0-9a-f]{6}\.js)"',idx))
    for key in KEYS:
        for f in sorted(glob.glob(f'coll/{key}_*_*.js')):
            fn=os.path.basename(f)
            if fn not in live or not re.match(rf'{key}_[a-z]{{2}}_\d+_',fn):continue
            t=open(f,encoding='utf8').read();a=t.index('[[');b=t.rindex(']]')+2;rows=json.loads(t[a:b]);ch=0
            for r in rows:
                if len(r)>2 and isinstance(r[2],str) and re.search(r'\(['+DG+']',r[2]):
                    n=fix(r[2])
                    if n!=r[2]:r[2]=n;ch+=1
            if not ch:continue
            tot+=ch;t2=t[:a]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+t[b:]
            h=hashlib.md5(t2.encode()).hexdigest();nf=re.sub(r'_[0-9a-f]{6}\.js$','_'+h[:6]+'.js',fn)
            open('coll/'+nf,'w',encoding='utf8').write(t2)
            if nf!=fn:os.remove(f)
            idx=idx.replace(fn,nf)
            for g in off['groups']:
                for x in g['f']:
                    if x[0]=='coll/'+fn:g['b']+=len(t2.encode())-x[3];x[0]=x[2]='coll/'+nf;x[1]=h[:10];x[3]=len(t2.encode())
    open('coll/index.js','w',encoding='utf8').write(idx);off['v']=datetime.datetime.now(datetime.UTC).strftime('%Y%m%d%H%M')
    open('offline.json','w',encoding='utf8').write(json.dumps(off,ensure_ascii=False,separators=(',',':')))
    print('fixed',tot)
