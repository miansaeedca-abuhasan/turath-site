#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""«بستان المحدثین» (Shah Abdul Aziz Dehlawi; Urdu tr. Abdul Sami' Deobandi; Arabic tr./notes Dr Muhammad Akram Nadwi; owner 30-12-2026)
usage (repo root): python3 tools/addbook/bustan/build.py <json>  then tools/order_tail.py, tools/rehash.py, bump sw.js
Sections: front matter pieces, the 113 numbered books, appendix, sources. Footnote marks (n) / ☆ are matched to the notes IN ORDER (same number, first unused);
a ☆ in a line with Urdu words is a note mark, a ☆ in an Arabic-only line is a verse separator (left as is); unmatched notes = lead lines of the notes box."""
import os,sys,json,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','tazkira3'))
from common import *
import common
UDg='۰۱۲۳۴۵۶۷۸۹'
def n_ud(s): return int(''.join(str(UDg.index(c)) for c in s if c in UDg))
D=json.load(open(sys.argv[1],encoding='utf-8'));rep=common.rep
TOK=re.compile(r'(\(([۰-۹]+)(?:-([۰-۹]+))?\)|☆)(?=\s)')
def split_notes(items):
    out=[]
    for it in items:
        it=it.strip();pos=[];last=None
        for m in TOK.finditer(it):
            if m.group(1)=='☆': pos.append((m.start(),m.end(),'☆',None));last=None;continue
            n=n_ud(m.group(2));hi=n_ud(m.group(3)) if m.group(3) else n
            if m.start()==0 or last is None and n==1 or last is not None and n==last+1:
                pos.append((m.start(),m.end(),n,hi));last=hi
        if not pos or pos[0][0]!=0: out.append(('☆0',it));continue   # unlabeled text
        for i,(a,b,lab,hi) in enumerate(pos):
            e=pos[i+1][0] if i+1<len(pos) else len(it)
            out.append((lab if lab=='☆' else (lab,hi),it[b:e].strip()))
    return out
def prep(t):
    t=t.replace('‌','').strip()
    t=re.sub(r'☆ ([^☆\n]{2,80}?) ☆',r'«\1»',t) if False else t
    return sayyidna(quotes(digits(t)))
def isark(line): return bool(BAD.search(line))
def process(book,title,text,fns):
    notes=split_notes(fns);used=[False]*len(notes)
    paras=['§'+title]
    def mark_for(lab):
        for i,(l,tx) in enumerate(notes):
            if used[i]: continue
            if lab=='☆' and l=='☆': used[i]=True;return i
            if lab!='☆' and isinstance(l,tuple) and l[0]<=lab<=l[1] and (lab==l[0]): used[i]=True;return i
        return None
    for para in re.split(r'\n\s*\n',text.strip()):
        lines=[]
        for ln in para.split('\n'):
            if not ln.strip(): continue
            def f(m):
                lab='☆' if m.group(0)=='☆' else n_ud(m.group(2))
                if lab=='☆' and not isark(ln): return m.group(0)
                i=mark_for(lab)
                return m.group(0) if i is None else '\x01%d\x02'%book.nid(prep(notes[i][1]))
            ln2=re.sub(r'\(([۰-۹]+)\)|☆',lambda m:f(type('M',(),{'group':lambda s,k=0:(m.group(0) if k==0 else m.group(1) if k==2 else m.group(0)) })()) if True else '',ln)
            lines.append(prep(ln2))
        if lines: paras.append('\n'.join(lines))
    for i,(l,tx) in enumerate(notes):
        if not used[i]:
            rep.append((title,'note without mark',l,tx[:40]));paras.append('\x03%d\x02'%book.nid(prep(tx)))
    return paras
book=Book()
fm=D['front_matter']
pieces=[]
cover=fm[:3]
book.sec('سرورق')
book.emit(process(book,'سرورق','\n\n'.join(x['text'] for x in cover),[]))
for x in fm[3:]:
    book.sec(x['title'].lstrip('[').strip())
    book.emit(process(book,x['title'].lstrip('[').strip(),x['text'],x['footnotes']))
for x in D['sections']:
    t=x['title'].strip()
    book.sec('%s۔ %s'%(x['number'],t))
    book.emit(process(book,t,x['text'],x['footnotes']))
for x in D['appendix']:
    book.sec(x['title'].strip());book.emit(process(book,x['title'].strip(),x['text'],x['footnotes']))
for x in D['sources']:
    tx=re.sub(r'☆ ([^☆\n]{2,120}?) ☆',r'«\1»',x['text'])
    book.sec(x['title'].strip());book.emit(process(book,x['title'].strip(),tx,x['footnotes']))
meta={"ar":"بستان المحدثين","ur":"بستان المحدثین","en":"Bustan al-Muhaddithin (Urdu)","sub":{"ur":"امام الہند شاہ عبد العزیز محدث دہلوی رحمہ اللہ — اردو ترجمہ: مولانا عبد السمیع دیوبندی، عربی ترجمہ و حواشی: ڈاکٹر محمد اکرم ندوی","ar":"الإمام شاه عبد العزيز الدهلوي — ترجمة أردية","en":"Shah Abdul Aziz Muhaddith Dehlawi — Urdu translation Abdul Sami' Deobandi, notes Dr Muhammad Akram Nadwi"},
 "showpub":True,"pub":{"ur":"مفتی الہی بخش اکیڈمی، کاندھلہ","ar":"أكاديمية المفتي إلهي بخش، كاندهلة","en":"Mufti Ilahi Bakhsh Academy, Kandhla"}}
book.write('bustanmuhaddithinur',meta)
open(os.path.join(HERE,'report.txt'),'w',encoding='utf-8').write('\n'.join(map(repr,rep)))
print(rep[-1],len(rep))
