#!/usr/bin/env python3
# Tafsir Noor al-Huda: per-para contents data (owner 01-12-2026): coll/ntoc/tafsirnoor_<para>_<md5>.js = NOORTOC(para,[[heading,page,rowId|0],...])
# entries come from the printed Fehrist (fehrist.json); rowId = the site row the entry was aligned to (same alignment as the page labels); 0 = no sure row.
import json,re,subprocess,hashlib,os,difflib
D='tools/pages/noor';ent={int(k):v for k,v in json.load(open(D+'/fehrist.json')).items()}
src=open(D+'/build.py',encoding='utf8').read()
js=src[src.index("js=r'''")+7:src.index("'''",src.index("js=r'''")+7)]
d=json.loads(subprocess.check_output(['node','-e',js]));rows=d['rows'];secs=d['secs']
exec(src[src.index('def norm'):src.index('R_=[]')])
os.makedirs('coll/ntoc',exist_ok=True)
for f in os.listdir('coll/ntoc'):
    if f.startswith('tafsirnoor_'):os.remove('coll/ntoc/'+f)
files=[];tot=link=0
for p in range(1,31):
    v=(p+1)//2;a,b=secs[p-1][2],secs[p-1][3]
    R=[r for r in rows if a<=r[0]<=b];Ep=[e for e in ent[v] if e[0]==p];al=align(R,Ep)
    inv={j:R[i][0] for i,j in al.items()}
    L=[[e[1].strip(),e[2],inv.get(j,0)] for j,e in enumerate(Ep)]
    tot+=len(L);link+=sum(1 for x in L if x[2])
    body='NOORTOC(%d,%s)'%(p,json.dumps(L,ensure_ascii=False,separators=(',',':')))
    h=hashlib.md5(body.encode()).hexdigest()[:6];fn='tafsirnoor_%d_%s.js'%(p,h)
    open('coll/ntoc/'+fn,'w',encoding='utf8').write(body);files.append(fn)
print('entries',tot,'linked',link)
idx=open('coll/index.js',encoding='utf8').read();j=json.loads(idx[idx.index('(')+1:idx.rindex(')')])
for x in j:
    if x['key']=='tafsirnoor':x['toc']=files
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(j,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json',encoding='utf8'))
g=[g for g in o['groups'] if g['id']=='c_tafsirnoor'][0];g['f']=[f for f in g['f'] if '/ntoc/' not in f[0]]
for fn in files:
    q='coll/ntoc/'+fn;g['f'].append([q,hashlib.md5(open(q,'rb').read()).hexdigest()[:10],q,os.path.getsize(q)])
g['b']=sum(f[3] for f in g['f'])
open('offline.json','w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
