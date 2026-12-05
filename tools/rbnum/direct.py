import sys,json,re,collections,bisect,os,glob
HERE=os.path.dirname(os.path.abspath(__file__))
SITE='/home/claude/turath-site/'
def toks(s):
    s=re.sub('<[^>]+>','',s);s=re.sub('[ً-ْٰـ]','',s)
    s=s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه')
    return re.findall(r'[ء-ي]+',s)
def site_rows(C,key):
    rows=[]
    for s,e,fn in C[key]['files']['ar']:
        t=open(SITE+'coll/'+fn,encoding='utf8').read()
        i=t.index('[[');j=t.rindex(']])')
        rows+=json.loads(t[i:j+2])
    return rows
def grams(w,k=5):return [' '.join(w[i:i+k]) for i in range(len(w)-k+1)]
def align(ents,rows,k=5):
    """ents [(printed,text)], rows [(id,text)] -> chain [(printed,rowid)] monotone"""
    inv=collections.defaultdict(list)
    for j,rw in enumerate(rows):
        rid,t=rw[0],rw[1]
        for g in set(grams(toks(t),k)):inv[g].append(j)
    pts=[]
    for n,t in ents:
        v=collections.Counter()
        for g in set(grams(toks(t),k)):
            s=inv.get(g)
            if s and len(s)<=2:
                for j in s:v[j]+=1
        if v:
            j,c=v.most_common(1)[0]
            if c>=2:pts.append((n,rows[j][0],c))
    tails=[];idx=[];prev=[-1]*len(pts)
    for i,(n,r,c) in enumerate(pts):
        kk=bisect.bisect_right(tails,r)
        if kk==len(tails):tails.append(r);idx.append(i)
        else:tails[kk]=r;idx[kk]=i
        prev[i]=idx[kk-1] if kk else -1
    ch=[];x=idx[-1] if idx else -1
    while x!=-1:ch.append(pts[x]);x=prev[x]
    return ch[::-1],len(pts)
