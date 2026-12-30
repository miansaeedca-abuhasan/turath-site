"""Al-Haq as-Sarih — URDU translation and sharh -> separate book `haqsarihur` (owner 30-12-2026; before it was an edition inside `mishkat`).
Author/sharih: Shaykh Abu Muhammad Aminullah Peshawari; arrangement Abu Zuhayr Saifullah; hadith translation Abu Salman Hazrat Muhammad; Maktaba Muhammadiyya, Peshawar.
Run: python3 tools/addbook/haq/build_pashto.py  (then tools/rehash.py, bump sw.js).  Rows follow the Pashto files' own order (3261 hadith, ids 1..N);
layers: ar (Arabic), ps (Pashto text; ext k = takhrij as «(1) …», e = sharh); sections = consecutive runs of the same (kitab, bab); the 217 front-matter items stand FIRST,
one section per volume (chapter notes ntx), like the Urdu edition inside `mishkat`."""
import sys,os,re,json,hashlib,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from haqload import U as P,UF as PF
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..');os.chdir(ROOT)
KEY='haqsarihur'
D=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
for f in os.listdir('coll'):
    if f.startswith(KEY+'_'):os.remove('coll/'+f)
def writefiles(lang,rs,limit):
    files=[];c=[];size=0
    def flush():
        nonlocal c,size
        if not c:return
        body='COLLDATA("%s","%s",%s)'%(KEY,lang,json.dumps(c,ensure_ascii=False,separators=(',',':')))
        h=hashlib.md5(body.encode()).hexdigest();name='%s_%s_%d_%s.js'%(KEY,lang,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf8').write(body)
        files.append([c[0][0],c[-1][0],name,len(body.encode()),h[:10]]);c=[];size=0
    for r in rs:
        c.append(r);size+=sum(len(x) for x in r[1:] if isinstance(x,str))+(len(r[3].get('e',''))+len(r[3].get('k','')) if len(r)>3 else 0)
        if size>limit:flush()
    flush();return files
def quotes(t):
    if sum(t.count(c) for c in '“”"')%2:return t
    out=[];op=True
    for ch in t:
        if ch in '“”"':out.append('’’' if op else '‘‘');op=not op
        else:out.append(ch)
    return ''.join(out)
CL=lambda x:re.sub(r'[«»\u2060]','',x).replace('  ',' ').strip()
ar=[];ps=[];an={};secs=[];heads=[]
NF=len([1 for _ in ()])
# front matter first: one section per volume
byv=collections.OrderedDict()
for x in PF:byv.setdefault(int(str(x['volume']).translate(D)),[]).append(x)
byv=collections.OrderedDict(sorted(byv.items()))
nt={};sid=0
VN={1:'پہلی',2:'دوسری',3:'تیسری',4:'چوتھی',5:'پانچویں',6:'چھٹی',7:'ساتویں',8:'آٹھویں',9:'نویں',10:'دسویں',11:'گیارہویں'}
for v,L in byv.items():
    sid+=1;paras=[]
    for x in L:
        paras.append('§'+x['title'].strip());paras+=[p for p in x['text'].split('\n') if p.strip()]
    nt[str(sid)]=paras
    secs.append([sid,'الحق الصریح — %s جلد کے مقدمے'%VN[v],1,0,'',{'en':'Al-Haq as-Sarih — introductions of volume %d'%v,'ar':'الحق الصريح — مقدمات المجلد %d'%v}])
nfront=sid
# hadith
cur=None;lastk=None
for i,h in enumerate(P,1):
    ar.append([i,h['arabic'].strip().replace('\u2060','')]);h['kitab']=CL(h['kitab']);h['bab']=CL(h['bab'])
    ex={}
    tk=h['takhrij'].strip()
    if tk:ex['k']=tk
    sh=re.sub(r'^\s*(تشریح|توضیح)\s*[:：]\s*','',h['sharh'].strip())
    if sh:ex['e']=sh
    t=quotes(h['urdu'].strip())
    ps.append([i,t,"",ex] if ex else [i,t])
    m=h['mishkat_number'].translate(D).replace('–','-')
    an[str(i)]=m
    k=h['kitab'].strip();b=h['bab'].split(' — ')[0].strip()
    if (k,b)!=cur:
        sid+=1;cur=(k,b)
        if k!=lastk:heads.append([sid,k,k]);lastk=k
        secs.append([sid,b,i,i,b])
    else:secs[-1][3]=i
af=writefiles('ar',ar,90000);pf=writefiles('ur',ps,120000)
body='COLLNT("%s",%s)'%(KEY,json.dumps(nt,ensure_ascii=False,separators=(',',':')))
h=hashlib.md5(body.encode()).hexdigest();nn='%s_nt_1_%s.js'%(KEY,h[:6]);open('coll/'+nn,'w',encoding='utf8').write(body)
entry={'key':KEY,'ar':'الحق الصريح — شرح مشكاة المصابيح بالأردية','ur':'الحق الصریح — مشکاۃ المصابیح کی شرح (اردو)','en':'Al-Haq as-Sarih — Urdu commentary on Mishkat al-Masabih',
 'sub':{'ur':'تالیف: شیخ ابو محمد امین اللہ پشاوری؛ ترتیب: ابو زہیر سیف اللہ؛ ترجمۂ احادیث: ابو سلمان حضرت محمد','ar':'تأليف: الشيخ أبو محمد أمين الله البشاوري — ترتيب: أبو زهير سيف الله — ترجمة الأحاديث: أبو سلمان حضرت محمد','en':'By Shaykh Abu Muhammad Aminullah Peshawari; arranged by Abu Zuhayr Saifullah; hadith translated by Abu Salman Hazrat Muhammad'},
 'sections':secs,'heads':heads,'langs':['ar','ur'],'deflang':'ur','count':len(P),'an':an,
 'author':['aminullahpeshawari','أمين الله البشاوري','شیخ ابو محمد امین اللہ پشاوری','Shaykh Aminullah Peshawari',0],
 'trn':{'ur':'ابو سلمان حضرت محمد','en':'Abu Salman Hazrat Muhammad'},
 'pub':{'ur':'مکتبہ محمدیہ، پشاور','ar':'مكتبة محمدية، بيشاور','en':'Maktaba Muhammadiyya, Peshawar'},'showpub':True,
 'ntx':[[1,nfront,nn]],'files':{'ar':[[a,b,n] for a,b,n,_,_ in af],'ur':[[a,b,n] for a,b,n,_,_ in pf]}}
s=open('coll/index.js',encoding='utf8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
A=[e for e in A if e['key']!=KEY]+[entry]
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(A,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json'));o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
fl=[['coll/'+n,hh,'coll/'+n,sz] for a,b,n,sz,hh in af+pf]+[['coll/'+nn,h[:10],'coll/'+nn,len(body.encode())]]
o['groups'].append({'id':'c_'+KEY,'k':'books','n':{'ur':entry['ur'],'en':entry['en'],'ar':entry['ar']},'f':fl,'b':sum(x[3] for x in fl)})
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(P),'hadith',len(secs),'sections',nfront,'front',len(af),len(pf),'files',sum(x[3] for x in fl)//1024,'KB')
