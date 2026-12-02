#!/usr/bin/env python3
"""Printed volume/page of library-book rows from coll/pg labels (same decoding as COLLPG in index.html).
usage: pgrow.py <key> <row> [<row>…]  -> prints juz/page of each row and of its next row (so a range is visible)."""
import re,glob,json,sys
def load(key):
    f=glob.glob('coll/pg/%s_*.js'%key)[0];t=open(f,encoding='utf8').read()
    d=json.loads(t[t.index('{'):t.rindex('}')+1]);v=d['v'].split(',');m={};x=0;at=0
    for i in range(0,len(d['i']),2):
        for n in range(d['i'][i],d['i'][i]+d['i'][i+1]):
            q=v[at];at+=1
            if q=='x':continue
            if q:x+=int(q,36)
            m[n]=x
    return m,bool(d.get('m'))
def lab(x): return (x//100000,x%100000)
if __name__=='__main__':
    m,multi=load(sys.argv[1])
    for r in map(int,sys.argv[2:]):
        n=r+1
        while n<r+6 and n not in m:n+=1
        print(r,lab(m[r]) if r in m else None,'next',n,lab(m[n]) if n in m else None)
