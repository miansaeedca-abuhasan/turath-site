import sys,json,re,collections,bisect,os
sys.path.insert(0,'/tmp/amw');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ident import *
def vote_map(ents,bidx):
    """-> list of (printed, row, votes) for entries with a confident row, monotone chain in row."""
    pts=[]
    for n,t in ents:
        v=collections.Counter()
        for w in set(toks(t)):
            d=allpos(w).get(bidx)
            if d and len(d)<=4:
                for x in d:v[x]+=1
        if v:
            r,c=v.most_common(1)[0]
            if c>=2 or len(toks(t))<8:pts.append((n,int(r),c))
    # LIS on rows
    tails=[];idx=[];prev=[-1]*len(pts)
    for i,(n,r,c) in enumerate(pts):
        k=bisect.bisect_right(tails,r)
        if k==len(tails):tails.append(r);idx.append(i)
        else:tails[k]=r;idx[k]=i
        prev[i]=idx[k-1] if k else -1
    ch=[];k=idx[-1] if idx else -1
    while k!=-1:ch.append(pts[k]);k=prev[k]
    return ch[::-1],len(pts)
def an_of(c):
    a=c.get('an');
    if not a:return lambda r:r
    runs=a.get('_r') if isinstance(a,dict) else None
    if runs is None:return lambda r:r
    def f(r):
        for s,p,l in runs:
            if s<=r<s+l:return p+(r-s)
        return None
    return f
if __name__=='__main__':
    t=open('/home/claude/turath-site/coll/index.js',encoding='utf8').read()
    C={c['key']:c for c in json.loads(t[t.index('COLLS(')+6:t.rindex(')')])}
    d=json.load(open('/tmp/rbn/ident.json'));res={}
    for nm,v in d.items():
        if not v:continue
        key=v[0][0]
        if not key.startswith('sh') or key not in C:continue
        e=json.load(open('/tmp/rbn/'+nm+'.json'));b=BOOKS.index(key)
        ch,tot=vote_map(e,b);f=an_of(C[key])
        mis=sum(1 for n,r,c in ch if f(r)!=n)
        res[key]=(nm,len(e),len(ch),mis,C[key]['count'])
        print(key,nm[-12:],'entries',len(e),'mapped',len(ch),'mismatch',mis,'rows',C[key]['count'],flush=True)
    json.dump(res,open('/tmp/rbn/shres.json','w'))
