#!/usr/bin/env python3
"""Adds the hadith takhrij footnotes of the Dorar EPUB (hadithunlocked_dorar-t.epub, extracted) after each ((hadith)) in
quran/tafsir/ar_muharrar_*.js as {…} (owner 13-12-2026).  Usage: muharrar_refs.py <extracted EPUB/ dir> [--dry]"""
import sys,re,glob,json,html,unicodedata,os
D=sys.argv[1]; DRY='--dry' in sys.argv
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
def norm(s):
    s=unicodedata.normalize('NFKD',s); o=[]
    for c in s:
        if unicodedata.category(c).startswith('L'):
            o.append({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي'}.get(c,c))
    return ''.join(o)
def nmap(s):
    n=[];idx=[]
    for i,c in enumerate(s):
        t=norm(c)
        for u in t: n.append(u);idx.append(i)
    return ''.join(n),idx
HAD=re.compile(r'^(و?(?:رواه|رواها|رواهما|أخرجه|أخرجها|أخرجهما|أخرج|أخْرَجه|أخرَجه|روى|وأخرجه|ورواه))')
refs={}   # surah -> list of (from, to, anchor, text)
for f in glob.glob(D+'/chapter-*.xhtml'):
    t=open(f,encoding='utf8').read()
    m=re.search(r'<h1>(\d+)\.',t)
    if not m: continue
    sur=int(m.group(1))
    fns={a:re.sub(r'<[^>]+>','',b) for a,b in re.findall(r'<aside[^>]*id="([^"]+)"[^>]*>(.*?)</aside>',t,re.S)}
    parts=re.split(r'(?=<section id="section-\d+" class="section-page">)',t)
    for p in parts:
        h=re.search(r'<h2><a [^>]*>(\d+):(\d+)(?:[–-](\d+):(\d+))?</a></h2>',p)
        if not h: continue
        fr=int(h.group(2)); to=int(h.group(4) or h.group(2))
        k=p.find('<section class="footnotes">'); body=p[:k] if k>0 else p
        body=body[body.find('</h2>'):]
        body=re.sub(r'<div[^>]*quran-text[^>]*>.*?</div>','',body,flags=re.S)
        body=re.sub(r'<a [^>]*footnote-ref[^>]*href="#([^"]+)"[^>]*>\[\d+\]</a>',lambda x:'⟦'+x.group(1)+'⟧',body)
        body=re.sub(r'<br\s*/?>','\n',body); body=re.sub(r'<[^>]+>','',body); body=html.unescape(body)
        for mm in re.finditer('⟦([^⟧]+)⟧',body):
            pre=body[:mm.start()].rstrip()
            if not pre.endswith('))'): continue
            ft=re.sub(r'^\s*\[\d+\]\s*','',html.unescape(fns.get(mm.group(1),''))).strip()
            if not HAD.match(ft): continue
            ft=re.sub(r'⟦[^⟧]*⟧','',ft)
            ft=ft.replace('((','').replace('))','').replace('{','').replace('}','')
            ft=re.sub(r'\s+',' ',ft).strip()
            a=re.sub(r'⟦[^⟧]*⟧','',pre)
            refs.setdefault(sur,[]).append((fr,to,norm(a[:-2])[-60:],ft))
tot=ins=miss=0;missed=[]
for fn in sorted(glob.glob('quran/tafsir/ar_muharrar_*.js'),key=lambda x:int(re.findall(r'\d+',x)[-1])):
    s=open(fn,encoding='utf8').read()
    i0=s.find('{'); i1=s.rfind('}')
    d=json.loads(s[i0:i1+1]); ch=False
    for sur,secs in d.items():
        R=refs.get(int(sur),[])
        for sec in secs:
            L=[r for r in R if r[0]==sec[0] and r[1]==sec[1]]
            if not L: continue
            txt=sec[2]
            if '{' in txt: continue   # already done
            N,idx=nmap(txt); cur=0; adds=[]
            for fr,to,anc,ft in L:
                tot+=1; pos=-1
                for w in (36,24,16):
                    a=anc[-w:]
                    if len(a)<8: continue
                    j=N.find(a,cur)
                    if j<0: j=N.find(a)
                    if j>=0: pos=j+len(a); break
                if pos<0: miss+=1; missed.append((sur,fr,to,anc[-20:])); continue
                cur=pos
                k=idx[pos-1]+1
                e=txt.find('))',k)
                if e<0 or e-k>12: miss+=1; missed.append((sur,fr,to,'noclose')); continue
                adds.append((e+2,ft)); ins+=1
            for p,ft in sorted(adds,reverse=True):
                txt=txt[:p]+' {'+ft+'}'+txt[p:]
            sec[2]=txt; ch=True
    if ch and not DRY:
        open(fn,'w',encoding='utf8').write(s[:i0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[i1+1:])
print('refs',tot,'inserted',ins,'missed',miss); print(missed[:15])
