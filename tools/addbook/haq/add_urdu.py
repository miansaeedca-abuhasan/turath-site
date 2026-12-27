"""Al-Haq as-Sarih (Urdu sharh of Mishkat, Abu Muhammad Aminullah Peshawari; Maktaba Muhammadiyya Peshawar) -> 4th edition 'h' of the book `mishkat` (owner 26-12-2026).
Run:  python3 tools/addbook/haq/add_urdu.py   (then tools/rehash.py, bump sw.js).  Each hadith is matched to the site's Arabic row (shingle matcher of mishkat3/build.py);
hadith with no row are NOT placed and are listed in report_urdu.txt.  Translation + takhrij sit in the row (ed + 'h', o.h=[text,'',takhrij]); the big sharh is the lazy layer `hs`;
the 217 front-matter items are chapter notes (ntx) of new empty sections 33.. (one per volume)."""
import sys,os,re,json,hashlib,collections,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from haqload import U,UF
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..');os.chdir(ROOT)
src=open('tools/addbook/mishkat3/build.py',encoding='utf8').read()
head=src[:src.index('def quotes')].replace("os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))","")
g={'__file__':os.path.abspath('tools/addbook/mishkat3/build.py')};exec(head,g)
match,rng,ar,norm,grams,AG,REG,E,rows_of=[g[k] for k in 'match rng ar norm grams AG REG E rows_of'.split()]
KEY='mishkat'
D=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
def quotes(t):
    if sum(t.count(c) for c in '“”"')%2:return t
    out=[];op=True
    for ch in t:
        if ch in '“”"':out.append('’’' if op else '‘‘');op=not op
        else:out.append(ch)
    return ''.join(out)
items=[(h['kitab'],h['arabic']) for h in U]
mp=match([a for k,a in items],[rng(k) for k,a in items])
# number anchor (owner 26-12-2026): the printed Mishkat number + Arabic bigram score >= 0.5 decides FIRST; a row held by another hadith without that anchor is released
_an={}
for n_,v_,c_ in E['an']['_r']:
    for q in range(c_):_an[n_+q]=v_+q
_byn=collections.defaultdict(list)
for j,r in enumerate(ar):_byn[_an.get(r[0],r[0])].append(j)
anch={}
for i in range(len(items)):
    ns=[int(x) for x in re.findall(r'\d+',U[i]['mishkat_number'].translate(D))]
    if len(ns)==2:ns=list(range(ns[0],ns[1]+1))
    cand=[j for k in ns for j in _byn.get(k,[])]
    if not cand:continue
    gq=grams(norm(items[i][1]),2);bs=(0,None)
    for j in cand:
        gj=grams(norm(ar[j][1]),2);sc=len(gq&gj)/max(1,min(len(gq),len(gj)))
        if sc>bs[0]:bs=(sc,j)
    if bs[0]>=0.5:anch[i]=bs
for i,(sc,j) in sorted(anch.items(),key=lambda x:-x[1][0]):
    for i2 in [k for k,v in mp.items() if v==j and k!=i]:
        if i2 not in anch or anch[i2][1]!=j:del mp[i2]
    mp[i]=j
# fill a hole only when the free site rows between two matched neighbours equal the unmatched hadith in number AND the pair is similar
used=set(mp.values());srt=sorted(mp);fill={}
gr=collections.defaultdict(list)
for i in range(len(items)):
    if i not in mp:
        lo=max([k for k in srt if k<i],default=None);hi=min([k for k in srt if k>i],default=None);gr[(lo,hi)].append(i)
for (lo,hi),L in gr.items():
    a=mp[lo]+1 if lo is not None else 0;b=mp[hi]-1 if hi is not None else len(ar)-1
    fr=[j for j in range(a,b+1) if j not in used]
    if len(fr)==len(L):
        for i,j in zip(L,fr):
            x=grams(norm(items[i][1]));sc=len(x&AG[j])/max(1,min(len(x),len(AG[j])))
            if sc>=0.12:fill[i]=j
mp.update(fill)
# second pass (owner 26-12-2026: «اچھی طرح دیکھیں»): by the PRINTED Mishkat number (+-3) and a bigram score, never a blind guess
an={}
for n_,v_,c_ in E['an']['_r']:
    for q in range(c_):an[n_+q]=v_+q
byn=collections.defaultdict(list)
for j,r in enumerate(ar):byn[an.get(r[0],r[0])].append(j)
used=set(mp.values())
for i in range(len(items)):
    if i in mp or not U[i]['urdu'].strip():continue
    ns=[int(x) for x in re.findall(r'\d+',U[i]['mishkat_number'].translate(D))]
    if len(ns)==2:ns=list(range(ns[0],ns[1]+1))
    if not ns:continue
    cand=[j for k in range(min(ns)-3,max(ns)+4) for j in byn.get(k,[]) if j not in used]
    gq=grams(norm(items[i][1]),2);best=(0,None)
    for j in cand:
        gj=grams(norm(ar[j][1]),2);sc=len(gq&gj)/max(1,min(len(gq),len(gj)))
        if sc>best[0]:best=(sc,j)
    if best[0]>=0.5:mp[i]=best[1];used.add(best[1])
# third pass: Haq lists a «riwaya» tail («وروى الدارمي…», «وفي رواية أنس…») as its own hadith, the site's Arabic row holds it inside the previous hadith:
# when the tail's Arabic is CONTAINED (>=0.6 of its bigrams) in a row of the preceding numbers, its translation joins that row (own paragraph)
tails={}
for i in range(len(items)):
    if i in mp or not U[i]['urdu'].strip():continue
    ns=[int(x) for x in re.findall(r'\d+',U[i]['mishkat_number'].translate(D))]
    if not ns:continue
    cand=[j for k in range(min(ns)-4,max(ns)+2) for j in _byn.get(k,[])]
    gq=grams(norm(items[i][1]),2);bs=(0,None)
    for j in cand:
        sc=len(gq&grams(norm(ar[j][1]),2))/max(1,len(gq))
        if sc>bs[0]:bs=(sc,j)
    if bs[0]>=0.6:tails[i]=bs[1]
cur={r[0]:r for r in rows_of(KEY,'ur')}
rowid=lambda j:ar[j][0]
sh={}
nu=0
grpj=collections.defaultdict(list)
for i,j in list(mp.items()):
    if not U[i]['urdu'].strip():del mp[i];continue
    grpj[j].append(i)
for i,j in tails.items():grpj[j].append(i)
for j in grpj:grpj[j].sort()
for j,L in sorted(grpj.items()):
    rid=rowid(j);r=cur.get(rid)          # 8 hadith have an EMPTY translation in the source file: not placed (listed in the report)
    txt='\n'.join(quotes(U[k]['urdu'].strip()) for k in L);tk='\n'.join(U[k]['takhrij'].strip() for k in L if U[k]['takhrij'].strip())
    if r is None:
        ex={'ed':'h'}
        if tk:ex['kb']=tk
        cur[rid]=[rid,txt,"",ex];nu+=1
    else:
        ex=dict(r[3]) if len(r)>3 and isinstance(r[3],dict) else {}
        if not ex.get('ed'):ex['ed']='g'                      # an old-layout row (Gohar only)
        ex['ed']=ex['ed'].replace('h','')+'h'
        o=dict(ex.get('o',{}));o['h']=[txt,'',tk] if tk else [txt];ex['o']=o
        cur[rid]=[rid,r[1],r[2] if len(r)>2 else "",ex]
    s='\n'.join(re.sub(r'^\s*(تشریح|توضیح)\s*[:：]\s*','',U[k]['sharh'].strip()) for k in L if U[k]['sharh'].strip())
    if s:sh[rid]=s
rows=[cur[k] for k in sorted(cur)]
def writefiles(lang,rs,limit):
    files=[];c=[];size=0
    def flush():
        nonlocal c,size
        if not c:return
        body='COLLDATA("%s","%s",%s)'%(KEY,lang,json.dumps(c,ensure_ascii=False,separators=(',',':')))
        h=hashlib.md5(body.encode()).hexdigest();name='%s_%s_%d_%s.js'%(KEY,lang,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf8').write(body)
        files.append([c[0][0],c[-1][0],name,len(body.encode()),h[:10]]);c=[];size=0
    for r in rs:
        c.append(r);size+=len(r[1])+(len(json.dumps(r[3],ensure_ascii=False)) if len(r)>3 else 0)
        if size>limit:flush()
    flush();return files
for f in os.listdir('coll'):
    if f.startswith(KEY+'_ur_') or f.startswith(KEY+'_hs_') or f.startswith(KEY+'_nt_'):os.remove('coll/'+f)
uf=writefiles('ur',rows,90000)
hf=writefiles('hs',[[k,sh[k]] for k in sorted(sh)],150000)
# front matter -> sections 33.. (one per volume), paragraphs «§title» + text
ND=lambda s:s.translate(D)
byv=collections.OrderedDict()
for x in UF:byv.setdefault(ND(x['volume']),[]).append(x)
VN={'1':'پہلی','2':'دوسری','3':'تیسری','4':'چوتھی','5':'پانچویں','6':'چھٹی','7':'ساتویں','8':'آٹھویں','9':'نویں','10':'دسویں','11':'گیارہویں'}
secs=[s for s in E['sections'] if s[0]<33];first=min(s[0] for s in secs)
new=[];nt={}
for k,(v,L) in enumerate(byv.items()):
    sid=33+k;paras=[]
    for x in L:
        paras.append('§'+x['title'].strip());paras+= [p for p in x['text'].split('\n') if p.strip()]
    nt[str(sid)]=paras
    new.append([sid,'الحق الصریح — %s جلد کے مقدمے اور تعارف'%VN.get(v,v),1,0,'',{'en':'Al-Haq as-Sarih — introductions of volume %s'%v,'ar':'الحق الصريح — مقدمات المجلد %s'%v}])
E['sections']=new+secs
body='COLLNT("%s",%s)'%(KEY,json.dumps(nt,ensure_ascii=False,separators=(',',':')))
h=hashlib.md5(body.encode()).hexdigest();nn='%s_nt_1_%s.js'%(KEY,h[:6]);open('coll/'+nn,'w',encoding='utf8').write(body)
E['ntx']=[[33,33+len(new)-1,nn]]
E['files']['ur']=[[a,b,n] for a,b,n,_,_ in uf]
E['files']['hs']=[[a,b,n] for a,b,n,_,_ in hf]
E['eds']=[e for e in E['eds'] if e['id']!='h']+[{'id':'h','trn':{'ur':'ابو سلمان حضرت محمد','en':'Abu Salman Hazrat Muhammad'},'pub':{'ur':'مکتبہ محمدیہ، پشاور','ar':'مكتبة محمدية، بيشاور','en':'Maktaba Muhammadiyya, Peshawar'},'sharih':{'ur':'شیخ ابو محمد امین اللہ پشاوری','ar':'الشيخ أبو محمد أمين الله البشاوري','en':'Shaykh Abu Muhammad Aminullah Peshawari'}}]
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json'));gp=[x for x in o['groups'] if x['id']=='c_'+KEY][0]
gp['f']=[x for x in gp['f'] if not any(t in x[0] for t in ('_ur_','_hs_','_nt_'))]+[['coll/'+n,hh,'coll/'+n,sz] for a,b,n,sz,hh in uf]+[['coll/'+nn,h[:10],'coll/'+nn,len(body.encode())]]   # the big sharh files (hs) are NOT in the offline pack
gp['b']=sum(x[3] for x in gp['f'])
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
placed=set(mp)|set(tails)
un=[(U[i]['_v'],U[i]['number'],U[i]['mishkat_number']) for i in range(len(U)) if i not in placed]
rep=['Al-Haq as-Sarih Urdu: %d of %d hadith placed on site rows (%d new Urdu rows, %d added to existing rows); sharh for %d; front sections %d'%(len(placed),len(U),nu,len(grpj)-nu,len(sh),len(new)),'NOT placed (no site Arabic row found, or empty translation in the source file): %d'%len(un)]+['vol %s no %s mishkat %s'%x for x in un]
open('tools/addbook/haq/report_urdu.txt','w',encoding='utf8').write('\n'.join(rep));print('\n'.join(rep[:2]),len(hf),'sharh files')
