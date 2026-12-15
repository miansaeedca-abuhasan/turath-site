"""Honorific repair for the OCR text of Musnad Abu Huraira (the printed book has small calligraphic honorific IMAGES;
the OCR turned them into garbage like «علی ایم», «ولی اللہ»). Rule based: anchor word + garbage span + stop word."""
import re
SAW='صلی اللہ علیہ وسلم'
RA='رضی اللہ عنہ'; RAA='رضی اللہ عنہا'; RAH='رضی اللہ عنہم'; RAM='رضی اللہ عنہما'
RH='رحمہ اللہ'; AS='علیہ السلام'
# tokens that are garbage when they stand after the Prophet's name (always garbage there)
G_SAW={'علیم','صلی','الم','علی','ایم','لی','سلیم','یم','الیم','صل','ٹیم','ملا','لیلی','سلم','سلام','عالم','سی','لا','ایلین','ایلیا','نیلم','امی','لیم','تعلیم','العلیم','ولیم','ام','ہم','ا','اہل','علم','نام','ہی','ایلیم','ہاں','ایلی','للی','نیم','لم','ٹیم','ٹی','علیہم','علیہ','عالیہ','اللہ','للہ','ال','الہ','ظلم','مایا','تم','خالق','حقیقی','کی','ی','الاللہ','لی','ایل','اہلی','سکی','مال','یتیم','کریم','ہو','الی','ی','ن','م','ھم','صلىاللہ','لل','لیلیٰ','لیلے','ایلے','نلم','ال','لہ','علی','اله','سلی','مہ','ہ','ہم','نے','کے','کا'}
STOP_SAW={'نے','کا','کی','کے','کو','سے','فرمایا','فرماتے','فرمان','کہ','کے،','نے،','ہی','بھی','کا،','سے،','کے۔','کو،','پر','نہ','ہے','تھے','تھا','تھی','اور','میں','کبھی','جب','تو','نماز','ایک'}
LEGIT_ALONE={'کی','کے','کا','کو','سے','نے','ہم','ا','اللہ','ہی','ام','ی','ن','م','ہ','نام','تم','ہو','علم','ظلم','مال','یتیم','کریم','اہل','خالق','حقیقی'}
def _tok(s): return s.split(' ')
def fix_saw(t):
    # 1. glued/partial forms: «صلی اللہصلى الله عليه وسلم», «صل اللہصلى…», «صلى الله عليه وسلم» -> one form
    t=re.sub(r'(?:صل[یى]?|ل[یى]|علی)?\s*(?:ا?ل?للہ|اللہ|الله)?\s*صلى\s*الله\s*عليه\s*وسلم',SAW,t)
    t=re.sub(r'صلى\s*الله\s*عليه\s*وسلم',SAW,t)
    # 2. anchor + garbage span
    anchors=r'(رسول اللہ|رسول اکرم|نبی کریم|نبی اکرم|رسول|نبی|آپ|محمد|نبی پاک|پیغمبر)'
    def span(m):
        head=m.group(1); rest=m.group(2); nxt=m.group(3)
        toks=rest.split()
        if not toks: return m.group(0)
        if all(x in G_SAW for x in toks):
            if len(toks)==1 and toks[0] in LEGIT_ALONE: return m.group(0)
            if toks[0] in ('نے','کا','کے','کو','سے','کی','ہم','ا') and len(toks)==1: return m.group(0)
            return head+' '+SAW+' '+nxt
        return m.group(0)
    st='|'.join(sorted(STOP_SAW,key=len,reverse=True))
    t=re.sub(anchors+r'\s+((?:\S+\s+){1,4}?)(?=('+st+r')(?:[\s،۔:)]|$))',lambda m:span(re.match(r'(.*?)\s+((?:\S+\s?)*)$',m.group(0)) and _mk(m)),t) if False else _anch(t,anchors)
    return t
LEGIT={'کی','کے','کا','کو','سے','نے','ہی','نام','تم','ہو','علم','ظلم','مال','کریم','اہل','نہ','میں','ہیں','اس','یہ','وہ','اور','ہے','کہ','کیا','کس','سب','مل','علی','لی','ہم','ا','اللہ','مسلم','لوگ','کام','کلام','علم','عمل','صلاح','سمیت','ٹی','سو','کوئی','کئی','سکتے','سکتا','سکتی'}
LSPAN={'نام','تم','یہ','ی','ن','ولم','للہ','مایا','علی','لی','ہم','ا','کی','اللہ','ام','ٹی','ہی'}
JUNK=re.compile(r'^[صلیىعمامہٹتنوکسئپںھجدظ]{1,8}$')
def isjunk(w):
    w=re.sub(r'[،۔:)]+$','',w)
    if w in ('علیم','صلی','الم','ایم','یم','الیم','صل','ٹیم','لیلی','عالم','عالیہ','علیہم','علیہ','ایلین','ایلیا','نیلم','لیم','تعلیم','العلیم','ولیم','ایلیم','ایلی','للی','نیم','سلیم','ملیم','مایا','اللہ','للہ','الہ','اله','ال','سلی'): return True
    if w in LEGIT: return False
    return bool(JUNK.match(w))
def _anch(t,anchors):
    t=t.replace('\n',' \n ');toks=[x for x in t.split(' ') if x!=''];out=[];i=0;n=len(toks)
    while i<n:
        w=toks[i];out.append(w)
        tail=' '.join(out[-2:])
        is_anchor = tail in ('رسول اللہ','نبی کریم','نبی اکرم','رسول اکرم','نبی پاک') or w in ('آپ','نبی','محمد','پیغمبر')
        if is_anchor:
            j=i+1;span=[]
            while j<n and len(span)<6 and (isjunk(toks[j]) or re.sub(r'[،۔:)]+$','',toks[j]) in LSPAN):
                span.append(toks[j]);j+=1
            # trailing legit-looking words belong to the sentence
            while span and span[-1] in ('نے','کا','کے','کو','سے','کی','ہی'): span.pop();j-=1
            if span and (len(span)>=2 or isjunk(span[0]) and span[0] not in LEGIT):
                nxt=re.sub(r'[،۔:)]+$','',toks[j]) if j<n else ''
                out.append(SAW);i=j;continue
        i+=1
    return ' '.join(out).replace(' \n ','\n')

# ---------------- companions (radiyallahu anhu), prophets/angels (alayhi as-salam) ----------------
import collections
FREQ=collections.Counter()
def set_freq(text):
    FREQ.clear(); FREQ.update(re.findall(r'[^\s،۔:؟!()\[\]"“”‘’]+',text))
SHORTJUNK={'یہ','یا','اللہ','ولی','علی','بنی','ضیا','علیہ','ٹی','ٹین','عالیہ','ہی','ڈی','دنیا','میل','ملا','لینے','دلیل','بلی','بی','این','ڈالی','خان','والا','نی','نیا','اول','لیا','علیم','علیہم','علیام','علیہا','ان','ای','ڈیانا','خیلیا','مخالفہیم','بنیانیم','نوی','لی','می','دی','بیا','یال','ڈھ','ما','ول','ویلی','للہ','الله','اله','الہ','ہ','نبی','انہ','ٹالا','ٹانڈہ','ٹیلنٹن','ٹی','یشفیہ','اے','لین','لینہ','لینڈ','ولا'}
STOP2=set('بیان فرماتے فرماتی فرمایا فرمانے نے کا کی کے کو سے کہتے کہتی روایت ہیں کہا بھی میں اور جو کہ پر ہے تھے تھا تھی نبی رسول آپ سنا دیکھا نماز کہا ،'.split())
MALE=r'(?:ابو ?ہریرہ|ابو ?بکر(?: صدیق)?|ابوبکرہ|عمر(?: فاروق| بن (?:ال)?خطاب)?|عثمان(?: بن عفان| غنی)?|علی(?: المرتضی| بن ابی طالب)?|معاویہ(?: بن ابی سفیان)?|امیر معاویہ|عبد ?اللہ بن (?:مسعود|عمر|عباس|عمرو(?: بن العاص)?|زبیر|سلام)|ابو ?سعید خدری|جابر(?: بن عبد ?اللہ(?: انصاری)?)?|ابو ?موسیٰ اشعری|ابو ?ذر غفاری|ابو ?درداء(?: انصاری)?|علاء بن (?:ال)?حضر ?می|عتبہ بن غزوان|قدامہ بن مظعون|خریم بن فاتک|طفیل بن عمرو دوسی|عکاشہ بن محصن|مسطح بن اثاثہ|سباع بن عرفہ|عبد ?الرحمن بن (?:ال)?ازہر|انس(?: بن مالک)?|ابو ?طلحہ|بلال(?: بن رباح)?|ابو ?رافع|عبد ?اللہ|ابو ?امامہ|عدی بن حاتم|ابو ?سفیان|خالد بن ولید|عمار بن یاسر|سلمان فارسی|ابو ?ایوب انصاری|براء بن عازب|ثوبان|ابن عمر|ابن عباس|ابن مسعود)'
FEM=r'(?:عائشہ(?: صدیقہ)?|فاطمہ(?: الزہراء)?|فاطمتہ الزہراء|حفصہ|ام سلمہ|زینب|خدیجہ|میمونہ|ام حبیبہ|صفیہ|جویریہ)'
PROPH=r'(?:آدم|موسیٰ|موسی|ابراہیم|یوسف|عیسیٰ|عیسی|یحییٰ|نوح|داؤد|داود|سلیمان|اسماعیل|اسحاق|یعقوب|لوط|ہارون|ایوب|زکریا|یونس|ادریس|ہود|صالح|شعیب|الیاس|یسع)'
ANG=r'(?:جبریل|جبرئیل|میکائیل|اسرافیل|ملک الموت)'
def _eat(toks,i,limit=4):
    """consume rare/garbage tokens starting at toks[i]; return (new index)"""
    j=i;k=0
    while j<len(toks) and k<limit:
        w=re.sub(r'[،۔:)(!؟]+$','',toks[j]); w0=re.sub(r'^[(]+','',w)
        if w0=='' : break
        if w0 in STOP2: break
        if w0 in SHORTJUNK or FREQ[w0]<=8: j+=1;k+=1;continue
        break
    return j
def _punc(w): return re.sub(r'^[^،۔:)!؟]*','',w)
def fix_ra(t):
    t=t.replace('\n',' \n ');toks=[x for x in t.split(' ') if x!='']
    # join split names: «سید نا» -> «سیدنا»; names are matched on joined token strings
    out=[];i=0;n=len(toks)
    def name_end(i,pat):
        # try to match a name pattern starting at toks[i..]; return end index or None
        for L in range(1,7):
            if i+L>n: break
            s=' '.join(toks[i:i+L])
            if re.fullmatch(pat,s): best=i+L
        return locals().get('best')
    while i<n:
        w=toks[i]
        if w in ('سیدنا','سید') and (w=='سیدنا' or (i+1<n and toks[i+1]=='نا')) or w in ('سیدہ','سیدتنا'):
            j=i+(2 if w=='سید' else 1);fem=w in ('سیدہ','سیدتنا')
            pats=[(FEM,RAA)] if fem else [(MALE,RA),(PROPH,AS),(ANG,AS),(FEM,RAA)]
            done=False
            for pat,hon in pats:
                e=name_end(j,pat)
                if e is None: continue
                ent=toks[i:e]
                # existing honorific words directly after the name?
                k=e
                while k<n and toks[k] in ('رضی','اللہ','عنہ','عنہا','عنہم','عنہما','علیہ','علیہا','السلام','علیہم'): k+=1
                k2=_eat(toks,k if k>e else e)
                tail=toks[k2-1] if k2>e else ''
                p=_punc(toks[k2-1]) if k2>e else ''
                out.extend(ent);out.append(hon+p);i=k2;done=True;break
            if done: continue
        out.append(w);i+=1
    return ' '.join(out).replace(' \n ','\n')
