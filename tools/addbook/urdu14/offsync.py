#!/usr/bin/env python3
"""offline.json group c_<key>: make its _ur_/_hi_ entries equal to the registry files. usage: offsync.py key..."""
import json,os,sys,hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
s=open('coll/index.js',encoding='utf8').read();R={x['key']:x for x in json.loads(s[s.index('(')+1:s.rindex(')')])}
o=json.load(open('offline.json',encoding='utf8'));G={g['id']:g for g in o['groups']}
for k in sys.argv[1:]:
    g=G.get('c_'+k)
    if not g:print('no group',k);continue
    g['f']=[f for f in g['f'] if '_ur_' not in f[0] and '_hi_' not in f[0]]
    for l in ('ur','hi'):
        for f in R[k]['files'].get(l,[]):
            d=open('coll/'+f[2],'rb').read();g['f'].append(['coll/'+f[2],hashlib.md5(d).hexdigest()[:10],'coll/'+f[2],len(d)])
    g['b']=sum(f[3] for f in g['f'])
open('offline.json','w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
