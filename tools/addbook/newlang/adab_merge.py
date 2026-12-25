#!/usr/bin/env python3
"""Adds Bengali + French (Al-Adab al-Mufrad with Sahih second tab) and the Hindi Sahih second tab to the existing `adab` (owner 24-12-2026).
usage: adab_merge.py <combined zip> ; needs /tmp/adab_pairs.json (row id -> combined number, from the alignment script)."""
import json,sys,zipfile,re,hashlib
sys.path.insert(0,'tools/addbook/newlang');import lib
Z=zipfile.ZipFile(sys.argv[1]);P=json.load(open('/tmp/adab_pairs.json'))
def load(f):
    t=open(f,encoding='utf8').read();return json.loads(t[t.index('[['):t.rindex(']])')+2])
s=open('coll/index.js',encoding='utf8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
B=[x for x in A if x['key']=='adab'][0];SB=[x for x in A if x['key']=='sahihadabmufrad'][0]
def sn(e):
    v=e.get('sahih_number');return [] if not v else (v if isinstance(v,list) else [v])
out={}
for lang,fn,key in(('bn','Bengali','bengali'),('fr','French','french')):
    E={e['number']:e for e in json.loads(Z.read('Al_Adab_Al_Mufrad_Combined_%s.json'%fn))['entries']}
    rows=[]
    for rid in sorted(int(k) for k in P):
        e=E[P[str(rid)]];t=(e.get(key) or '').strip()
        if not t: continue
        x={'u2':e[key+'_sahih'].strip()} if e.get(key+'_sahih') else None
        rows.append([rid,t,'',x] if x else [rid,t])
    out[lang]=(lib.write_files('adab',lang,rows),len(rows))
    print(lang,len(rows),'rows',sum(1 for r in rows if len(r)>2),'with Sahih tab')
# Hindi: Sahih Hindi as second tab, through the sahih numbers of the Bengali file
Eb={e['number']:e for e in json.loads(Z.read('Al_Adab_Al_Mufrad_Combined_Bengali.json'))['entries']}
sh={}
for f in SB['files']['hi']:
    for r in load('coll/'+f[2]): sh[r[0]]=r[1]
hi=[]
for f in B['files']['hi']: hi+=load('coll/'+f[2])
n2=0
for r in hi:
    e=Eb.get(P.get(str(r[0])))
    if not e: continue
    t='\n'.join(sh[int(k)] for k in sn(e) if int(k) in sh)
    if t: r[:]=[r[0],r[1],'',dict((r[3] if len(r)>3 and isinstance(r[3],dict) else {}),u2=t)];n2+=1
print('hi with Sahih tab',n2)
out['hi']=(lib.write_files('adab','hi',hi),len(hi))
for l,(fl,_) in out.items(): B['files'][l]=[[a,b,n] for a,b,n,_,_ in fl]
B['langs']=['ar','ur','en','hi','bn','fr']
nm=lambda **k:k
B['trnx']={l:{'ur':'الادب المفرد','ar':'الأدب المفرد','en':'Al-Adab al-Mufrad','bn':'আল-আদাবুল মুফরাদ','hi':'अल-अदबुल मुफ़रद','fr':'Al-Adab al-Mufrad','gu':'અલ-અદબુલ મુફરદ'} for l in('bn','fr','hi')}
B['trn2x']={l:{'ur':'صحیح الادب المفرد','ar':'صحيح الأدب المفرد','en':'Sahih al-Adab al-Mufrad','bn':'সহীহ আদাবুল মুফরাদ','hi':'सहीह अल-अदबुल मुफ़रद','fr':'Sahih al-Adab al-Mufrad','gu':'સહીહ અલ-અદબુલ મુફરદ'} for l in('bn','fr','hi')}
B['secL']=B.get('secL',{})
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8'));g=[x for x in o['groups'] if x['id']=='c_adab'][0]
old={f[0] for f in g['f']}
g['f']=[f for f in g['f'] if not re.search(r'coll/adab_(hi|bn|fr)_',f[0])]
for l,(fl,_) in out.items():
    for a,b,n,sz,h in fl: g['f'].append(['coll/'+n,h,'coll/'+n,sz])
g['b']=sum(f[3] for f in g['f'])
open('offline.json','w',encoding='utf-8').write(lib.jd(o))
