#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""«سیرت محدثین» -> `seeratmuhaddithinur` (owner 30-11-2026). The file gives no author/publisher (title only from the file name).
usage (repo root): python3 tools/addbook/seerat_muhaddithin/build.py <Seerat-e-Mohaddiseen_Corrected.json>
then tools/order_tail.py, tools/rehash.py.  JSON page n = printed page n+2 (contents = JSON 1-2, body from JSON 3 = printed 5)."""
import os,sys,json,re
HERE=os.path.dirname(os.path.abspath(__file__))
H=os.path.join(HERE,'..','hadith_muhaddithin')
sys.path.insert(0,HERE);sys.path.insert(0,H);sys.path.insert(0,os.path.join(HERE,'..','tazkira3'));sys.path.insert(0,os.path.join(HERE,'..','..','pages'))
from common import *
import common
from clean import HK,TERM
KEY='seeratmuhaddithinur'
# sections: printed page -> title, from the printed contents (OCR slips fixed: طلمنکی, دحیم, حمال – read from the PDF contents/body pages)
SEC=[(5,'محدثین کرام کی جناب میں'),(34,'امام بخاری رحمہ اللہ (۱۹۴۔۲۵۶ھ)'),(104,'امام مسلم رحمہ اللہ (۲۰۴۔۲۶۱ھ)'),
(130,'قُرَّةُ الْعَيْنَيْنِ فِي حُكْمِ أَحَادِيثِ الصَّحِيحَيْنِ'),(152,'امام ابو داود رحمہ اللہ (۲۰۲۔۲۷۵ھ)'),(186,'امام نسائی رحمہ اللہ (۲۱۵۔۳۰۳ھ)'),
(195,'امام ترمذی رحمہ اللہ (۲۰۹۔۲۷۹ھ)'),(220,'امام ابن ماجہ رحمہ اللہ (۲۰۹۔۲۷۳ھ)'),(232,'امام یحییٰ بن معین رحمہ اللہ (۱۵۸۔۲۳۳ھ)'),
(243,'امام الائمہ ابن خزیمہ رحمہ اللہ (۲۲۳۔۳۱۱ھ)'),(284,'امام وکیع بن جراح رحمہ اللہ (۱۲۹۔۱۹۷ھ)'),(301,'امام ابن الجارود رحمہ اللہ (۲۳۰۔۳۰۷ھ)'),
(305,'امام طلمنکی رحمہ اللہ (۳۳۹۔۴۲۹ھ)'),(327,'امام طبری رحمہ اللہ (۲۲۴۔۳۱۰ھ)'),(356,'امام فلاس رحمہ اللہ (۱۶۰۔۲۴۹ھ)'),
(361,'حافظ ساجی رحمہ اللہ (۲۲۰۔۳۰۷ھ)'),(367,'امام دحیم رحمہ اللہ (۱۷۰۔۲۵۴ھ)'),(372,'حافظ ابن صاعد رحمہ اللہ (۲۲۸۔۳۱۸ھ)'),
(379,'امام ابوالشیخ ابن حیان رحمہ اللہ (۲۷۴۔۳۶۹ھ)'),(386,'حافظ موسیٰ بن ہارون حمال رحمہ اللہ (۲۱۴۔۲۹۴ھ)'),
(391,'امام محمد بن اسحاق سراج رحمہ اللہ (۲۱۸۔۳۱۳ھ)'),(397,'امام ابن جوصا رحمہ اللہ (۲۳۰۔۳۲۰ھ)')]
SUBH=re.compile(r'^(نام\s*(و|،)?\s*نس[بت]|ولادت|وفات|تلامذہ|اساتذہ|تصانیف|تعریف\s*و|توصیف\s*و|توثیق\s*و|عقیدہ|شروحات|جلالت|علمی اسفار|اساتذہ کرام|مستخرجات|استدراکات|امتیازات|خصائص)[^۔]{0,40}:\s*$')
DATE=re.compile(r'^\(\s*[۰-۹]+\s*(ھ)?\s*[-–۔ـ]\s*[۰-۹]+\s*ھ?\s*\)$')
AR=re.compile('[ً-ْ]')
def nz(s): return re.sub(r'[^ء-ي]','',AR.sub('',s))
def clean_lines(c,pr):
    out=[]
    for l in c.split('\n'):
        s=l.strip()
        if not s: continue
        if s==str(pr): continue
        out.append(s)
    return out
def is_title_line(s,title,pending):
    # name line / date line of the section heading (body order is sometimes mixed)
    if DATE.match(s): return True
    t=nz(title.split('(')[0])
    n=nz(s)
    a_,b_=s.split()[:2],title.split()[:2]
    if len(s.split())<=9 and a_==b_ and not re.search('[:۔]$',s): return True
    return bool(n) and len(n)>=6 and (n==t or (t.startswith(n[:12]) and len(n)<=len(t)+4) ) and not re.search('[:۔]$',s)
def para_join(prev,cur):
    p=prev.rstrip()
    if not p or p.endswith(TERM): return False
    if p.endswith(('۔','.','؟','!',':','“',')')) and not AR.search(p[-12:]): return False
    ap,ac=bool(AR.search(prev)),bool(AR.search(cur))
    return True
URONLY=set('ےٹڈڑںھہۃیکگچپژ')
def isar(w):
    return len(AR.findall(w))>=2 and not (set(w)&URONLY)
def depth(p):
    d=0
    for ch in p:
        if ch=='”': d+=1
        elif ch=='“' and d>0: d-=1
    return d
def fix_quotes(p,rep,pr,carry=0):
    # unmatched closing “ -> add the opening ” before the Urdu clause (after the last vocalised Arabic word or colon)
    res=p;guard=0
    while guard<6:
        guard+=1;dep=carry;pos=None
        for i,ch in enumerate(res):
            if ch=='”': dep+=1
            elif ch=='“':
                if dep>0: dep-=1
                else: pos=i;break
        if pos is None: break
        seg=res[:pos];ws=list(re.finditer(r'\S+',seg));ins=0;how='start'
        for m in reversed(ws):
            w=m.group(0)
            if w.startswith('[') and not w.endswith(']'): continue
            if (len(w)>1 and w.endswith((':','：')) and not w.startswith('[')) or isar(w) or w in ('.','؛') or w.endswith('﴾'):
                ins=m.end();how='after '+w[-6:];break
        rest=res[ins:]
        res=res[:ins]+(' ' if ins and not rest.startswith(' ') else '')+'”'+rest.lstrip()
        rep.append((pr,'quote opened',how,res[max(0,ins-15):ins+25]))
    return res
VREF=re.compile(r'﴾\s*[\(\[]?\s*([^\(\)\[\]\d۰-۹﴾﴿]{2,30}?)\s*:\s*([۰-۹]+(?:\s*[-–]\s*[۰-۹]+)?)\s*[\)\]]?')
def verses(t):
    t=VREF.sub(lambda m:'﴾ [%s: %s]'%(m.group(1).strip(),m.group(2).replace(' ','')),t)
    # unbracketed vocalised verse followed by (Surah : ۲-۳)
    def f(m):
        a=m.group(1)
        if len(AR.findall(a))<6 or '﴿' in a: return m.group(0)
        return '﴿'+a.strip()+'﴾ [%s: %s]'%(m.group(2).strip(),m.group(3).replace(' ',''))
    return re.sub(r'^([^؀-ۿ]*(?:[ء-يً-ْ\s\*،.]{20,}?))\s*\(\s*([^\(\)\d۰-۹]{2,20}?)\s*:\s*([۰-۹]+(?:\s*[-–]\s*[۰-۹]+)?)\s*\)\s*$',f,t)
def main(path):
    D=json.load(open(path,encoding='utf-8'));rep=[];common.rep=rep
    import align as align_pg
    book=Book();starts=dict(SEC);pgv=[];nsay=0;carry=0
    for x in D[2:]:
        pr=x['page']+2;ls=clean_lines(x['content'],pr)
        title=starts.get(pr)
        if title:
            book.sec(title)
            body=[];subh=[];gone=0
            for s in ls:
                if gone<2 and is_title_line(s,title,0): gone+=1;continue
                body.append(s)
            # print order: title first, then «نام و نسب…» sub-heading (the file sometimes lists it before the title)
            ls=['§'+title]+body
            if gone<2: rep.append((pr,'section title lines found',gone))
        paras=[]
        for s in ls:
            if s.startswith('§'): paras.append(s);continue
            if SUBH.match(s) and len(s.split())<=7: paras.append('§'+s);continue
            s=re.sub(r'(\([^()]*[:،][^()]*\))\s+(?=(?:امام|حافظ|علامہ|شیخ|قاضی|سیدنا|ابو|ابن)\s)',r'\1\n',s)
            if '\n' in s:
                a,b=s.split('\n',1)
                if paras and not paras[-1].startswith('§') and para_join(paras[-1],a): paras[-1]+=' '+a
                else: paras.append(a)
                paras.append(b);continue
            if paras and not paras[-1].startswith('§') and para_join(paras[-1],s): paras[-1]+=' '+s
            else: paras.append(s)
        for i in range(2,len(paras)):
            a,b,c=paras[i-2],paras[i-1],paras[i]
            if re.match(r'^\(.{3,90}\)$',c) and re.search(r'[:：]$',b) and not b.startswith('§') and a.rstrip().endswith('“'):
                paras[i-1],paras[i]=c,b;rep.append((pr,'reference moved before lead line',c[:30]))
        out=[];first=True
        for p in paras:
            if p.startswith('§'): out.append('§'+sayyidna(quotes(digits(p[1:]))));continue
            p=verses(p);p=fix_quotes(p,rep,pr,carry if first else 0);first=False
            carry=depth(p) if False else carry
            out.append(sayyidna(quotes(digits(p))))
        carry=1 if (paras and not paras[-1].startswith('§') and depth(paras[-1])>0 and (paras[-1].count('”')>paras[-1].count('“'))) else 0
        book.flush(out);pgv.append((1,pr))
    book.write(KEY,{"ar":"سیرت محدثین","ur":"سیرت محدثین","en":"Seerat-e-Muhaddithin (Urdu)","sub":{"ur":"","ar":"","en":""}})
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
    open(os.path.join(HERE,'report.txt'),'w',encoding='utf-8').write('\n'.join(map(repr,rep)))
    print(len(pgv),'rows',len(rep),'report lines')
if __name__=='__main__': main(sys.argv[1])
