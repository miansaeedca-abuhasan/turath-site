#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""«حدیث اور محدثین» (Irshad ul-Haq Asari; Idara al-Ulum al-Athariya Faisalabad) -> `hadithmuhaddithinur` (owner 30-11-2026)
usage (repo root): python3 tools/addbook/hadith_muhaddithin/build.py <Hadith-Aur-Muhaddiseen_hawashi_p1-472_Corrected.json>
then tools/order_tail.py, tools/rehash.py.  Report: tools/addbook/hadith_muhaddithin/report.txt"""
import os,sys,json,re,difflib
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE);sys.path.insert(0,os.path.join(HERE,'..','tazkira3'));sys.path.insert(0,os.path.join(HERE,'..','..','pages'))
from common import *
import common
from clean import *
from fixes import PAGEFIX,MARKFIX
KEY='hadithmuhaddithinur'
def prep_note(t): return sayyidna(quotes(digits(t))).strip()
VERSE=re.compile(r'\(([^()]*[ً-ْ][^()]*)\)\s*(\[[^\]\d][^\]]*:[^\]]*\])')
def verse_fix(t):
    def f(m):
        if len(re.findall('[ً-ْ]',m.group(1)))<4: return m.group(0)
        return '﴿'+m.group(1).strip()+'﴾ '+m.group(2)
    return VERSE.sub(f,t)
VERBS=re.compile(r'فرما|کہا|کہتے|لکھا|بیان کر|ارشاد|یوں ہے|ہے:|ہیں:|تھا:|ہوئے:')
def build(path):
    rep=[];D=json.load(open(path,encoding='utf-8'))
    ent=[]
    for x in D[:26]:
        for l in x['main'].split('\n'):
            m=re.match(r'^(.*\S)\s+—\s+(\d+)$',l.strip())
            if m: ent.append((m.group(1),int(m.group(2))))
    body=D[26:]
    # 1. clean pages -> list of (page,printed,[lines])
    pages=[]
    for x in body:
        ls=clean_page(x,rep);ls=lone_fix(ls,x['page'],rep)
        ls=PAGEFIX.get(x['page'],lambda l:l)(ls)
        pages.append((x['page'],x['page']+4,ls,x['footnotes']))
    # 2. heading detection: the body's heading lines are NOT always literally the contents text, so a short line without sentence end
    #    counts as the heading of a contents entry of this page (±1) when their word sets overlap (>=0.6) or the text is (nearly) equal
    found={};kinds={}
    def toks(x): return set(w for w in re.split(r'\s+',re.sub(r'[:،۔"“”\(\)\[\]]',' ',HK.sub('',x))) if len(w)>1)
    for pi,(pg,pr,ls,fn) in enumerate(pages):
        cands=[i for i,(t,p) in enumerate(ent) if abs(p-pr)<=1 and i not in found]
        for li,l in enumerate(ls):
            st=l.strip()
            if len(st)>140 or st.endswith(('۔','.','؟','!','“','”',')',']','﴾')) or re.search('[\u064b-\u0652]{3}',st): continue
            best=None
            for i in cands:
                if i in found: continue
                a_,b_=toks(st),toks(ent[i][0])
                if not a_ or not b_: continue
                sc=len(a_&b_)/len(a_)
                if nz(st)==nz(ent[i][0]): sc=1.0
                if VERBS.search(st) and sc<1: continue
                if sc>=0.85 and (best is None or sc>best[0]): best=(sc,i)
            if best:
                kinds[(pi,li)]=('h',best[1],0);found[best[1]]=(pi,li,1)
    for i,e in enumerate(ent):
        if i not in found: rep.append(('heading-not-found',i,e))
    return rep,ent,pages,kinds,found
UR_M=set('ےٹڈڑںھہۃیکگچپژ');AR_M=set('يكةىأإ')
def typ(l):
    w=set(l)
    if w&UR_M: return 'ur'
    if (w&AR_M) or HK.search(l): return 'ar'
    return '?'
def para_join(prev,cur):
    p=prev.rstrip()
    if not p or p.endswith(TERM): return False
    if cur.lstrip().startswith(('[','(','﴿','•','-')) and re.match(r'^[\[\(﴿]',cur.lstrip()) and p.endswith(('۔','.')): return False
    tp,tc=typ(prev),typ(cur)
    if tp=='ar' and tc=='ur': return False
    return True
SPLITV=re.compile(r'(﴾\s*\[[^\]]+\])[ \t]+(?=[^\s\[])')
def page_text(pi,pg,pr,ls,kinds,notes,rep):
    paras=[]
    for li,l in enumerate(ls):
        st=l.strip()
        if not st: continue
        if (pi,li) in kinds:
            if paras and paras[-1][0]=='h' and kinds[(pi,li)][2]>0: paras[-1][1]+=' '+st
            else: paras.append(['h',st])
            continue
        if paras and paras[-1][0]=='p' and para_join(paras[-1][1],st): paras[-1][1]+=' '+st
        else: paras.append(['p',st])
    out=[];used=set();dup=[]
    byn={f['n']:f['text'] for f in notes}
    allm=[int(x) for k,t in paras if k=='p' for x in re.findall(r'\[([0-9]{1,2})\]',t)]
    if allm and len(allm)==len(byn) and len(set(allm))!=len(allm):
        it=iter(sorted(byn))
        rep.append((pg,'marks renumbered by position',allm))
        for q in paras:
            if q[0]=='p': q[1]=re.sub(r'\[([0-9]{1,2})\]',lambda m:'[%d]'%next(it),q[1])
    for k,t in paras:
        if k=='h': out.append('§'+sayyidna(quotes(digits(t))));continue
        t=SPLITV.sub(lambda m:m.group(1)+'\n',t)
        res=[]
        for seg in t.split('\n'):
            def mk(m):
                n=int(m.group(1))
                if n not in byn:
                    dup.append(n);return m.group(0)
                if n in used: dup.append(n);return ''
                used.add(n);return '\x01%d\x02'%book_nid(byn[n])
            seg=re.sub(r'\[([0-9]{1,2})\]',mk,seg)
            seg=re.sub(r'^-(\d+)\s+',lambda m:m.group(1)+'- ',seg.strip())
            seg=verse_fix(seg)
            seg=sayyidna(quotes(digits(seg)))
            res.append(seg)
        out+=res
    left=[n for n in byn if n not in used]
    if dup: rep.append((pg,'duplicate/unknown marks',dup))
    if left: rep.append((pg,'notes without mark',left))
    for n in left: out.insert(0,'\x03%d\x02'%book_nid(byn[n]))
    return out
book=None
def book_nid(t): return book.nid(prep_note(t))
def main(path):
    global book
    import align as align_pg
    rep,ent,pages,kinds,found=build(path)
    book=Book();common.rep=rep
    # sections from the printed contents (one section per page that carries entries; several entries of one page are joined)
    bypage={}
    for t,p in ent:
        t=sayyidna(quotes(digits(t)))
        bypage.setdefault(p,[]).append(t)
    pgv=[]
    for pi,(pg,pr,ls,fn) in enumerate(pages):
        if pr in bypage:
            ts=bypage[pr];title=' ❖ '.join(ts[:3])+(' …' if len(ts)>3 else '')
            book.sec(title)
        out=page_text(pi,pg,pr,ls,kinds,fn,rep)
        book.flush(out);pgv.append((1,pr))
    book.write(KEY,{"ar":"حدیث اور محدثین","ur":"حدیث اور محدثین","en":"Hadith and the Muhaddithin (Urdu)",
      "sub":{"ur":"ارشاد الحق اثری — مقدمہ: مولانا محمد خالد سیف","ar":"إرشاد الحق الأثري — مقدمة: محمد خالد سيف","en":"Irshad ul-Haq Asari — foreword: Muhammad Khalid Saif"},
      "pub":{"ur":"ادارۃ العلوم الاثریہ، فیصل آباد","ar":"إدارة العلوم الأثرية، فيصل آباد","en":"Idara al-Ulum al-Athariya, Faisalabad"},"showpub":True})
    # pg labels
    R=[[i+1] for i in range(len(pgv))]
    fn_,sz=align_pg.write(KEY,R,pgv)
    import hashlib
    s_=open('coll/index.js',encoding='utf-8').read();A=json.loads(s_[s_.index('COLLS(')+6:s_.rindex(')')])
    for e in A:
        if e['key']==KEY: e['pg']=fn_
    jd=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
    o=json.load(open('offline.json',encoding='utf-8'))
    for g in o['groups']:
        if g['id']=='c_'+KEY:
            g['f'].append(['coll/pg/'+fn_,hashlib.md5(open('coll/pg/'+fn_,'rb').read()).hexdigest()[:10],'coll/pg/'+fn_,sz]);g['b']+=sz
    open('offline.json','w',encoding='utf-8').write(jd(o))
    out=[]
    for r in rep: out.append(r if isinstance(r,str) else repr(r))
    open(os.path.join(HERE,'report.txt'),'w',encoding='utf-8').write('\n'.join(out))
    print('\n'.join(out[-3:]),len(out))
if __name__=='__main__': main(sys.argv[1])
