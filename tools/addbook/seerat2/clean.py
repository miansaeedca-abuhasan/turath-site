"""Cleaning of the 6-volume Seerat Encyclopedia JSON (owner files volN_Corrected.json, 01-12-2026)."""
import re
def norm(s):
    s=re.sub(r'[ً-ٰٟۖ-ۭ‌-‏⁠]','',s)
    s=s.replace('ي','ی').replace('ى','ی').replace('ك','ک').replace('ە','ہ').replace('ه','ہ').replace('ھ','ہ').replace('ۃ','ہ').replace('ة','ہ').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ؤ','و').replace('ئ','ی').replace('ۓ','ی').replace('ے','ی')
    s=re.sub(r'[^ء-يٮ-ۿ0-9a-zA-Z]','',s)
    return s
DIG=str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩','01234567890123456789')
HW={'الله','اللہ','محمد','رسول','اسول','اسور','اسوں','j','سور','ور','سورة','اور','ول','و','ر','ل','ا','اسل','اسر'}
BOOKH=re.compile(r'(اللؤلؤ|اللولو|اللولوة|المكنون|المکنون)')
def is_noise_line(l,page):
    t=l.strip()
    if not t: return True
    u=t.translate(DIG)
    if re.fullmatch(r'[|\s\d\-]*',u) and re.search(r'\d',u) and abs(int(re.sub(r'\D','',u) or 0)-page)<=1: return True
    if re.fullmatch(r'[|\s]*',t): return True
    toks=[w for w in re.split(r'[\s|]+',t) if w]
    if toks and any(not re.fullmatch(r'[\d٠-٩۰-۹]+',w) for w in toks) and all(w.lower() in HW or re.fullmatch(r'[\d٠-٩۰-۹]+',w) for w in toks): return True
    if BOOKH.search(t) and len(t)<100: return True
    return False
def clean(lines,page,chap,opener_idx=None):
    L=[l.strip() for l in lines if l.strip()]
    out=[];n=len(L)
    for i,l in enumerate(L):
        edge=i<5 or i>=n-3
        toks=[w for w in re.split(r'[\s|]+',l.strip()) if w]
        if toks and len(l)<20 and all(w in HW for w in toks) and not re.fullmatch(r'ا|و|ر|ل',l.strip()): continue
        if re.match(r'^(اللولو|اللؤلؤ|اللولوة)\S*\s+(المكنون|المکنون)',l.strip()) and len(l)<100: continue
        if re.fullmatch(r'باب|[A-Za-z]',l.strip()) and opener_idx is None: continue
        if edge and is_noise_line(l,page): continue
        out.append(l)
    # side tab «باب N» (not the opener): drop at both edges
    if opener_idx is None:
        k=0
        while k<len(out):
            edge=True
            m=re.fullmatch(r'باب\s*:?\s*([\d۰-۹٠-٩]+)',out[k])
            if edge and m and int(m.group(1).translate(DIG))<=chap: out.pop(k);continue
            if edge and out[k]=='باب' and k+1<len(out) and re.fullmatch(r'[\d۰-۹٠-٩]{1,2}',out[k+1]): out.pop(k);out.pop(k);continue
            k+=1
    return out
