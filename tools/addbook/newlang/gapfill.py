#!/usr/bin/env python3
"""Fill site rows that still have NO translation in language en/fr with the owner's source entries that were left unmatched.
Pairing rule (no guessing): in the stretch between two matched neighbours the number of unmatched site rows must EQUAL the number of
unmatched source entries; they are paired in order and a pair is kept only when the Arabic word sets share >= 0.8 (Jaccard, >= 0.8).
usage: gapfill.py <en|fr> <dir with the json files> [keys]"""
import sys,json,re,glob,bisect
from collections import defaultdict
sys.path.insert(0,'tools/addbook/newlang');import lib,ncl
import newlang_merge as M
def main(L,d,only=None):
    s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
    o=json.load(open('offline.json',encoding='utf-8'));tot=0
    for stem,key in M.MAP.items():
        if only and key not in only:continue
        f=(glob.glob(d+'/**/'+stem+'_'+M.LANGNAME[L]+'.json',recursive=True) or [None])[0]
        B=[x for x in A if x['key']==key]
        if not f or not B or L not in B[0].get('files',{}):continue
        B=B[0];E=json.load(open(f,encoding='utf8'))['entries']
        fn=lambda e:(lambda x:int(x[0]) if x else -1)(re.findall(r'\d+',str(e['number'])))
        nm=[fn(e) for e in E]
        if any(b<a for a,b in zip(nm,nm[1:])):E=sorted(E,key=lambda e:(fn(e)<0,fn(e)))
        ar=[];[ar.extend(M.load('coll/'+x[2])) for x in B['files']['ar']]
        P=M.gmatch(ar,E);U=set(P.values())
        for g in (lambda:M.bynum(B,ar,E),lambda:M.align(ar,E)):
            for k,j in g().items():
                if k not in P and j not in U:P[k]=j;U.add(j)
        for k,j in M.bynum2(B,ar,E,P).items():P[k]=j;U.add(j)
        for k in list(P):
            x=M.sh(ar[k][1]);y=M.sh(E[P[k]]['arabic'])
            if (not x or not y or len(x&y)/min(len(x),len(y))<0.5) and len(set(M.norm(ar[k][1]).split())&set(M.norm(E[P[k]]['arabic']).split()))/max(1,len(set(M.norm(ar[k][1]).split())|set(M.norm(E[P[k]]['arabic']).split())))<0.55:del P[k]
        cur=[];[cur.extend(M.load('coll/'+x[2])) for x in B['files'][L]];have={r[0]:r for r in cur if (r[1] or '').strip()}
        ks=sorted(P);srcpos={P[k]:k for k in P};sj=sorted(srcpos)
        grp=defaultdict(lambda:([],[]))
        for k in range(len(ar)):
            if k in P or not (ar[k][1] or '').strip() or ar[k][0] in have:continue
            i=bisect.bisect_left(ks,k);grp[(ks[i-1] if i else -1,ks[i] if i<len(ks) else len(ar))][0].append(k)
        for j in range(len(E)):
            if j in U:continue
            i=bisect.bisect_left(sj,j);grp[(srcpos[sj[i-1]] if i else -1,srcpos[sj[i]] if i<len(sj) else len(ar))][1].append(j)
        add={}
        for a,b in grp.values():
            if len(a)!=len(b) or not a:continue
            for k,j in zip(a,b):
                x=set(M.norm(ar[k][1]).split());y=set(M.norm(E[j]['arabic']).split())
                t=ncl.clean((E[j].get(M.FIELD[L]) or '').strip())
                if t and x and y and len(x&y)/len(x|y)>=0.8:add[ar[k][0]]=t
        if not add:print(key,L,0);continue
        rows=[];ids=set()
        for r in ar:
            if r[0] in have:rows.append(have[r[0]])
            elif r[0] in add:rows.append([r[0],add[r[0]]])
        for r in cur:   # keep rows of the layer that have no Arabic twin
            if r[0] not in {x[0] for x in ar}:rows.append(r)
        fl=lib.write_files(key,L,rows);B['files'][L]=[[a,b,n] for a,b,n,_,_ in fl]
        g=[x for x in o['groups'] if x['id']=='c_'+key]
        if g:
            g=g[0];g['f']=[x for x in g['f'] if not re.search(r'coll/%s_%s_'%(key,L),x[0])]+[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
        print(key,L,len(add),flush=True);tot+=len(add)
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o));print('total',tot)
if __name__=='__main__': main(sys.argv[1],sys.argv[2],sys.argv[3:] or None)
