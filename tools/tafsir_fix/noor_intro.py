#!/usr/bin/env python3
# Tafsir Noor al-Huda: عرض ناشر / تقریظ (registry `intro`): verses -> ﴿ ﴾ + [سورۃ: ۱۲]; hadith (( )) -> « »; رقم refs -> (۲۹۲۶).
# Letters of the text are NOT changed (garbled honorifics / spellings stay, owner checks on the printed page).
import re,json,sys
DRY='--dry' in sys.argv
meta=open('quran/meta.js',encoding='utf8').read()
names=[x[1] for x in json.loads(re.search(r'"surahs":(\[\[.*?\]\]),"juz"',meta).group(1))]
def key(n):
    n=re.sub('[ً-ٰٓـ]','',n)
    n=re.sub('[ةۃہھ]','ه',n);n=re.sub('[يیىے]','ي',n);n=n.replace('ک','ك')
    n=re.sub('[أإآٱ]','ا',n);n=re.sub(r'[\s\-_]','',n)
    return re.sub('^ال','',n)
IDX={key(n):i for i,n in enumerate(names,1)}
IDX[key('ابراهيم')]=14;IDX[key('الاسراء')]=17
UD=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
def sname(i):return names[i-1].replace('ة','ۃ').replace('ي','ی').replace('ى','ی')
URDU=set('ٹڈڑگپچژھۃہںےکیۓ')
def is_ar(w):
    return bool(w) and not any(c in URDU for c in w) and not re.search('[۔“”:]|[0-9۰-۹]',w) and re.search('[ء-يٱ]',w)
TAIL=re.compile(r'\s*\)+\s*\(\s*([^():\d]+?)\s*[:：]?\s*\(?\s*(\d+)\s*\)?\s*\)?\s*$')
st={'v':0,'h':0,'r':0}
def verse(p):
    m=TAIL.search(p)
    if not m:return None
    i=IDX.get(key(m.group(1)))
    if not i:return None
    body=p[:m.start()]
    ws=body.split(' ');k=len(ws)
    while k>0 and is_ar(ws[k-1]):k-=1
    ar=' '.join(ws[k:]).strip();lead=' '.join(ws[:k]).strip().rstrip('(').strip()
    if len(ar.split())<3:return None
    ar=ar.lstrip('(').strip()
    out=([lead] if lead else [])+['﴿%s﴾ [%s: %s]'%(ar,sname(i),m.group(2).translate(UD))]
    st['v']+=1;return out
def hadith(p):
    m=re.match(r'^\(\((.*?)\)\)\s*(\(.*\))$',p.strip())
    if m and re.search('[\u064B-\u0652]',m.group(1)):
        st['h']+=1;return ['«%s»'%m.group(1).strip(),ref(m.group(2))]
    m=re.match(r'^\(\((.*?)\)\)$',p.strip()) or re.match(r'^\(\((.*)$',p.strip()) or re.match(r'^\((.*?)\s*\)\)$',p.strip())
    if m and re.search('[ً-ْ]',m.group(1)):
        st['h']+=1;return ['«%s»'%m.group(1).strip()]
    return None
def ref(p):
    q=re.sub(r'،?\s*رقم\s*:\s*(\d+)',lambda m:' (%s)'%m.group(1).translate(UD),p)
    if q!=p:st['r']+=1
    return q
def fix(ps):
    out=[]
    for k,p in enumerate(ps):
        r=verse(p) or hadith(p)
        if r:out+=r;continue
        out.append(ref(p) if re.match(r'^\(.*\)$',p.strip()) else p)
    # translation paragraph following a verse: lacks the opening quote
    for k in range(1,len(out)):
        if out[k-1].startswith('﴿') and out[k].endswith('“') and not out[k].startswith('’’'):
            out[k]='’’'+out[k].lstrip('”“ ')[:-1].rstrip()+'‘‘'
        elif out[k-1].startswith('﴿') and out[k][:1] in '”“' and out[k].count('“')+out[k].count('”')>=2:
            q=re.sub('[”“]','',out[k],count=0) if False else out[k]
            a=re.search('[”“]',q[1:]).start()+1
            out[k]='’’'+q[1:a]+'‘‘'+q[a+1:]
        elif out[k-1].startswith('﴿') and out[k].endswith('۔“'):
            out[k]='’’'+out[k][:-1].lstrip('”“ ')+'‘‘'
    return out
s=open('coll/index.js',encoding='utf8').read()
i=s.find('"key":"tafsirnoor"');j=s.find('intro":',i)+7
v,e=json.JSONDecoder().raw_decode(s[j:])
old=json.dumps(v,ensure_ascii=False,separators=(',',':'))
assert s[j:j+e]==old,'roundtrip differs'
nv=[[t,fix(ps)] for t,ps in v]
new=json.dumps(nv,ensure_ascii=False,separators=(',',':'))
print(st)
if not DRY:
    open('coll/index.js','w',encoding='utf8').write(s[:j]+new+s[j+e:])
else:
    for (t,a),(_,b) in zip(v,nv):
        for x in b:
            if x not in a:print(t[:3],x[:200])
