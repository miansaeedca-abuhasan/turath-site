#!/usr/bin/env python3
"""Seerat Encyclopedia jild 8-10 (owner 29-11-2026, raw «hawashi» JSON {page,main,footnotes}; page = PDF page, printed page = page-2).
Writes SeeratEncyclopediaVol<N>_Mukammal.json ({page=printed, content}) into the output folder, ready for build.py.
Only SAFE cleaning: site watermark / publisher footer lines, running headers, bare printed-page number lines, printed contents pages (scrambled in the text layer),
cover/credit pages; chapter openers rebuilt from the printed contents. Honorific restoration only for unambiguous glyph-garble tokens right after «رسول اللہ».
Usage: convert_new.py <out folder> <jild8.json> <jild9.json> <jild10.json>"""
import sys,os,re,json
from collections import Counter
out=sys.argv[1];os.makedirs(out,exist_ok=True)
SRC=dict(zip((8,9,10),sys.argv[2:5]))
# chapters: (JSON page of the opener, title) – from the printed contents (printed page + 2)
CH={8:[(27,'غزوہ حدیبیہ'),(205,'شاہان عالم اور امرائے وقت کو دعوت اسلام'),(327,'غزوہ خیبر'),(467,'غزوہ ذات الرقاع'),(501,'عمرۃ القضاء سے پہلے کے سرایا')],
    9:[(25,'عمرۃ القضاء سے سریہ موتہ تک کے واقعات'),(89,'فتح مکہ'),(227,'غزوہ حنین'),(299,'غزوہ طائف'),(439,'غزوہ تبوک')],
    10:[(29,'عام الوفود (9 ہجری)'),(173,'حجۃ الوداع'),(303,'وفات النبی صلی اللہ علیہ وسلم'),(413,'رسول اللہ صلی اللہ علیہ وسلم کا خاندان')]}
FIRST={8:27,9:25,10:29}
WM=re.compile(r'(?i)k[ie]?t?[hi]?a?bo?s?unnat|kithbo|unnat\.com|^www\.|^\d{6}$')
FOOT=re.compile(r'^(محکم دلائل|مزین متنوع|سے مزین|پر مشتمل مفت|مشتمل مفت آن لائن|منفرد موضوعات)|مفت آن لائن مکتبہ')
RUNH=re.compile(r'^(باب|بات|اب|بابة)\s*[:：]?\s*\d{0,2}$|^(جلد|ل)\s*(ہشتم|هشتم|بشتم|نہم|نهم|دہم|دهم|8|9|10)$|^سی?[یيرۃ]*[تة]?\s*ان[سہ]ائ[یي]?\s*کلو|^سيرة\s*انسائ|^سیرت\s*انسائیکلوپیڈیا$')
GARB=['سلیم','صلی علیم','صلی علیہم','سی ایم','لی لی','لی ایم','کی ایم','ملی لیلم','سی لیلم','کی ٹیم','سائیڈ','کابینہ','سی تعلیم','سی لیلم','سی لیہ','صلی بی ام']
HON='صلی اللہ علیہ وسلم'
fixed=Counter()
def fix_hon(l):
    for g in GARB:
        pat=re.compile(r'(رسول اللہ|رسول اﷲ|اللہ کے رسول|نبی اکرم|نبی کریم|آپ)\s+'+re.escape(g)+r'(?=\s|[۔،:؛\.\)»]|$)')
        l,n=pat.subn(lambda m:m.group(1)+' '+HON,l)
        if n: fixed[g]+=n
    return l
for v,f in SRC.items():
    d=json.load(open(f,encoding='utf-8'));last=d[-1]['page']
    # lines repeated on many pages near page edges = running headers
    cnt=Counter()
    for e in d:
        L=[x.strip() for x in e['main'].split('\n') if x.strip()]
        for x in set(L[:3]+L[-3:]):
            if 6<=len(x)<45 and not re.fullmatch(r'[\d\s۰-۹\.\-]+',x): cnt[x]+=1
    runh={x for x,c in cnt.items() if c>=12}
    starts=dict(CH[v]);res=[];dropped=Counter()
    for e in d:
        p=e['page']
        if p<FIRST[v] or p>=last: dropped['front/back']+=1;continue
        pr=p-2
        L=[x.strip() for x in e['main'].split('\n') if x.strip()]
        L=[x for x in L if not WM.search(x) and not FOOT.search(x)]
        L=[x for x in L if not RUNH.match(x) and x not in runh]
        # bare printed page number (first occurrence)
        for i,x in enumerate(L):
            if x==str(pr): L.pop(i);break
        if p in starts:
            # drop the opener decoration («باب» / N / garbled title lines) and put our own two lines
            i=0
            while i<len(L) and i<8 and L[i]!='باب': i+=1
            if i<len(L) and L[i]=='باب':
                j=i+1
                if j<len(L) and re.fullmatch(r'[0-9۰-۹]+',L[j]): j+=1
                k=0
                while j<len(L) and k<2 and len(L[j])<60: j+=1;k+=1
                L=L[:i]+L[j:]
            n=[c[0] for c in CH[v]].index(p)+1
            L=['باب %d'%n,starts[p]]+L
        L=[fix_hon(x) for x in L]
        res.append({'page':pr,'content':'\n'.join(L)})
    json.dump(res,open(os.path.join(out,'SeeratEncyclopediaVol%d_Mukammal.json'%v),'w',encoding='utf-8'),ensure_ascii=False)
    print(v,len(res),'pages; running headers dropped:',len(runh),sorted(runh)[:6])
print('honorific tokens restored:',dict(fixed),sum(fixed.values()))
