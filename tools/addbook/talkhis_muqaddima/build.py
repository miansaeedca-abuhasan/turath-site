#!/usr/bin/env python3
"""Talkhis al-Jami al-Kamil muqaddima (owner's .doc, 28-12-2026) -> data/mqdtk.js
usage: python3 build.py <file.doc>   (needs soffice for .doc -> .docx)"""
import sys,os,re,html,json,zipfile,subprocess,tempfile
src=sys.argv[1];tmp=tempfile.mkdtemp()
subprocess.run(['soffice','--headless','--convert-to','docx','--outdir',tmp,src],check=True,capture_output=True,timeout=110)
z=zipfile.ZipFile(os.path.join(tmp,os.path.splitext(os.path.basename(src))[0]+'.docx'))
x=z.read('word/document.xml').decode()
fx=z.read('word/footnotes.xml').decode()
SYM={'72':' صلى الله عليه وسلم ','74':' رضي الله عنه ','5b':'','5d':'','50':''}
FN={}
for m in re.finditer(r'<w:footnote [^>]*w:id="(-?\d+)"[^>]*>(.*?)</w:footnote>',fx,flags=re.S):
    s=''.join(html.unescape(t) for t in re.findall(r'<w:t[^>]*>([^<]*)</w:t>',m.group(2)))
    s=re.sub(r'^\s*\(\d+\)\s*','',s).strip()
    if s: FN[m.group(1)]=re.sub(r'\s+',' ',s)
def info(p):
    st=re.search(r'<w:pStyle w:val="([^"]+)"',p);jc=re.search(r'<w:jc w:val="(\w+)"',p)
    rs=[r for r in re.findall(r'<w:r[ >].*?</w:r>',p,flags=re.S) if '<w:t' in r]
    bold=bool(rs) and all(re.search(r'<w:b/>|<w:b w:val="(true|1)"',r) for r in rs)
    red='FF0000' in p
    return (st.group(1) if st else ''),(jc.group(1) if jc else ''),bold,red
rows=[]
for p in re.findall(r'<w:p[ >].*?</w:p>',x,flags=re.S):
    s='';orn=False
    for m in re.finditer(r'<w:t[^>]*>([^<]*)</w:t>|<w:sym [^>]*w:char="([0-9a-fA-F]+)"[^>]*/>|<w:footnoteReference [^>]*w:id="(-?\d+)"',p):
        if m.group(1) is not None: s+=html.unescape(m.group(1))
        elif m.group(2):
            c=m.group(2).lower();c=c[2:] if c.startswith('f0') else c
            if c=='5d': orn=True
            s+=SYM.get(c,'')
        else: s+='\uE000%s\uE001'%m.group(3)
    rows.append((s,orn,info(p)))
# text clean
def clean(s):
    s=re.sub(r'\(\uE000(-?\d+)\uE001\)',lambda m:'\uE000'+m.group(1)+'\uE001',s)
    s=s.replace('((','«').replace('))','»')
    if s.count('"')%2==0 and s.count('"'):
        t=''
        o=True
        for ch in s:
            if ch=='"': t+='«' if o else '»';o=not o
            else: t+=ch
        s=t
    s=s.replace('لم يَمُتْ حتى يعملَه\uE000','لم يَمُتْ حتى يعملَه»\uE000')
    s=s.replace('«QURAN KI SHITAL CHHAYA','(QURAN KI SHITAL CHHAYA)')
    s=re.sub(r'[ \t\u00a0]+',' ',s).strip()
    s=re.sub(r' ([،.؛:؟!»)])',r'\1',s)
    s=re.sub(r'([«(]) ',r'\1',s)
    s=re.sub(r'(صلى الله عليه وسلم|رضي الله عنه)(?=[^\s،.؛:؟!»)\uE000])',r'\1 ',s)
    return s
out=[];started=False;pend=[];n=0;sect=[]
def flush():
    global pend
    if pend: out.append(['FN',pend]);pend=[]
for i,(s,orn,(st,jc,bold,red)) in enumerate(rows):
    t=clean(s)
    if not t: continue
    if not started:
        if t=='عرض المؤلف': started=True
        else: continue
    # footnote marks -> running numbers
    def rep(m):
        global n
        fid=m.group(1)
        if fid not in FN: return ''
        n+=1;pend.append(FN[fid]);return '{{%d}}'%n
    t=re.sub(r'\uE000(-?\d+)\uE001',rep,t)
    # kind
    short=len(t)<95
    if t in('عرض المؤلف','المقدمة المختصرة للجامع الكامل'): k='H1'
    elif re.match(r'^(وَصَلّى|وصلى)',t): k='P'
    elif re.search(r'عفا الله عنه$',t) or t=='المدينة المنورة المؤلف' or re.match(r'^المدينة المنورة\s+المؤلف',t): k='SIG'
    elif re.match(r'^السبب [^:]{1,15}:$',t): k='L'
    elif orn: k='H'
    elif i>=606 and re.match(r'^(الطبعة|والطبعة|وله|وطبع|وتُرجِم|تأليف)',t): k='LI'
    elif st=='Heading1' and jc=='center' and short: k='H'
    elif (bold or st=='Heading1') and short and not re.search(r'[.؟:]$',t): k='H2'
    elif red and bold and short and not t.endswith(':'): k='H2'
    elif short and 374<=i<=606 and not t.endswith('.') : k='LI'
    elif re.match(r'^(\d{1,2})\s*[-.]\s*\S',t): k='LI'
    else: k='P'
    if k in('H1','H') : flush()
    out.append([k,t])
flush()
# FN rows right before heading belong to section end; ensure pend flushed before heading: done
with open(os.path.join(os.path.dirname(__file__),'..','..','..','data','mqdtk.js'),'w') as f:
    f.write('TURATH_MQDTK('+json.dumps(out,ensure_ascii=False,separators=(',',':'))+');\n')
import collections
print(len(out),collections.Counter(k for k,_ in out),'notes',n)
for k,t in out:
    if k in('H1','H','H2','L'): print(k,t[:70])
