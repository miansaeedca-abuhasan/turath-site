#!/usr/bin/env python3
"""tie.py <from> <to> <name words…> : prints the Tarikh al-Islam (sh12397) ENTRY (from its «N-» number to the next entry) whose name starts with the words"""
import sys,re
sys.path.insert(0,'tools/salaf')
from src import rows,norm
R={r[0]:r[1] for r in rows('sh12397')}
a,b=int(sys.argv[1]),int(sys.argv[2]);ws=' '.join(sys.argv[3:])
for i in range(a,b+1):
    t=R.get(i,'')
    for m in re.finditer(r'[٠-٩]+\s*-\s*',t):
        s=m.end()
        if norm(t[s:s+80]).startswith(norm(ws)):
            m2=re.search(r'\s[٠-٩]{1,3}\s*-\s+(?=\S)',t[s+20:])
            e=s+20+m2.start() if m2 else len(t)
            print('ROW',i,'\n',t[s:e].replace('\n',' '));print('----')
