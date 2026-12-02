#!/usr/bin/env python3
# Anwar al-Masabih: the Urdu translation of Imam Tabrizi's muqaddima (registry intro «مُقَدِّمَةُ الْإِمَامِ التَّبْرِيزِيِّ», paras 3-7) was typed with ARABIC letter shapes (ي ك ه) so the site showed it in the Arabic font.
# Each word gets the Urdu shape of the SAME word as written elsewhere in the book (most frequent spelling in the Urdu rows of the book); words not found there get the plain letter map. Report of the latter -> tools/addbook/anwar/muqaddima_report.txt
import re,json,glob,collections,sys
DRY='--dry' in sys.argv
def norm(w):
    w=w.replace('ں','ن').replace('ك','ک').replace('ي','ی').replace('ى','ی').replace('ے','ی').replace('ھ','ہ').replace('ه','ہ').replace('ۃ','ہ').replace('ة','ہ')
    return w
WORD=re.compile(r'[ء-يٱ-ۓ]+')
cnt=collections.defaultdict(collections.Counter);BI=collections.Counter();UNI=collections.Counter()
for f in glob.glob('coll/anwarmasabihur_ur_*.js')+glob.glob('coll/muwattaansar_ur_*.js')+glob.glob('coll/bukhari*_ur_*.js'):
    for sent in re.split(r'[۔،؟!:\n\(\)’‘"«»]',open(f,encoding='utf8').read()):
        ws=[w for w in WORD.findall(sent) if not (re.search('[يكهىة]',w) and not re.search('[ٹڈڑںےہھیکگچپژۃ]',w))]
        for a,b2 in zip(ws,ws[1:]):BI[(a,b2)]+=1
        for w in ws:
            cnt[norm(w)][w]+=1;UNI[w]+=1
def conv(w):
    if not re.search('[يكهىة]',w):return w
    c=cnt.get(norm(w))
    if c:return c.most_common(1)[0][0]
    return None
def plain(w):return w.replace('ك','ک').replace('ي','ی').replace('ى','ی').replace('ه','ہ').replace('ة','ہ')
s=open('coll/index.js',encoding='utf8').read()
i=s.find('"key":"anwarmasabihur"');j=s.find('intro":',i)+7
v,e=json.JSONDecoder().raw_decode(s[j:])
unk=collections.Counter();n=0
for t,ps in v:
    if 'التبريزي' not in re.sub('[\u064B-\u0652]','',t):continue
    for k,p in enumerate(ps):
        if len(re.findall('[ً-ْ]',p))>len(p)*0.1 or not re.search('[يكه]',p):continue
        import math
        parts=re.split(r'([^\u0621-\u064A\u0671-\u06D3]+)',p)
        out=[];prev=None
        toks=[(i,x) for i,x in enumerate(parts) if i%2==0 and x]
        def cands(w):
            if not re.search('[يكهىة]',w):
                if w.endswith('ن') and len(w)>3:
                    c=cnt.get(norm(w))
                    if c and any(x.endswith('ں') for x in c):return list(c)
                return [w]
            c=cnt.get(norm(w));return list(c) if c else [None]
        for ti,(i,w) in enumerate(toks):
            cs=cands(w)
            if cs==[w]:ch=w
            elif not re.search('[يكهىة]',w) and w in cs and len(cs)>1 and False:ch=w
            elif cs==[None]:
                unk[w]+=1;ch=plain(w)
            else:
                nx=[c2 for c2 in cands(toks[ti+1][1])] if ti+1<len(toks) else []
                nsep=parts[i+1] if i+1<len(parts) else ''
                def sc(c):
                    v=math.log(1+UNI[c])
                    if prev and re.fullmatch(r'\s+',parts[i-1] if i>0 else ' '):v+=2*math.log(1+BI[(prev,c)])
                    if nx and re.fullmatch(r'\s+',nsep):v+=2*math.log(1+max((BI[(c,x)] for x in nx if x),default=0))
                    return v
                ch=max(cs,key=sc);n+=1
            parts[i]=ch;prev=ch if re.fullmatch(r'\s+',parts[i+1] if i+1<len(parts) else '') else None
        ps[k]=''.join(parts)
print('words changed',n,'unknown (plain map)',sum(unk.values()),len(unk))
open('tools/addbook/anwar/muqaddima_report.txt','w',encoding='utf8').write('\n'.join('%s\t%d'%x for x in unk.most_common()))
if not DRY:open('coll/index.js','w',encoding='utf8').write(s[:j]+json.dumps(v,ensure_ascii=False,separators=(',',':'))+s[j+e:])
else:
    print(v[2][1][4][:300]);print(v[2][1][5][:300])
