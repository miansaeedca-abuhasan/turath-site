#!/usr/bin/env python3
"""Owner 27-12-2026: «منتخب احادیث» (mutafarriq) and the Nepali «حدیث انسائیکلوپیڈیا» (hadeethenc) are the SAME work (HadeethEnc).
The Nepali layer is copied onto the mutafarriq rows (paired by Arabic shingles), the row is renamed «حدیث انسائیکلوپیڈیا»; the old row stays hidden."""
import json,sys,re
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A}
def rows(k,l):
    r=[];[r.extend(m.load('coll/'+x[2])) for x in K[k]['files'][l]];return r
mu,he=rows('mutafarriq','ar'),rows('hadeethenc','ar')
E=[{'arabic':x[1],'bengali':''} for x in mu]
P=m.gmatch(he,E)
ok={}
for k,j in P.items():
    x=m.sh(he[k][1]);y=m.sh(mu[j][1])
    if x and y and len(x&y)/min(len(x),len(y))>=0.5: ok[k]=j
def nw(t): return set(re.sub(r'[^\u0621-\u064a ]','',re.sub(r'[\u064b-\u065f\u0670\u0640]','',t)).split())
mw=[nw(r[1]) for r in mu]
for k in range(len(he)):
    w=nw(he[k][1]);sc=sorted(((len(w&x)/max(1,len(w|x)),-i) for i,x in enumerate(mw)),reverse=True)
    best=[-i for a,i in sc if a>=sc[0][0]-1e-9]
    if sc[0][0]>=0.9:
        used=set(ok.values());cand=[i for i in best if i not in used] or best
        if k not in ok or ok[k] not in best: ok[k]=cand[0]
print('paired',len(ok),'of',len(he),'distinct targets',len(set(ok.values())))
print('unpaired',[he[k][0] for k in range(len(he)) if k not in ok])
ne={r[0]:r for r in rows('hadeethenc','ne')}
out={}
for k,j in ok.items():
    t=ne.get(he[k][0])
    if t and t[1]: out.setdefault(mu[j][0],[mu[j][0]]+list(t[1:]))
out=[out[i] for i in sorted(out)];print('ne rows',len(out))
B=K['mutafarriq'];fl=lib.write_files('mutafarriq','ne',out);B['files']['ne']=[[a,b,n] for a,b,n,_,_ in fl]
if 'ne' not in B['langs']: B['langs'].append('ne')
N={'ur':'حدیث انسائیکلوپیڈیا','ar':'الموسوعة الحديثية','en':'Hadith Encyclopedia (HadeethEnc)','bn':'হাদিস বিশ্বকোষ','hi':'हदीस इनसाइक्लोपीडिया','gu':'હદીસ એનસાયક્લોપીડિયા','fr':'Encyclopédie du Hadith','ne':'हदीस इन्साइक्लोपीडिया'}
B['ur'],B['ar'],B['en']=N['ur'],N['ar'],N['en'];B['sub']['ne']=K['hadeethenc']['sub']['ne']
o=json.load(open('offline.json',encoding='utf-8'));g=[x for x in o['groups'] if x['id']=='c_mutafarriq'][0]
g['f']=[x for x in g['f'] if not re.search(r'coll/mutafarriq_ne_',x[0])]+[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
g['n']={'ur':N['ur'],'en':N['en'],'ar':N['ar']}
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o))
json.dump(N,open('/tmp/hnames.json','w'),ensure_ascii=False)
