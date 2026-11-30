#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Two structured-JSON books for «تذکرہ مشاہیر» (owner 30-11-2026):
  mashhoormuhaddithinur  «مشہور محدثین کرام»  (JSON `Mashhoor-Muhaddiseen-Karam`, printed pp. 5-136, 132 pages)
  muhaddithinazamur      «محدثین عظام اور ان کی کتابوں کا تعارف» (JSON `Mohaddiseen-Uzam-...`, printed pp. 3-4 + 18-272, 257 pages)
usage (repo root): python3 tools/addbook/tazkira4/build.py <mashhoor.json> <azam.json>   then tools/order_tail.py, tools/rehash.py
JSON: {kitab, hissay[{unwan, safhat[{safha(Urdu digits), blocks[{qism:surkhi|paragraph, urdu/arabic | matn, zaban, tukra}], hawashi[{nishan,matn}]}]}]}
One row per printed page, one section per hissa, surkhi = §heading, (n) marks <-> hawashi nishan."""
import os,sys,json,re,hashlib
HERE=os.path.dirname(os.path.abspath(__file__))
for p in ('..','tazkira3'): pass
sys.path.insert(0,os.path.join(HERE,'..','tazkira3'));sys.path.insert(0,os.path.join(HERE,'..','..','pages'))
from common import *
import common
UD='۰۱۲۳۴۵۶۷۸۹'
def n_ud(s): return int(''.join(str(UD.index(c)) for c in s.strip() if c in UD))
def sq(t,rep,pr):
    # straight single quotes -> ’…‘ pairs (RTL), only when the count is even
    if "'" not in t: return t
    if t.count("'")%2: rep.append((pr,'odd single quotes left',t[:30]));return t
    o=[True];
    def f(m):
        r='’' if o[0] else '‘';o[0]=not o[0];return r
    return re.sub("'",f,t)
FIXTXT={('مسلم شد خان','signature'):'سلیم اللہ خان'}
def prep(t,rep,pr):
    t=t.replace('‌','').strip()
    t=sq(t,rep,pr)
    return sayyidna(quotes(digits(t)))
def build(path,KEY,meta,fix=None):
    D=json.load(open(path,encoding='utf-8'));rep=[];common.rep=rep
    import align as align_pg
    book=Book();pgv=[]
    for h in D['hissay']:
        book.sec(h['unwan'].strip())
        for s in h['safhat']:
            pr=n_ud(s['safha']);notes={}
            for hw in s['hawashi']: notes[n_ud(hw['nishan'])]=prep(hw['matn'],rep,pr)
            used=set();paras=[]
            def marks(t):
                def mk(m):
                    n=n_ud(m.group(1))
                    if n in notes and n not in used:
                        used.add(n);return '\x01%d\x02'%book.nid(notes[n])
                    return m.group(0)
                return re.sub(r'\(\s*([۰-۹]{1,3})\s*\)(?![۰-۹ ]*ھ)',mk,t)
            for b in s['blocks']:
                if b['qism']=='surkhi':
                    t=(b.get('urdu') or b.get('arabic') or '').strip()
                    if t: paras.append('§'+marks(prep(t,rep,pr)))
                    continue
                t=b['matn']
                if fix: t=fix(t)
                if b['zaban']=='arabic':
                    paras.append('\n'.join(marks(prep(l,rep,pr)) for l in t.split('\n') if l.strip()))
                    continue
                t=prep(t,rep,pr)
                t2=marks(t)
                paras.append(t2)
            for n in sorted(notes):
                if n not in used:
                    rep.append((pr,'note without mark -> lead line',n,notes[n][:40]))
                    paras.append('\x03%d\x02'%book.nid(notes[n]))
            # lead lines (\x03) must not be a paragraph: Book.flush moves them into the notes box
            book.flush(paras);pgv.append((1,pr))
    OPEN=[True]  # quote state carried across rows (quote may close on a later page/note)
    for r in book.rows:
        for j in (0,1):
            def f(m):
                x='’' if OPEN[0] else '‘';OPEN[0]=not OPEN[0];return x
            r[j]=re.sub("'",f,r[j])
    book.write(KEY,meta)
    R=[[i+1] for i in range(len(pgv))]
    fn_,sz=align_pg.write(KEY,R,pgv)
    s_=open('coll/index.js',encoding='utf-8').read();A=json.loads(s_[s_.index('COLLS(')+6:s_.rindex(')')])
    jd=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
    for e in A:
        if e['key']==KEY: e['pg']=fn_
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
    o=json.load(open('offline.json',encoding='utf-8'))
    for g in o['groups']:
        if g['id']=='c_'+KEY:
            g['f'].append(['coll/pg/'+fn_,hashlib.md5(open('coll/pg/'+fn_,'rb').read()).hexdigest()[:10],'coll/pg/'+fn_,sz]);g['b']+=sz
    open('offline.json','w',encoding='utf-8').write(jd(o))
    return rep
def main(p1,p2):
    r1=build(p1,'mashhoormuhaddithinur',{"ar":"مشہور محدثین کرام","ur":"مشہور محدثین کرام","en":"Famous Muhaddithin (Urdu)","sub":{"ur":"","ar":"","en":""}})
    r2=build(p2,'muhaddithinazamur',{"ar":"محدثین عظام اور ان کی کتابوں کا تعارف","ur":"محدثین عظام اور ان کی کتابوں کا تعارف","en":"The Great Muhaddithin and an Introduction to Their Books (Urdu)","sub":{"ur":"سلیم اللہ خان","ar":"سليم الله خان","en":"Salimullah Khan"}},
        fix=lambda t:t.replace('مسلم شد خان','سلیم اللہ خان'))
    open(os.path.join(HERE,'report.txt'),'w',encoding='utf-8').write('--- mashhoor\n'+'\n'.join(map(repr,r1))+'\n--- azam\n'+'\n'.join(map(repr,r2)))
    print(len(r1),len(r2),'report lines')
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
