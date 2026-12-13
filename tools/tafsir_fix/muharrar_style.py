#!/usr/bin/env python3
"""Al-Tafsir al-Muharrar (ar_muharrar): (1) Quran verses quoted in the commentary, followed by «[Surah: n]», get ﴿ ﴾
(matched word by word against the Quran text); (2) the standard headings (المعنى الإجمالي، تفسير الآيات …) get the lead mark § so the site shows them as headings.
Usage: python3 tools/tafsir_fix/muharrar_style.py [--dry]   (then tools/offline_sync.py, sw.js bump)"""
import re,glob,sys,json,collections
DRY='--dry' in sys.argv
HAR=re.compile('[ً-ٰٟـۣۖۗۘۙۚۛۜ۟۠ۡۢۤۥۦۧۨ۩۪ۭۖ-ۜ]')
def norm(w):
    w=HAR.sub('',w)
    w=re.sub('[أإآٱ]','ا',w);w=w.replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ء','')
    w=re.sub(r'[^ء-ي]','',w)
    return w.replace('ا','').replace('ه','ه')
q=open('quran/ar_uthmani.js',encoding='utf8').read()
AY=json.loads(q[q.index('[['):q.rindex(']]')+2].replace('"],[','"],[')) if False else None
meta=open('quran/meta.js',encoding='utf8').read()
names=[x[1] for x in json.loads(re.search(r'"surahs":(\[\[.*?\]\]),"juz"',meta).group(1))]
body=q[q.index('QLOAD(')+6:q.rindex(')')]
flat=json.loads(body)[1]
SM=json.loads(re.search(r'"surahs":(\[\[.*?\]\]),"juz"',meta).group(1))
data=[];_o=0
for x in SM:
    data.append(flat[_o:_o+x[4]]);_o+=x[4]
assert _o==len(flat)
AYC=[len(s) for s in data]
NK={}
def nk(n):
    n=norm(n.replace('سورة','')); return re.sub('^ال','',n)
for i,n in enumerate(names,1):NK[nk(n)]=i
for k,v in {'ابراهيم':14,'اسرايل':17,'الاسراء':17,'المومنون':23,'غافر':40,'المومن':40,'فصلت':41,'الدهر':76,'الانسان':76,'العلق':96}.items():NK[nk(k)]=v
refre=re.compile(r'\[\s*(?:سورة\s*)?([^\[\]\d:]{2,25}?)\s*:\s*(\d+)\s*(?:[-–]\s*(\d+))?\s*\]')
HEAD={norm(x) for x in ['المعنى الإجمالي','تفسير الآيات','تفسير الآية','تفسير الآيتين','الفوائد العلمية واللطائف','الفوائد التربوية','بلاغة الآيات','بلاغة الآية','بلاغة الآيتين','مشكل الإعراب','غريب الكلمات','أسماء السورة','بيان المكي والمدني','مقاصد السورة','موضوعات السورة','فضائل السورة وخصائصها','الأدلة','المقدمة','مناسبة الآية لما قبلها','مناسبة السورة لما قبلها','القراءات']}
st=collections.Counter()
def verse_wrap(txt):
    out=[];pos=0
    for m in refre.finditer(txt):
        nm=NK.get(nk(m.group(1)))
        if not nm: st['noname']+=1;continue
        a=int(m.group(2));b=int(m.group(3) or a)
        if nm>114 or a<1 or b>AYC[nm-1] or b<a: st['badref']+=1;continue
        Q=[norm(w) for i in range(a-1,b) for w in data[nm-1][i].split()]
        Q=[w for w in Q if w]
        ps=max(pos,m.start()-1200)
        pre=txt[ps:m.start()]
        pre_t=pre.replace('\\n','  ')
        if 'ﷴ' in pre[-3:]: continue
        # tokens with spans
        toks=[(t.start(),t.end(),norm(t.group())) for t in re.finditer(r'\S+',pre_t)]
        # only the last 90 tokens
        toks=toks[-90:]
        # trailing tokens with empty norm (punct) are skipped from the end
        e=len(toks)
        while e>0 and not toks[e-1][2]: e-=1
        best=None
        QS=' '+' '.join(Q)+' '
        mink=2 if len(Q)<=3 else 3
        for k in range(min(e,len(Q)+2),mink-1,-1):
            seq=[t[2] for t in toks[e-k:e] if t[2]]
            if len(seq)<2: continue
            if ' '+' '.join(seq)+' ' in QS: best=k;break
        if not best: st['nomatch']+=1;continue
        s=toks[e-best][0];en=toks[e-1][1]
        # strip leading waqf/punct
        seg=pre[s:en]
        pre2=pre[:s]
        if '\\n' in seg.strip(): st['nl']+=1;continue
        if pre2.rstrip().endswith('﴿'): continue
        out.append(txt[pos:ps+s]+'﴿'+seg+'﴾'+pre[en:]+m.group(0))
        pos=m.end();st['verse']+=1
    out.append(txt[pos:])
    return ''.join(out)
HRE=re.compile(r'(\\n|\[\d+,\d+,")([^\\"\n]{2,44}?)(?=\\n|"\])')
def head_mark(txt):
    def f(m):
        x=m.group(2).strip()
        if x.startswith('§') or norm(x) not in HEAD: return m.group(0)
        st['head']+=1
        return m.group(1)+'§'+m.group(2)
    return HRE.sub(f,txt)
for f in sorted(glob.glob('quran/tafsir/ar_muharrar_*.js')):
    t=open(f,encoding='utf8').read()
    n=head_mark(verse_wrap(t))
    if not DRY and n!=t: open(f,'w',encoding='utf8').write(n)
    print(f,len(t),len(n))
print(dict(st))
if DRY:
    t=open('quran/tafsir/ar_muharrar_1.js',encoding='utf8').read()
    n=head_mark(verse_wrap(t))
    for m in list(re.finditer('﴿',n))[:6]: print(n[max(0,m.start()-40):m.start()+220].replace('\\n','|'));print('--')
