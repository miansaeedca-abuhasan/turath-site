#!/usr/bin/env python3
"""ti.py <from> <to> <word…> : print the Tarikh al-Islam (sh12397) text around the first hit of the words in rows from..to, with row id and printed vol/page"""
import sys,re
sys.path.insert(0,'tools/salaf')
from src import rows,norm
R={r[0]:r[1] for r in rows('sh12397')}
a,b=int(sys.argv[1]),int(sys.argv[2]);ws=[norm(w) for w in sys.argv[3:]]
for i in range(a,b+1):
    t=R.get(i,'');n=norm(t)
    if all(w in n for w in ws):
        m=re.search(re.escape(ws[0]),n); s=max(0,m.start()-100)
        print('ROW',i,'\n',t[s:s+2200].replace('\n',' '));print('----')
