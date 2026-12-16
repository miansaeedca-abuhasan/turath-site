#!/usr/bin/env python3
"""Owner 15-12-2026: ONE takhrij form in Musnad Abu Hurayra (Urdu): «book (number)». After takhrij_short.py, the references the tool
cannot know (مسند أحمد، مصنف ابن أبي شيبة، شعب الإيمان …) still read «name: number» -> «name (number)». Run: unify_takhrij.py [--dry]; then rehash."""
import re,sys,os,json,glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
RX=re.compile(r'(^|،\s|\)\s*،\s)([^،\n(:\d]{3,60}?)\s*:\s*(?:حديث\s*[:،]?\s*)?(\d+(?:\s*[-–/]\s*\d+)?)(?=\s*(?:[،.۔\-–]|$))')
def fix(k):
    m=re.match(r'^(\(\d+\)\s*)',k);pre=m.group(1) if m else '';b=k[len(pre):]
    return pre+RX.sub(lambda m:m.group(1)+m.group(2).strip()+' ('+re.sub(r'\s+','',m.group(3))+')',b)
n=0
for f in sorted(glob.glob('coll/musnadabuhurairaur_ur_*.js')):
    s=open(f,encoding='utf8').read();i=s.index(',[[')+1;j=s.rindex(')')
    d=json.loads(s[i:j])
    for r in d:
        if len(r)>3 and isinstance(r[3],dict) and r[3].get('k'):
            o=fix(r[3]['k'])
            if o!=r[3]['k']:r[3]['k']=o;n+=1
    if '--dry' not in sys.argv:open(f,'w',encoding='utf8').write(s[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[j:])
print('changed',n)
