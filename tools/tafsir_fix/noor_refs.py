#!/usr/bin/env python3
# Tafsir Noor al-Huda (owner 09-12-2026): the verse reference after «﴿…﴾» was printed «(محمد:2)» / «(الحجر:16-18)»; the owner's rule for every tafsir is «﴿…﴾ [سورۃ: ۱۲]»
# (square brackets, Urdu spelling of the surah, Urdu digits). Only a bracket that follows ﴾ and names a real surah with a valid ayah number is changed; everything else is left as it is.
# usage: python3 tools/tafsir_fix/noor_refs.py [--dry]   (then tools/rehash.py, sw.js bump)
import re,sys,json,os,glob,hashlib,datetime,collections
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'verse_brackets.py'),encoding='utf8').read()
exec(src[:src.index('st=collections.Counter()')].replace("DRY='--dry' in sys.argv",'pass'))   # names, IDX, key, sname, AYC, UD, toint
DRY='--dry' in sys.argv
ST=collections.Counter();BAD=collections.Counter()
NUM=r'[\d۰-۹٠-٩]+'
RE=re.compile(r'(﴾\s*)\(\s*([^()\n:：\d]{1,25}?)\s*[:：]\s*('+NUM+r'(?:\s*[-–،,/]\s*'+NUM+r')*)\s*\)')
EXTRA={'صفت':37,'لقمن':31,'نزعت':79,'ذريت':51,'مرسلت':77,'قيمه':75,'زلزال':99,'يل':92,'حجرت':49,'انشراح':94,'عديت':100,'ابرهيم':14,'يسين':36}
def lk(nm):
    nm=re.sub('[\u0654\u0655]','',nm);nm=re.sub('[آا]?[ئء]$',lambda m:'ا' if m.group(0)[0] in 'آا' else '',nm)
    i=IDX.get(key(nm))
    return i or EXTRA.get(key(nm))
def conv(m):
    nm=m.group(2).strip();i=lk(nm)
    if not i:BAD[nm]+=1;return m.group(0)
    nums=[toint(x) for x in re.findall(NUM,m.group(3))]
    if any(x<1 or x>AYC[i-1] for x in nums):BAD['range:'+nm+m.group(3)]+=1;return m.group(0)
    sep='-' if re.search(r'[-–]',m.group(3)) else ('،' if re.search(r'[،,]',m.group(3)) else '-')
    body=m.group(3);body=re.sub(r'\s*[-–]\s*','-',body);body=re.sub(r'\s*[،,]\s*','، ',body);body=re.sub(r'\s*/\s*','/',body)
    ST['ok']+=1
    return m.group(1).rstrip()+' ['+sname(i)+': '+body.translate(UD)+']'
RE2=re.compile(r'(﴾\s*)\(\s*([^()\n:：\d]{1,25}?)\s*('+NUM+r')\s*[:：]\s*\)')       # bidi-reversed «(الأنبیاء10:)»
def conv2(m):
    i=lk(m.group(2).strip())
    if not i:BAD['rev:'+m.group(2)]+=1;return m.group(0)
    n=toint(m.group(3))
    if n<1 or n>AYC[i-1]:BAD['rrange:'+m.group(2)+m.group(3)]+=1;return m.group(0)
    ST['rev']+=1;return m.group(1).rstrip()+' ['+sname(i)+': '+str(n).translate(UD)+']'
RE3=re.compile(r'(﴾\s*)\(\s*([^()\n:：\d]{1,25}?)\s*('+NUM+r')\s*[:：]\s*('+NUM+r')\s*\)')    # «(الزخرف 23:43)» = ayah 23 of surah 43 (the print runs right-to-left)
def conv3(m):
    i=lk(m.group(2).strip())
    if not i:return m.group(0)
    a,b=toint(m.group(3)),toint(m.group(4))
    n=a if b==i else b if a==i else None
    if n is None or n<1 or n>AYC[i-1]:BAD['r3:'+m.group(2)+m.group(3)+':'+m.group(4)]+=1;return m.group(0)
    ST['rev3']+=1;return m.group(1).rstrip()+' ['+sname(i)+': '+str(n).translate(UD)+']'
RE4=re.compile(r'(﴾\s*)\(\s*([^()\n:：\d]{1,25}?)\s*('+NUM+r'(?:\s*[,،\-–]\s*'+NUM+r')+)\s*[:：]\s*\)')       # «(الأنبیاء13,12:)» = ayat 12, 13
def conv4(m):
    i=lk(m.group(2).strip())
    if not i:return m.group(0)
    seps=re.findall(r'[,،\-–]',m.group(3));nums=[toint(x) for x in re.findall(NUM,m.group(3))][::-1]
    if any(x<1 or x>AYC[i-1] for x in nums):return m.group(0)
    sp='-' if '-' in seps or '–' in seps else '، '
    ST['rev4']+=1;return m.group(1).rstrip()+' ['+sname(i)+': '+sp.join(str(x).translate(UD) for x in nums)+']'
def fix(t):return RE4.sub(conv4,RE3.sub(conv3,RE2.sub(conv2,RE.sub(conv,t))))
if __name__=='__main__':
    idx=open('coll/index.js',encoding='utf8').read();off=json.load(open('offline.json',encoding='utf8'));ex=[]
    for f in sorted(glob.glob('coll/tafsirnoor_ur_*.js')):
        t=open(f,encoding='utf8').read();a=t.index('[[');b=t.rindex(']]')+2
        rows=json.loads(t[a:b]);ch=0
        for r in rows:
            n=fix(r[1])
            if n!=r[1]:
                ch+=1
                if len(ex)<5:ex.append((r[1],n))
                r[1]=n
        if ch and not DRY:
            t2=t[:a]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+t[b:]
            h=hashlib.md5(t2.encode()).hexdigest();fn=os.path.basename(f);nf=re.sub(r'_[0-9a-f]{6}\.js$','_'+h[:6]+'.js',fn)
            open('coll/'+nf,'w',encoding='utf8').write(t2)
            if nf!=fn:os.remove(f)
            idx=idx.replace(fn,nf)
            for g in off['groups']:
                for x in g['f']:
                    if x[0]=='coll/'+fn:g['b']+=len(t2.encode())-x[3];x[0]=x[2]='coll/'+nf;x[1]=h[:10];x[3]=len(t2.encode())
    if not DRY:
        open('coll/index.js','w',encoding='utf8').write(idx);off['v']=datetime.datetime.now(datetime.UTC).strftime('%Y%m%d%H%M')
        open('offline.json','w',encoding='utf8').write(json.dumps(off,ensure_ascii=False,separators=(',',':')))
    print(dict(ST),'unresolved',BAD.most_common(15))
    for o,n in ex:
        i=next((k for k in range(min(len(o),len(n))) if o[k]!=n[k]),0);print(' OLD',o[max(0,i-20):i+60].replace('\n','⏎'));print(' NEW',n[max(0,i-20):i+60].replace('\n','⏎'))
