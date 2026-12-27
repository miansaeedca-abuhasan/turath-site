import json,re,sys,os,hashlib,collections,glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
KEY='mishkat'
def loadreg():
    s=open('coll/index.js',encoding='utf8').read();return json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
REG=loadreg()
def rows_of(key,lang):
    E=[x for x in REG if x['key']==key][0];o=[]
    for a,b,fn in E['files'][lang]:
        t=open('coll/'+fn,encoding='utf8').read();o+=json.loads(re.search(r'COLLDATA\("[^"]+","[^"]+",(.*)\)\s*;?\s*$',t,re.S).group(1))
    return o
E=[x for x in REG if x['key']==KEY][0]
ar=[r for r in rows_of(KEY,'ar') if r[0]<=5306]      # (re-running: only the original rows)
def norm(x):
    x=re.sub(r'[ً-ٰٟۖ-ۭـ]','',x)
    x=x.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ی','ي').replace('ک','ك').replace('ہ','ه').replace('ۃ','ه').replace('ھ','ه')
    x=re.sub(r'صلي الله عليه وسلم|رضي الله عنه|رضي الله عنهما|رضي الله عنها|رضي الله عنهم','',x)
    x=re.sub(r'[^ء-ي ]',' ',x);return re.sub(r'\s+',' ',x).strip()
def grams(x,n=3):
    w=x.split();return set(' '.join(w[i:i+n]) for i in range(max(1,len(w)-n+1)))
AG=[grams(norm(r[1])) for r in ar]
inv=collections.defaultdict(list)
for j,g in enumerate(AG):
    for x in g:inv[x].append(j)
RG=[('مقدمہ',0,0),('الايمان|الإيمان',1,187),('العلم',188,261),('الطهار',262,519),('الصلو|الصلا',520,1440),('الجنائز',1441,1683),('الزكو|الزكا',1684,1863),('الصوم',1864,2011),('فضايل القران|فضائل القرآن|فضائل القران|فَضَائِلِ الْقُرْآنِ',2012,2123),('الدعوات',2124,2395),('المناسك',2396,2641),('البيوع',2642,2915),('الفر[اآ]ئض',2916,2952),('النكاح',2953,3245),('العتق',3246,3308),('القصاص',3309,3408),('الحدود',3409,3502),('الإمارة|الامارة',3503,3623),('الجهاد',3624,3896),('الصيد',3897,3989),('الأطعمة|الاطعمة',3990,4124),('اللباس',4125,4322),('الطب',4323,4410),('الرؤيا|الرويا',4411,4430),('الفتن',4431,4571),('أحوال القيامة|احوال القيامة|أَحْوَالِ',4572,4778),('الفضائل والشمائل|الْفَضَائِلِ',4779,5305)]
def rng(name):
    n=re.sub(r'[ً-ٰٟ]','',name)
    if name.startswith('مقدمہ'):return (0,0)
    for pat,a,b in RG:
        if re.search(re.sub(r'[ً-ٰٟ]','',pat),n):return (a,b)
    return None
def match(items,ranges=None,thr=0.45):
    """items: list of arabic strings; ranges: list of (a,b) or None; returns {i:j}"""
    cands=[]
    for i,t in enumerate(items):
        r=ranges[i] if ranges else (0,len(ar)-1)
        if r is None:continue
        g=grams(norm(t));cnt=collections.Counter()
        for x in g:
            for j in inv.get(x,[]):
                if r[0]<=j<=r[1]:cnt[j]+=1
        for j,c in cnt.most_common(4):cands.append((c/max(1,min(len(AG[j]),len(g))),i,j))
    cands.sort(reverse=True);uN=set();uO=set();mp={}
    for sc,i,j in cands:
        if i in uN or j in uO or sc<thr:continue
        mp[i]=j;uN.add(i);uO.add(j)
    pend=[(sc,i,j) for sc,i,j in cands if 0.28<=sc<thr and i not in uN and j not in uO];pend.sort(reverse=True)
    for sc,i,j in pend:
        if i in uN or j in uO:continue
        lo=max([mp[k] for k in mp if k<i],default=-1);hi=min([mp[k] for k in mp if k>i],default=10**9)
        if lo<j<hi:mp[i]=j;uN.add(i);uO.add(j)
    return mp
