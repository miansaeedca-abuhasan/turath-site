#!/usr/bin/env python3
"""Tarikh al-Islam (sh12397) entries: tient.entries() -> list of (start_row,end_row,number,text); usage: tient.py <start_row> <number> [maxchars] prints the numbered segments of that entry"""
import sys,re,bisect,pickle,os
sys.path.insert(0,'tools/salaf')
from src import rows
C='/tmp/tient2.pkl'
D=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
def entries():
    if os.path.exists(C): return pickle.load(open(C,'rb'))
    rs=sorted((r[0],r[1]) for r in rows('sh12397'))
    txt='';pos=[]
    for i,t in rs: pos.append((len(txt),i)); txt+=t+'\n'
    st=[p for p,_ in pos]
    ms=[(m,int(m.group(1).translate(D))) for m in re.finditer(r'(?:^|\s)([٠-٩]{1,4})\s*-\s+(?=[^\s٠-٩\-])',txt)]
    acc=[];last=0
    for m,n in ms:
        if n==1 or (last<n<=last+2 and n>0): acc.append((m,n)); last=n
    out=[]
    for k,(m,n) in enumerate(acc):
        e=acc[k+1][0].start() if k+1<len(acc) else len(txt)
        out.append((pos[bisect.bisect_right(st,m.end())-1][1],pos[bisect.bisect_right(st,max(m.end(),e-1))-1][1],n,txt[m.end():e].strip()))
    pickle.dump(out,open(C,'wb'));return out
def get(row,n):
    for a,b,k,t in entries():
        if a==row and k==n: return a,b,k,t
def segs(t): return [s.strip() for s in re.split(r'(?<=[\.\n])\s+',t) if s.strip()]
if __name__=='__main__':
    a,b,k,t=get(int(sys.argv[1]),int(sys.argv[2]));m=int(sys.argv[3]) if len(sys.argv)>3 else 300
    print('rows',a,b,'len',len(t))
    for i,s in enumerate(segs(t)): print(i,s[:m])
