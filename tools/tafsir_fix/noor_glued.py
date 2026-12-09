#!/usr/bin/env python3
"""Tafsir Noor al-Huda (owner 09-12-2026): (1) words glued together («نہیںکرتے», «کریںگے», «میںاللہ») are separated; (2) «ئو» spelling -> «ؤ» («پہلوئوں» -> «پہلوؤں», «جائو» -> «جاؤ»).
Method: only a token that is rare in the other Urdu books AND in this tafsir (<=2 / <=40) and splits into two pieces of which both are frequent words of the other books
(>=300) and at least one is a small function word (نہیں میں کے کی کو سے نے ہے ہیں اور پر تو کہ گے تھے ...) or a «سیدنا/بعد/بلا/بے» prefix; both pieces >=2 letters. Verses ﴿…﴾ and Arabic words are not touched.
usage: python3 tools/tafsir_fix/noor_glued.py [--dry] [--show N]  (needs /tmp/lx/ext.pkl, built by noor_splitwords.py's lexicon)"""
import re,sys,json,os,glob,hashlib,datetime,pickle,random
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
DRY='--dry' in sys.argv
HK=re.compile('[ً-ٰٟۖ-ۭـ‌‍⁠]')
EXT=pickle.load(open('/tmp/lx/ext.pkl','rb'))
LEFTF=set('نہیں میں کے کی کو سے نے ہے ہیں اور پر تو کہ گے تھے تھا تھی بھی ہی کیوں نہ جو بے سیدنا سیدہ بعد بلا اگر لیکن پھر جب جس ہم ہوں ہو گا گی کیا'.split())
RIGHTF=set('نہیں میں کے کی کو سے نے ہے ہیں اور پر تو کہ گے تھے تھا تھی بھی ہی کیوں نہ جو ہو'.split())
ARC=re.compile('[ً-ٰٟۖ-ۭ]')
def sp(w):
    p=HK.sub('',w)
    if len(p)<6 or EXT.get(p,0)>2:return None
    best=None
    for i in range(2,len(p)-1):
        a,b=p[:i],p[i:]
        if len(a)<2 or len(b)<2 or EXT.get(a,0)<300 or EXT.get(b,0)<300:continue
        if not(a in LEFTF or b in RIGHTF):continue
        sc=min(EXT[a],EXT[b])
        if not best or sc>best[0]:best=(sc,i)
    if not best:return None
    n=0
    for j,ch in enumerate(w):         # map plain index to original index
        if not HK.match(ch):
            if n==best[1]:return w[:j]+' '+w[j:]
            n+=1
    return None
TOK=re.compile(r'[ء-غف-يٮ-ۓً-ٰٟۖ-ۭ]+')
ST=Counter();OWN=Counter()
def fix_seg(t):
    def f(m):
        w=m.group(0)
        if len(ARC.findall(w))>=3 or re.search('[يكةىأإٱ]',HK.sub('',w)):return w     # vocalized / Arabic-letter word: leave
        w2=w.replace('ئو','ؤ')
        if w2!=w:ST['ؤ']+=1;w=w2
        if OWN[HK.sub('',w)]>40:return w
        out=[w];k=0
        while k<len(out) and k<4:
            r=sp(out[k])
            if r:ST['glue']+=1;ST['g:'+r]+=1;out[k:k+1]=r.split(' ');continue
            k+=1
        return ' '.join(out)
    return TOK.sub(f,t)
def fix(t):
    parts=re.split(r'(﴿[^﴾]*﴾)',t)
    return ''.join(p if p.startswith('﴿') else fix_seg(p) for p in parts)
if __name__=='__main__':
    idx=open('coll/index.js',encoding='utf8').read();off=json.load(open('offline.json',encoding='utf8'));ex=[]
    for f in glob.glob('coll/tafsirnoor_ur_*.js'):
        for w in TOK.findall(re.sub(r'﴿[^﴾]*﴾','',open(f,encoding='utf8').read().replace('\\n',' '))):OWN[HK.sub('',w)]+=1
    for f in sorted(glob.glob('coll/tafsirnoor_ur_*.js')):
        t=open(f,encoding='utf8').read();a=t.index('[[');b=t.rindex(']]')+2
        rows=json.loads(t[a:b]);ch=0
        for r in rows:
            n=fix(r[1])
            if n!=r[1]:ch+=1;r[1]=n
        if ch and not DRY:
            t2=t[:a]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+t[b:]
            h=hashlib.md5(t2.encode()).hexdigest();fn=os.path.basename(f);nf=re.sub(r'_[0-9a-f]{6}\.js$','_'+h[:6]+'.js',fn)
            open('coll/'+nf,'w',encoding='utf8').write(t2)
            if nf!=fn:os.remove(f)
            idx=idx.replace(fn,nf)
            for g in off['groups']:
                for x in g['f']:
                    if x[0]=='coll/'+fn:g['b']+=len(t2.encode())-x[3];x[0]=x[2]='coll/'+nf;x[1]=h[:10];x[3]=len(t2.encode())
    if not DRY:
        open('coll/index.js','w',encoding='utf8').write(idx);off['v']=datetime.datetime.now(datetime.UTC).strftime('%Y%m%d%H%M')
        open('offline.json','w',encoding='utf8').write(json.dumps(off,ensure_ascii=False,separators=(',',':')))
    print({k:v for k,v in ST.items() if not k.startswith('g:')})
    show=int(sys.argv[sys.argv.index('--show')+1]) if '--show' in sys.argv else 0
    for k,v in ST.most_common(show+2):
        if k.startswith('g:'):print(v,k[2:])
