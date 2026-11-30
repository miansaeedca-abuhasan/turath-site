# -*- coding: utf-8 -*-
"""cleaning of the OCR-like JSON of «حدیث اور محدثین»: page-header noise, symbol lines, heading detection from the printed contents"""
import re,json
HK=re.compile('[ً-ْٰٓ-ٕ]')
def nz(s):
    s=HK.sub('',s)
    s=re.sub(r'[\s‌‍⁠ـ:：،,\.۔"“”‘’«»()\[\]﴿﴾\-—!؟?]','',s)
    return s.replace('ي','ی').replace('ى','ی').replace('ك','ک').replace('ة','ہ').replace('ۃ','ہ').replace('ه','ہ').replace('أ','ا').replace('إ','ا').replace('آ','ا')
NOISE_TOK=re.compile(r'^(?:[A-Za-z]{1,4}|[0-9]+|[^\w\s]|ما|مه|مل|وا|ملي|م|ر|ک|ل|ا|ہ|ں|الالالا|ما مه)$')
def is_noise_line(s,pn):
    """header scrap: page number + ornament misreads; symbol-only lines"""
    t=s.strip()
    if not t: return True
    # only symbols / latin / digits / short misread letters
    toks=t.split()
    if all(NOISE_TOK.match(x) or re.fullmatch(r'[0-9\.\*•~<>✔⊙₤\[\]\{\}]+',x) for x in toks):
        # a bare number that is not the page number may be a list number -> keep unless page header zone handled by caller
        return True
    # tokens that mix page number with symbols, e.g. «2465» «₤472» «. 466» «459 20459 ~»
    if re.fullmatch(r'[0-9\s\.\*•~<>✔⊙₤\[\]\{\}A-Za-z]+',t): return True
    return False
def clean_page(x,report):
    pn=x['page']+4
    ls=[l for l in x['main'].split('\n')]
    out=[];hdr=True
    for i,l in enumerate(ls):
        s=l.strip()
        if i<6 and not (s in ('"','”','“','۔') or (re.fullmatch(r'\d{1,2}',s) and s!=str(pn)[-2:] and s!=str(pn))):
            core=re.sub(r'\[[0-9]+\]','',s)
            if is_noise_line(core,pn) or s==str(pn) or s==str(pn)+'.':
                if s!=str(pn) and s!=str(pn)+'.': report.append((x['page'],'drop-header',s))
                if re.search(r'\[[0-9]+\]',s): report.append((x['page'],'mark-in-noise',s))
                continue
        elif re.fullmatch(r'[\.\*•~<>✔⊙₤\{\}\s]+',s) or re.fullmatch(r'\{\d\}',s):
            report.append((x['page'],'drop-symbol',s));continue
        out.append(l)
    return out

TERM=tuple('۔.؟?!:؛”“"’‘)]﴾»')
def lone_fix(lines,page,report):
    """lone quote / danda / small-number lines (OCR leftovers)"""
    out=[]
    for i,l in enumerate(lines):
        s=l.strip()
        if s in ('"','”','“'):
            prev=out[-1].rstrip() if out else ''
            nxt=lines[i+1].strip() if i+1<len(lines) else ''
            if s!='“' and (not prev or prev.endswith(TERM) or re.search(r'\[[0-9]+\]$',prev) or re.search(r'[ً-ْ]',prev)) :
                # opening quote of the next line
                lines[i+1]='”'+nxt if i+1<len(lines) else nxt
                report.append((page,'lone-quote->open',(prev[-25:],nxt[:25])))
            else:
                report.append((page,'lone-quote dropped',(prev[-25:],nxt[:25])))
            continue
        if s=='۔' and out:
            out[-1]=out[-1].rstrip()+'۔';report.append((page,'lone-danda joined',out[-1][-30:]));continue
        if re.fullmatch(r'\d{1,2}',s) and i>0:
            report.append((page,'lone-number dropped',(s,out[-1][-25:] if out else '')));continue
        out.append(l)
    return out
