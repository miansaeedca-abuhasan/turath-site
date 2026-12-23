#!/usr/bin/env python3
"""Owner 22-12-2026: ornate brackets ﴿ ﴾ are for the ARABIC verse only. Where an Urdu book printed the Urdu
TRANSLATION of a verse inside ﴿ ﴾ (Tayalisi 4/1 «﴿اور جو لوگ بے حیائی کریں…﴾ پوری آیت»), the brackets become ’’…‘‘.
Only when the content has no harakat and holds >=2 Urdu function words (Arabic typed with Urdu letters is left alone).
usage: urdu_in_verse_brackets.py [--write] [files...]"""
import re,sys,glob,collections
FW=set('اور کہ کے ہیں ہے کو سے میں نے کی وہ تم جو پر ہم اس تو کر ہو نہ بے شک یہ کا کہو کریں کیا ہوں تھا تھے گا گی گے'.split())
PAT=re.compile(r'﴿([^﴿﴾\n"]{3,}?)﴾')
def fix(t,st):
    def r(m):
        c=m.group(1)
        if len(re.findall(r'[\u064b-\u0652\u0670]',c))>=2: return m.group(0)
        words=re.findall(r'[\u0600-\u06ff]+',c)
        if sum(w in FW for w in words)<2: st['kept']+=1; return m.group(0)
        st['fixed']+=1
        return '’’'+c.strip()+'‘‘'
    return PAT.sub(r,t)
if __name__=='__main__':
    w='--write' in sys.argv;fs=[a for a in sys.argv[1:] if a!='--write'] or glob.glob('coll/*_ur_*.js')
    st=collections.Counter();per=collections.Counter()
    for f in fs:
        t=open(f,encoding='utf8').read();s=collections.Counter();n=fix(t,s);st.update(s)
        if s['fixed']:
            per[f.split('/')[-1].split('_ur_')[0]]+=s['fixed']
            if w: open(f,'w',encoding='utf8').write(n)
    print(dict(st),per.most_common(12),len(per),'books')
