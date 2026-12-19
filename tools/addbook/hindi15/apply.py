#!/usr/bin/env python3
"""Copies the Hindi files of build.py (run with HI_OUT / HI_PATCH) into coll/, writes registry + offline.json groups."""
import json,os,sys,shutil,hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
OUT,PATCH=sys.argv[1],sys.argv[2]
patch=json.load(open(PATCH))
s=open('coll/index.js',encoding='utf8').read();a=s.index('(')+1;b=s.rindex(')');head,tail=s[:a],s[b:]
reg=json.loads(s[a:b]);R={x['key']:x for x in reg}
o=json.load(open('offline.json',encoding='utf8'));G={g['id']:g for g in o['groups']}
for k,(files,langs) in patch.items():
    x=R[k]
    for old in x['files'].get('hi',[]):
        try:os.remove('coll/'+old[2])
        except OSError:pass
    x['files']['hi']=files;x['langs']=langs
    g=G.get('c_'+k)
    if g:g['f']=[f for f in g['f'] if '_hi_' not in f[0]]
    for f in files:
        shutil.copy(OUT+f[2],'coll/'+f[2])
        d=open('coll/'+f[2],'rb').read()
        if g:g['f'].append(['coll/'+f[2],hashlib.md5(d).hexdigest()[:10],'coll/'+f[2],len(d)])
    if g:g['b']=sum(f[3] for f in g['f'])
    print(k,len(files),'files',bool(g))
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
open('offline.json','w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
