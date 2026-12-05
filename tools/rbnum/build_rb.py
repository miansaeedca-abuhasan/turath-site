"""python3 build_rb.py  -> idb/pn/<bid>.js for the library (R2) books that have an EPUB with printed numbers"""
import sys,os,json,re;sys.path.insert(0,'.')
from mapper import *
SITE='/home/claude/turath-site/'
t=open(SITE+'idb/rcat.js',encoding='utf8').read();CAT={r[0]:r for r in json.loads(t[t.index('(')+1:t.rindex(')')])['b']}
d=json.load(open('/tmp/rbn/ident.json'))
try:
    for k,(num,v) in json.load(open('/tmp/rbn/ident_new.json')).items():
        if num and v:d[k]=v
except Exception:pass
os.makedirs(SITE+'idb/pn',exist_ok=True);rep={}
for nm,v in d.items():
    if not v or not re.match(r'rb\d+$',v[0][0]):continue
    bid=int(v[0][0][2:]);cnt=CAT[bid][4]
    if os.path.exists(SITE+'idb/pn/%d.js'%bid) and not os.environ.get('REDO'):continue
    e=json.load(open('/tmp/rbn/'+nm+'.json'))
    ch,tot=vote_map(e,BOOKS.index('rb%d'%bid))
    per={}
    for n,r,c in ch:per.setdefault(r,[]).append(n)
    arr=[0]*(cnt+1)
    for r,ns in per.items():
        if 1<=r<=cnt:arr[r]=[min(ns),max(ns)] if len(ns)>1 and max(ns)-min(ns)<=len(ns)+2 else min(ns)
    # fill gaps only when the numbers run exactly in step with the rows
    known=[r for r in range(1,cnt+1) if arr[r]]
    filled=0
    for a,b in zip(known,known[1:]):
        pa=arr[a][1] if isinstance(arr[a],list) else arr[a];pb=arr[b][0] if isinstance(arr[b],list) else arr[b]
        if b-a>1 and pb-pa==b-a:
            for r in range(a+1,b):arr[r]=pa+(r-a);filled+=1
    cov=sum(1 for r in range(1,cnt+1) if arr[r])
    rep[bid]=(nm,CAT[bid][1][:30],cnt,len(e),cov,filled)
    if cov<0.8*cnt:print('skip (coverage too low)',bid,cov,cnt);continue
    open(SITE+'idb/pn/%d.js'%bid,'w').write('RBPN(%d,%s);'%(bid,json.dumps(arr[1:],separators=(',',':'))))
    print(bid,rep[bid],flush=True)
json.dump(rep,open('/tmp/rbn/rb_rep.json','w'),ensure_ascii=False)
