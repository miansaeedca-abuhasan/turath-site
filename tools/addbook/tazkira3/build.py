#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sihah Sitta books (owner 29-11-2026): sihahsittamusannifur (Bilal Abd al-Hayy Hasani Nadwi) and sihahsittayunusur (Aziz Yunus Madani).
usage (repo root): python3 tools/addbook/tazkira3/build.py <sihah.json> <sitta.json>   then tools/order_tail.py, tools/rehash.py
Footnote marks: sitta = black circle glyphs (placed by glyph order, pages in anchors.ANCH by phrases read from the 320 dpi scan),
sihah = «(۱)» in the text matched to the page notes by value/order, a mark whose note is printed on the previous page uses that page's leftover."""
import os,sys,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
from anchors import ANCH,DISPLACED,locate,norm_map
G='❶❷❸❹❺❻❼❽❾❿⓫⓬⓭⓮⓯'
NUMPG={33,34}
PUNC='۔”“"’‘.،'
def pn(s): return num(s)
def prep(t,arabic=False):
    t=t.replace('‌','').replace('ـ','')
    return digits(t)
def prep_note(t): return sayyidna(quotes(digits(t))).strip()
def arq(t):
    """straight quotes inside an Arabic-script block -> « » (alternating); odd count -> neighbour rule"""
    t=t.replace('ـ','')
    n=t.count('"')
    if n and n%2==0:
        parts=t.split('"');o=parts[0]
        for j,x in enumerate(parts[1:]): o+=('«' if j%2==0 else '»')+x
        return o
    return t
def finish(t,arabic=False):
    if arabic: t=arq(t)
    return sayyidna(quotes(t))
# ---------------------------------------------------------------- sitta
def sitta_pages(d,bk):
    out=[]   # (section title, printed page, [blocks]) blocks: dict(k,t,tuk,ar)
    for h in d['hissay']:
        for p in h['safhat']:
            n=pn(p['safha']);notes=[bk.nid(prep_note(x['matn'])) for x in p['hawashi']]
            bl=[];bi=0;nlist=0
            raw=[]
            for b in p['blocks']:
                q=b['qism']
                if q=='surkhi':
                    if b.get('urdu','').strip(): raw.append(dict(k='h',t=b['urdu'].strip(),tuk=False,ar=False,ini=False))
                    continue
                if q=='ayat':
                    ref=b.get('hawala','').strip().strip('()');raw.append(dict(k='v',t=b['matn'].strip()+(' ['+digits(ref)+']' if ref else ''),tuk=False,ar=True,ini=False));continue
                t=b.get('matn','');ar=b.get('zaban')=='arabic'
                t2=t.lstrip();ini=bool(t2) and t2[0] in G
                if ini: t2=t2[1:].lstrip()
                raw.append(dict(k='p',t=t2,tuk=bool(b.get('tukra')),ar=ar,ini=ini,disp=(ini and n in DISPLACED)))
            if n==158: raw.append(dict(k='p',t='’’امام ابو داؤد رحمہ اللہ کے فضائل بہت زیادہ ہیں اور اہل مرتبہ میں ان کا رتبہ بہت بڑا ہے اور جو میں نے ان کے علم و فضل کے بارے یہاں ذکر کیا ہے، اور یکے بعد دیگرے کبار علماء کے جو اقوال میں نے ذکر کیے ہیں یہ بہت کم ہے۔‘‘',tuk=False,ar=False,ini=False))
            if n==315 and raw and raw[0]['k']=='h': raw[0]['k']='p'
            # bullets
            k=0
            for r in raw:
                if r['k']!='p': continue
                if r['ini'] and not r.get('disp'):
                    k+=1;r['t']=(('%s: '%ud(k)) if n in NUMPG else '❀ ')+r['t']
            # marks
            if n in ANCH:
                for r in raw:
                    if r['k']=='p': r['t']=''.join(c for c in r['t'] if c not in G)
                for r in raw: r['t']=prep(r['t'],r['ar']) if r['k']=='p' else r['t']
                for i,a in enumerate(ANCH[n]):
                    ph,kk=(a if isinstance(a,tuple) else (a,0));c=0;done=False
                    for r in raw:
                        if r['k']!='p': continue
                        j=0
                        while True:
                            pos=locate(r['t'],ph,j)
                            if pos is None: break
                            if c==kk:
                                while pos<len(r['t']) and r['t'][pos] in PUNC: pos+=1
                                r['t']=r['t'][:pos]+'\x01%d\x02'%notes[i]+r['t'][pos:];done=True;break
                            c+=1;j+=1
                        if done: break
                    assert done,(n,ph)
                assert len(ANCH[n])==len(notes),(n,len(ANCH[n]),len(notes))
            else:
                seq=[]
                for r in raw:
                    if r['k']!='p': continue
                    s=''
                    for ch in r['t']:
                        if ch in G: s+='\x05'
                        else: s+=ch
                    r['t']=prep(s,r['ar']);seq.append(r['t'].count('\x05'))
                tot=sum(seq)
                assert tot==len(notes),(n,tot,len(notes))
                it=iter(notes)
                for r in raw:
                    if r['k']=='p': r['t']=re.sub('\x05',lambda m:'\x01%d\x02'%next(it),r['t'])
            for r in raw:
                if r['k']=='h': r['t']=digits(r['t'])
                if r['k']=='v': pass
            out.append((h['unwan'],n,raw))
    return out
# ---------------------------------------------------------------- sihah
MK=re.compile(r'\(([۰-۹]{1,2})\)')
def sihah_pages(d,bk):
    out=[];pend=[]
    for h in d['hissay']:
        for p in h['safhat']:
            n=pn(p['safha']);nt=[(num(x['nishan']),bk.nid(prep_note(x['matn']))) for x in p['hawashi']]
            raw=[]
            for b in p['blocks']:
                q=b['qism']
                if q=='surkhi':
                    if b.get('urdu','').strip(): raw.append(dict(k='h',t=b['urdu'].strip(),tuk=False,ar=False))
                    continue
                if q=='ayat':
                    ref=b.get('hawala','').strip().strip('()');raw.append(dict(k='v',t=b['matn'].strip()+(' ['+digits(ref)+']' if ref else ''),tuk=False,ar=True));continue
                raw.append(dict(k='p',t=b.get('matn',''),tuk=bool(b.get('tukra')),ar=b.get('zaban')=='arabic'))
            for r in raw:
                if r['k']=='p': r['t']=prep(r['t'],r['ar'])
            # candidate marks
            cand=[]
            for bi,r in enumerate(raw):
                if r['k']!='p': continue
                for m in MK.finditer(r['t']): cand.append((bi,m.start(),m.end(),num(m.group(1))))
            assign={}  # cand index -> note id
            ci=0;used=set()
            # leftover notes of the previous page: marks in the first paragraph block
            first=next((i for i,r in enumerate(raw) if r['k']=='p'),None)
            for pv,pid in list(pend):
                for j,c in enumerate(cand):
                    if j in used or c[0]!=first or c[3]!=pv: continue
                    assign[j]=pid;used.add(j);pend.remove((pv,pid));break
            pend=[]
            rest=[j for j in range(len(cand)) if j not in used]
            if len(rest)==len(nt) and nt:
                for j,(v,i) in zip(rest,nt): assign[j]=i
                left=[]
            else:
                left=[];pos=0
                for v,i in nt:
                    hit=None
                    for j in rest[pos:]:
                        if cand[j][3]==v: hit=j;break
                    if hit is None: left.append((v,i));continue
                    assign[hit]=i;pos=rest.index(hit)+1
            lastp=max((i for i,r in enumerate(raw) if r['k']=='p'),default=None)
            nextpage_mark=None
            # notes that found no mark: carry to next page (mark expected in its first block) else unnumbered lead note
            pend=left
            # build texts
            for bi,r in enumerate(raw):
                if r['k']!='p': continue
                t=r['t'];o='';pos=0
                for j,c in sorted(((j,c) for j,c in enumerate(cand) if c[0]==bi and j in assign),key=lambda x:x[1][1]):
                    o+=t[pos:c[1]]+'\x01%d\x02'%assign[j];pos=c[2]
                r['t']=o+t[pos:]
            out.append((h['unwan'],n,raw,pend))
    return out
def assemble(bk,pages,sihah=False):
    cur_sec=None;pars=[];carry=None;lead=[]
    flat=[]
    for idx,pg in enumerate(pages):
        sec,n,raw=pg[0],pg[1],pg[2]
        if sec!=cur_sec:
            if pars or carry: pass
            flat.append(('SEC',sec));cur_sec=sec
        for r in raw: flat.append(('B',r))
    # join tukra paragraphs
    res=[];prev=None
    for kind,x in flat:
        if kind=='SEC': res.append(('SEC',x));prev=None;continue
        if prev is not None and prev['tuk'] and x['k']=='p' and prev['k']=='p':
            sp='' if prev['t'].endswith(' ') or x['t'].startswith(' ') else ' '
            prev['t']+=sp+x['t'];prev['tuk']=x['tuk'];continue
        res.append(('B',x));prev=x
    out=[];
    for kind,x in res:
        if kind=='SEC':
            if out: bk.emit(out)
            out=[];bk.sec(x);continue
        t=x['t']
        if x['k']=='h': out.append('\x04§'+t if False else '§'+t)
        else: out.append(finish(t,x['ar']))
    bk.emit(out)
def run(sihah_path,sitta_path):
    d1=json.load(open(sihah_path,encoding='utf-8'));d2=json.load(open(sitta_path,encoding='utf-8'))
    b1=Book();pg=sihah_pages(d1,b1)
    # leftover notes that never found a mark -> unnumbered lead lines placed at the page's last paragraph
    fixed=[]
    for i,(s,n,raw,pend) in enumerate(pg):
        for v,nid in pend:
            tgt=None
            if i+1<len(pg):
                nraw=pg[i+1][2]
            rep.append('sihah p.%s: note %s has no mark in the text (shown as unnumbered line)'%(ud(n),ud(v)))
            lp=[r for r in raw if r['k']=='p']
            if lp: lp[-1]['t']+='\x03%d\x02'%nid
        fixed.append((s,n,raw))
    assemble(b1,fixed,True)
    b1.write('sihahsittamusannifur',{"ar":"الصحاح الستة ومصنفوها","ur":"صحاح ستہ اور ان کے مصنفین","en":"Sihah Sitta and Their Authors (Urdu)",
      "sub":{"ur":"بلال عبد الحی حسنی ندوی — مقدمہ: مولانا سید محمد واضح رشید حسنی ندوی","ar":"بلال عبد الحي الحسني الندوي — مقدمة: محمد واضح رشيد الحسني الندوي","en":"Bilal Abdul Hayy Hasani Nadwi — foreword: Muhammad Wazih Rashid Hasani Nadwi"}})
    b2=Book();pg=sitta_pages(d2,b2);assemble(b2,pg)
    b2.write('sihahsittayunusur',{"ar":"الصحاح الستة (بالأردية)","ur":"صحاح ستہ","en":"Sihah Sitta (Urdu)",
      "sub":{"ur":"عزیر یونس المدنی — نظر ثانی: حافظ محمد امین","ar":"عزير يونس المدني — مراجعة: الحافظ محمد أمين","en":"Aziz Yunus Madani — revised by Hafiz Muhammad Amin"}})
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'report.txt'),'w',encoding='utf-8').write('\n'.join(rep))
    print('\n'.join(rep[-6:]))
if __name__=='__main__': run(sys.argv[1],sys.argv[2])
