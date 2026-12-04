#!/usr/bin/env python3
"""Owner 04-12-2026: an Urdu translation of a Quran verse written in round brackets after the verse
«﴿Arabic﴾ (translation)» becomes «﴿Arabic﴾ ’’translation‘‘» (no brackets). Only when the Arabic between ﴿ ﴾ is
found in the Quran (word run inside one verse). Word glosses of hadith words are not touched.
usage: paren_translation.py [--write] [files...]"""
import re,json,sys,glob,collections
def load(f):
    t=open(f,encoding='utf8').read();return json.loads(re.search(r'QLOAD\(\["[^"]+",(\[.*\])\]\)',t,re.S).group(1))
HAR=re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭـ࣓-ࣿ⁠‌‍]')
MAP=str.maketrans({'ٱ':'ا','آ':'ا','أ':'ا','إ':'ا','آ':'ا','ى':'ي','ی':'ي','ې':'ي','ك':'ك','ک':'ك','ہ':'ه','ة':'ه','ۃ':'ه','ۀ':'ه','ؤ':'و','ئ':'ي','ں':'ن','ھ':'ه','ە':'ه'})
def norm(s):
    s=HAR.sub('',s).translate(MAP).replace('ا','');s=re.sub(r'[^ء-ي ]',' ',s);return re.sub(r'\s+',' ',s).strip()
AR=[norm(v) for v in load('quran/ar_uthmani.js')]
BIG=' | '.join(AR)
BIG2=set()
for v in AR:
    w=v.split()
    for i in range(len(w)-1):BIG2.add((w[i],w[i+1]))
def in_quran(a):
    w=norm(a).split()
    if len(w)<2:return False
    bg=[(w[i],w[i+1]) for i in range(len(w)-1)]
    return sum(b in BIG2 for b in bg)/len(bg)>=0.7
PAT=re.compile(r'(﴿[^﴿﴾\n]{3,}?﴾|\{[^{}\n]{3,}?\})(\s*)\(\s*([^()\n]{12,}?)\s*\)')
BAD=re.compile(r'^(ابن|یعنی\s+آیت|یعنی\s+سور|سورہ|سورۃ|سورة|بخاری|مسلم|ترمذی|احمد|دیکھئے|دیکھیے|از |ابو|رحمہ)')
def fix(t,stat):
    def r(m):
        a,sp,c=m.group(1),m.group(2),m.group(3)
        if BAD.match(c) or re.search(r'[\d٠-٩۰-۹]',c) or len(c.split())<3:return m.group(0)
        if not in_quran(a[1:-1].replace('«','').replace('»','')):stat['notquran']+=1;return m.group(0)
        stat['fixed']+=1
        return a+' ’’'+c+'‘‘'
    return PAT.sub(r,t)
if __name__=='__main__':
    w='--write' in sys.argv;fs=[a for a in sys.argv[1:] if a!='--write'] or glob.glob('coll/*_ur_*.js')
    st=collections.Counter();per=collections.Counter();ch=[]
    for f in fs:
        t=open(f,encoding='utf8').read();s=collections.Counter();n=fix(t,s)
        st.update(s)
        if s['fixed']:per[f.split('/')[-1].split('_ur_')[0]]+=s['fixed'];ch.append(f)
        if w and n!=t:open(f,'w',encoding='utf8').write(n)
    print(dict(st),per.most_common(15));print(len(ch),'files')
