"""Assigns every JSON hadith (Gondalvi, Ansar as-Sunnah) to a site row of `tirmidhi` (or marks it as NEW: the site's Arabic lacks it).
import: from assign import assign -> (rows_of {site row index: [json index…]}, new [json index…], info)"""
import re
from align import *
tr=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
def base(num):
    m=re.match(r'\d+',num.translate(tr));return int(m.group()) if m else None
def assign(A,hs):
    pj,M=align(A,hs)
    NUM=[];prev=0
    for h in hs:
        b=base(h[3]['number']);b=prev if b is None else b;NUM.append(b);prev=b
    ids=[r[0] for r in A['rows']];S=[shingles(r[1]) for r in A['rows']];J=[shingles(h[3]['arabic']) for h in hs]
    byid={}
    for i,x in enumerate(ids):byid.setdefault(int(x) if float(x)==int(float(x)) else x,i)
    def cont(j,i):
        a,b=J[j],S[i]
        return len(a&b)/max(1,len(a))
    claim={}                                   # json -> row
    for j,(i,s) in pj.items():
        n=NUM[j]
        if abs(float(ids[i])-n)<=3 and (s>=0.5 or cont(j,i)>=0.6):claim[j]=i
    taken={}
    for j,i in claim.items():taken.setdefault(i,[]).append(j)
    new=[];info=[]
    for j in range(len(hs)):
        if j in claim:continue
        n=NUM[j]
        # a row whose id equals the number and that nobody has taken
        if n in byid and byid[n] not in taken:
            i=byid[n];claim[j]=i;taken.setdefault(i,[]).append(j);info.append(('byid',j,hs[j][3]['number'],ids[i]));continue
        # contained in a nearby row (the site merged two hadith in one row)
        best=max(((cont(j,i),i) for i in range(len(ids)) if abs(float(ids[i])-n)<=3),default=(0,None))
        if best[0]>=0.5:
            claim[j]=best[1];taken.setdefault(best[1],[]).append(j);info.append(('merged',j,hs[j][3]['number'],ids[best[1]],round(best[0],2)));continue
        new.append(j)
    rows_of={}
    for j in sorted(claim):rows_of.setdefault(claim[j],[]).append(j)
    return rows_of,new,info
if __name__=='__main__':
    A=load('ar');vols=jsons(sys.argv[1]);hs=hadiths(vols)
    rows_of,new,info=assign(A,hs)
    print('rows with hadith',len(rows_of),'of',len(A['rows']),'| json assigned',sum(map(len,rows_of.values())),'| new',len(new))
    print('multi:',[(A['rows'][i][0],[hs[j][3]['number'] for j in js]) for i,js in rows_of.items() if len(js)>1])
    print('no hadith:',[A['rows'][i][0] for i in range(len(A['rows'])) if i not in rows_of])
    print('byid/merged:',info)
    print('NEW',[hs[j][3]['number'] for j in new])
