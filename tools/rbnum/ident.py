import sys,json,re,collections,glob,os
sys.path.insert(0,'/tmp/amw');sys.path.insert(0,os.path.dirname(__file__))
from ix import *
t=open(R+'0.js',encoding='utf8').read();BOOKS=json.loads(t[t.rindex('},[')+2:t.rindex(')')])
def toks(s):
    s=re.sub('[ً-ْٰـ]','',s);return re.findall(r'[ء-ي]+',s)
def allpos(w):
    m=load(fnv(w));v=m.get(w)
    if not v:return {}
    d={}
    for part in v.split(';'):
        b,l=part.split(':');prev=0;ns=[]
        for x in l.split(','):
            if x[0]=='~':ns.append(float(x[1:]))
            else:prev+=int(x,36);ns.append(prev)
        d[int(b,36)]=ns
    return d
def identify(ents,n=40):
    step=max(1,len(ents)//n);c=collections.Counter()
    for k in range(0,len(ents),step):
        for w in set(toks(ents[k][1])):
            d=allpos(w)
            if d and 0<len(d)<=3:
                for b in d:c[b]+=1
    return [(BOOKS[b],v) for b,v in c.most_common(3)]
if __name__=='__main__':
    sv=json.load(open('/tmp/rbn/survey.json'));out={}
    for nm,v in sv.items():
        if v[0]=='ERR' or v[0]<20 or v[2]<0.3*v[1]:continue
        e=json.load(open('/tmp/rbn/'+nm+'.json'));out[nm]=identify(e)
    json.dump(out,open('/tmp/rbn/ident.json','w'),ensure_ascii=False)
    kinds=collections.Counter(re.sub(r'\d+','N',x[0][0][0]) if x else None for x in out.values());print(kinds)
