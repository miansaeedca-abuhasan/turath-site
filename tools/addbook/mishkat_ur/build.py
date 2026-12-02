"""Mishkat al-Masabih — second (Urdu) translation, vol 1 + 2 + 3 (owner 02-12-2026).
Translator Abu Anas Muhammad Sarwar Gohar, takhrij/tahqiq Hafiz Zubair Ali Zai, Maktaba Islamiyya Lahore.
Usage: python3 tools/addbook/mishkat_ur/build.py <Vol1.json> <Vol2.json> <Vol3.json>  (then tools/rehash.py, bump sw.js)
The site's Arabic Mishkat (source ohd, 5306 rows, ids 1..5306) is NOT renumbered: every new hadith is matched to an existing row by its
Arabic text (3-word shingles, restricted to the same kitab; one new hadith <-> one row; ties by score) and its Urdu + takhrij are written
as the `ur` rows of that id. Hadith without a row (kitab al-Adab 527, kitab ar-Riqaq 224 are not in the site's Arabic at all; others are
split/merged differently) are listed in report.txt and are NOT added."""
import json,re,sys,os,hashlib,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
KEY='mishkat'
s=open('coll/index.js',encoding='utf8').read();REG=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
E=[x for x in REG if x['key']==KEY][0]
ar=[]
for a,b,fn in E['files']['ar']:
    t=open('coll/'+fn,encoding='utf8').read();ar+=json.loads(re.search(r'COLLDATA\("[^"]+","[^"]+",(.*)\)\s*;?\s*$',t,re.S).group(1))
def norm(x):
    x=re.sub(r'[ً-ٰٟۖ-ۭـ]','',x)
    x=x.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    x=re.sub(r'صلى الله عليه وسلم|رضي الله عنه|رضي الله عنهما|رضي الله عنها|رضي الله عنهم','',x)
    x=re.sub(r'[^ء-ي ]',' ',x);return re.sub(r'\s+',' ',x).strip()
def grams(x,n=3):
    w=x.split();return set(' '.join(w[i:i+n]) for i in range(max(1,len(w)-n+1)))
AG=[grams(norm(r[1])) for r in ar]
N=[]
for f in sys.argv[1:4]:
    d=json.load(open(f,encoding='utf8'))
    for k in d['kutub']:
        for b in k['abwab']:
            for h in b['hadiths']:N.append((k['name'],h))
# kitab -> row range (0-based) in the site's Mishkat
RG=[('مقدمہ',0,0),('الايمان|الإيمان',1,187),('العلم',188,261),('الطهار',262,519),('الصلو|الصلا',520,1440),('الجنائز',1441,1683),('الزكو|الزكا',1684,1863),('الصوم',1864,2011),('فضايل القران|فضائل القرآن|فضائل القران|فَضَائِلِ الْقُرْآنِ',2012,2123),('الدعوات',2124,2395),('المناسك',2396,2641),('البيوع',2642,2915),('الفر[اآ]ئض',2916,2952),('النكاح',2953,3245),('العتق',3246,3308),('القصاص',3309,3408),('الحدود',3409,3502),('الإمارة|الامارة',3503,3623),('الجهاد',3624,3896),('الصيد',3897,3989),('الأطعمة|الاطعمة',3990,4124),('اللباس',4125,4322),('الطب',4323,4410),('الرؤيا|الرويا',4411,4430),('الفتن',4431,4571),('أحوال القيامة|احوال القيامة|أَحْوَالِ',4572,4778),('الفضائل والشمائل|الْفَضَائِلِ',4779,5305)]
def rng(name):
    n=re.sub(r'[ً-ٰٟ]','',name)
    for pat,a,b in RG:
        if name.startswith('مقدمہ'):return (0,0)
        if re.search(re.sub(r'[ً-ٰٟ]','',pat),n):return (a,b)
    return None
inv=collections.defaultdict(list)
for j,g in enumerate(AG):
    for x in g:inv[x].append(j)
cands=[]
for i,(k,h) in enumerate(N):
    r=rng(k)
    if not r:continue
    g=grams(norm(h['arabic']));cnt=collections.Counter()
    for x in g:
        for j in inv.get(x,[]):
            if r[0]<=j<=r[1]:cnt[j]+=1
    for j,c in cnt.most_common(4):cands.append((c/max(1,min(len(AG[j]),len(g))),i,j))
cands.sort(reverse=True);usedN=set();usedO=set();mp={}
for sc,i,j in cands:
    if i in usedN or j in usedO or sc<0.45:continue
    mp[i]=j;usedN.add(i);usedO.add(j)
# second pass: short hadith (low shingle overlap) accepted from 0.28 only when its neighbours on both sides map to rows around it
pend=[(sc,i,j) for sc,i,j in cands if 0.28<=sc<0.45 and i not in usedN and j not in usedO]
pend.sort(reverse=True)
def near(i,j):
    lo=max([mp[k] for k in mp if k<i],default=-1);hi=min([mp[k] for k in mp if k>i],default=10**9);return lo<j<hi
for sc,i,j in pend:
    if i in usedN or j in usedO:continue
    if near(i,j):mp[i]=j;usedN.add(i);usedO.add(j)
def quotes(t):
    out=[];op=True
    for ch in t:
        if ch in '“”"':out.append('’’' if op else '‘‘');op=not op
        else:out.append(ch)
    return ''.join(out)
HZ=[('حضرت عثمان رضی اللہ عنہ','سیدنا عثمان رضی اللہ عنہ')]   # clear Companion: «حضرت» -> «سیدنا» (site rule)
rows=[];noterow=[]
for i,j in sorted(mp.items(),key=lambda p:p[1]):
    k,h=N[i];tx=quotes(h['urdu'].strip())
    for a,b in HZ:tx=tx.replace(a,b);tk=h['takhrij'].strip()
    ex={}
    if tk:ex['k']=tk
    if str(h.get('sharh','')).strip():ex['e']=h['sharh'].strip()
    rows.append([ar[j][0],tx,"",ex] if ex else [ar[j][0],tx])
ids=[r[0] for r in rows];assert len(set(ids))==len(ids)
# write files (~180 KB each)
for f in os.listdir('coll'):
    if f.startswith(KEY+'_ur_'):os.remove('coll/'+f)
files=[];cur=[];size=0
def flush():
    global cur,size
    if not cur:return
    body='COLLDATA("%s","ur",%s)'%(KEY,json.dumps(cur,ensure_ascii=False,separators=(',',':')))
    h=hashlib.md5(body.encode()).hexdigest();name='%s_ur_%d_%s.js'%(KEY,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf8').write(body)
    files.append([cur[0][0],cur[-1][0],name,len(body.encode()),h[:10]]);cur=[];size=0
for r in rows:
    cur.append(r);size+=len(r[1])+len(json.dumps(r[3],ensure_ascii=False) if len(r)>3 else '')
    if size>90000:flush()
flush()
E['files']['ur']=[[a,b,n] for a,b,n,_,_ in files]
E['langs']=['ar','ur','en']
E['trn']={'ur':'ابو انس محمد سرور گوہر'}
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json'));g=[x for x in o['groups'] if x['id']=='c_'+KEY][0]
g['f']=[x for x in g['f'] if '_ur_' not in x[0]]+[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in files];g['b']=sum(x[3] for x in g['f'])
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
un=[i for i in range(len(N)) if i not in mp]
rep=['Mishkat Urdu (Abu Anas Muhammad Sarwar Gohar) vol 1 + 2 + 3: %d hadith in the files, %d matched to a site row, %d not matched'%(len(N),len(mp),len(un))]
c=collections.Counter(N[i][0].split()[0]+' '+N[i][0].split()[1] if len(N[i][0].split())>1 else N[i][0] for i in un);rep+=['  %s: %d'%x for x in c.items()]
rep+=['unmatched numbers (printed numbers of the new edition):']+[' '.join(str(N[i][1]['number']) for i in un[a:a+25]) for a in range(0,len(un),25)]
open('tools/addbook/mishkat_ur/report.txt','w',encoding='utf8').write('\n'.join(rep))
print('\n'.join(rep[:20]));print(len(rows),'rows',len(files),'files',[f[3] for f in files])
