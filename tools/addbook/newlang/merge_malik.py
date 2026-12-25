#!/usr/bin/env python3
"""Owner 24-12-2026: the old «malik» book and the Ansar edition «muwattaansar» are ONE work (Muwatta, Yahya b. Yahya).
Base = muwattaansar (Ansar, Hafiz Abu Saeed Muhammad Mahmood, takhrij, intro). The old Urdu text of «malik» becomes tab 2 (u2) of the Urdu rows,
the Hindi layer and the missing English/Bengali rows are taken over; the new Bengali text of `malik` stays as tab 2 (u2).
Rows are paired by Arabic shingles (gmatch), a pair needs >=0.5 common shingles; nothing is guessed."""
import json,sys,re
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A}
def rows(k,l):
    r=[];[r.extend(m.load('coll/'+x[2])) for x in K[k]['files'][l]];return r
an,ma=rows('muwattaansar','ar'),rows('malik','ar')
E=[{'arabic':x[1],'bengali':''} for x in an]
P=m.gmatch(ma,E)
for k in list(P):
    x=m.sh(ma[k][1]);y=m.sh(an[P[k]][1])
    if not x or not y or len(x&y)/min(len(x),len(y))<0.5: del P[k]
inv={}
for k,j in sorted(P.items()):
    inv.setdefault(j,k)           # ansar row j <- first malik row k
mid={r[0]:r for r in []}
def byid(k,l): return {r[0]:r for r in rows(k,l)}
mur,men,mbn,mhi=[byid('malik',l) for l in('ur','en','bn','hi')]
aur,aen,abn=[byid('muwattaansar',l) for l in('ur','en','bn')]
out={'ur':[],'en':[],'bn':[],'hi':[]};st=dict(u2=0,en=0,bn=0,bn2=0,hi=0)
for j,r in enumerate(an):
    rid=r[0];k=inv.get(j);mr=ma[k][0] if k is not None else None
    a=aur.get(rid)
    if a:
        ext=dict(a[3]) if len(a)>3 and isinstance(a[3],dict) else {}
        o=mur.get(mr) if mr else None
        if o and o[1] and o[1].strip()!=a[1].strip(): ext['u2']=o[1];st['u2']+=1
        out['ur'].append([rid,a[1],a[2] if len(a)>2 else '',ext] if ext else [rid,a[1]])
    elif mr and mur.get(mr) and mur[mr][1]: out['ur'].append([rid,mur[mr][1]])
    e=aen.get(rid) or (men.get(mr) if mr else None)
    if e and e[1]:
        out['en'].append(e if rid==e[0] else [rid]+list(e[1:]));st['en']+=(rid not in aen)
    b=mbn.get(mr) if mr else None;ab=abn.get(rid)
    if b and b[1]:
        ext=dict(b[3]) if len(b)>3 and isinstance(b[3],dict) else {}
        out['bn'].append([rid,b[1],'',ext] if ext else [rid,b[1]]);st['bn']+=1
    elif ab: out['bn'].append(ab)
    h=mhi.get(mr) if mr else None
    if h and h[1]: out['hi'].append([rid]+list(h[1:]));st['hi']+=1
B=K['muwattaansar'];fl={l:lib.write_files('muwattaansar',l,out[l]) for l in out}
for l in out: B['files'][l]=[[a,b,n] for a,b,n,_,_ in fl[l]]
B['langs']=['ar','ur','en','bn','hi']
N=lambda ur,ar,en,bn,hi,gu,fr:{'ur':ur,'ar':ar,'en':en,'bn':bn,'hi':hi,'gu':gu,'fr':fr}
B['trn2']=N('پرانا ترجمہ','الترجمة السابقة','Earlier translation','পূর্বের অনুবাদ','पुराना अनुवाद','જૂનો અનુવાદ','Ancienne traduction')
B['trnx']={'bn':N('Translation 1','Translation 1','Translation 1','অনুবাদ ১','Translation 1','Translation 1','Translation 1')}
B['trn2x']={'bn':N('Translation 2','Translation 2','Translation 2','অনুবাদ ২','Translation 2','Translation 2','Translation 2')}
o=json.load(open('offline.json',encoding='utf-8'));g=[x for x in o['groups'] if x['id']=='c_muwattaansar']
if g:
    g=g[0];g['f']=[x for x in g['f'] if not re.search(r'coll/muwattaansar_(ur|en|bn|hi)_',x[0])]+[['coll/'+n,h,'coll/'+n,sz] for l in fl for a,b,n,sz,h in fl[l]];g['b']=sum(x[3] for x in g['f'])
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o))
print('pairs',len(P),'ansar rows with old malik row',len(inv),'of',len(an),st,{l:len(v) for l,v in out.items()})
