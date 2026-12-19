#!/usr/bin/env python3
"""secL.hi = Hindi chapter titles: for each registry section the most frequent kitab_hindi of the matched Hindi entries inside its row range. usage: secl.py <res.json>"""
import json,os,sys,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
res=json.load(open(sys.argv[1]))
F={'bukhari':'Sahih-al-Bukhari','muslim':'Sahih-Muslim','abudawud':'Sunan-Abu-Dawud','tirmidhi':'Jami-At-Tirmidhi','nasai':'Sunan-an-Nasai','ibnmajah':'Sunan-Ibn-Majah','mishkat':'Mishkat-al-Masabih','riyad':'Riyad-as-Salihin','adab':'Al-Adab-Al-Mufrad','sh13170':'Musnad-Abd-ibn-Humayd','sh13071':'Al-Muntaqa','humaydi':'Musnad-al-Humaydi'}
s=open('coll/index.js',encoding='utf8').read();a=s.index('(')+1;b=s.rindex(')');head,tail=s[:a],s[b:]
reg=json.loads(s[a:b]);R={x['key']:x for x in reg}
for k,f in F.items():
    d=json.load(open('/tmp/hi15/%s-Hindi.json'%f))['hadiths']
    pairs=res[k];x=R[k]
    secs=[t for t in x['sections'] if t[0]>0]
    out=[]
    for t in secs:
        c=collections.Counter(h['kitab_hindi'] for (rid,_),h in zip(pairs,d) if rid and t[2]<=rid<=t[3])
        out.append(c.most_common(1)[0][0] if c else '')
    # keep list aligned to sid-1
    L=[]
    for t in x['sections']:
        pass
    L=[''] *max(t[0] for t in secs)
    for t,v in zip(secs,out):L[t[0]-1]=v
    x.setdefault('secL',{})['hi']=L
    print(k,len(L),sum(1 for v in L if v),'filled')
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
