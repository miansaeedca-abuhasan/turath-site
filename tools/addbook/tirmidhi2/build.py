#!/usr/bin/env python3
"""Jami at-Tirmidhi: second Urdu translation (Maulana Muhammad Yahya Gondalvi, Ansar as-Sunnah Lahore) next to the first (Dr. Abdur Rahman Faryawai).
usage: python3 tools/addbook/tirmidhi2/build.py <folder with the 5 JSON>   then tools/rehash.py, bump sw.js
 row[3].u2 = Gondalvi's translation (+ «تخریج: …» line), row[3].f2 = his fawaid; rows that had no Urdu row (Faryawai has none) get row[1] = his text and row[3].only2=1;
 hadith the site's Arabic lacks (assign.py -> NEW) become new Arabic rows (Arabic from the JSON) with fractional ids when the integer id is taken;
 registry trn / trn2 / pub / intro / ntx (front matter of the 5 volumes)."""
import sys,os,re,json,hashlib,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from assign import *
sys.path.insert(0,'tools')
import takhrij_short as TS
KEY='tirmidhi'
reg_s=open('coll/index.js',encoding='utf8').read();a=reg_s.index('(')+1;b=reg_s.rindex(')')
head,tail=reg_s[:a],reg_s[b:];reg=json.loads(reg_s[a:b]);E=[x for x in reg if x['key']==KEY][0]
vols=jsons(sys.argv[1]);hs=hadiths(vols);A=load('ar')
rows_of,new,info=assign(A,hs)
def rows(lang):
    r=[]
    for s,e,f in [(x[0],x[1],x[2]) for x in E['files'][lang]]:
        t=open('coll/'+f,encoding='utf8').read();r+=json.loads(t[t.index(',',t.index(',')+1)+1:t.rindex(')')])
    return r
AR=rows('ar');UR=rows('ur')
AR_ONLY=re.compile(r'["\u201c\u201d]\s?([\u0621-\u063a\u0641-\u064a\u064b-\u0652\u0670\u0671\u06cc ]{2,300}?)\s?["\u201c\u201d]')
def q(t):
    t=AR_ONLY.sub(lambda m:m.group(0) if not re.search('[\u064b-\u0652]',m.group(1)) else m.group(1).strip(),t)       # quotes round vocalised Arabic only: the site shows it in « » itself
    t=t.replace('”','’’').replace('“','‘‘');out=[];o=True
    for ch in t:
        if ch=='"':out.append('’’' if o else '‘‘');o=not o
        else:out.append(ch)
    return ''.join(out)
def clean(t):return re.sub(r'[ \t]+\n','\n',q(t.strip()))
def tk(t):
    t=re.sub(r'^\s*[۰-۹]+\s*-\s*','',t.strip())          # leading «۱ - » hadith number
    t='\n'.join(TS.conv(x) if x.strip() else x for x in clean(t).split('\n')).strip()
    return t.translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
def u2_of(js):
    ps=[]
    for j in js:
        h=hs[j][3];ps.append(clean(h['urdu']))
        if h['takhreej'].strip():ps.append('تخریج: '+tk(h['takhreej']))
    return '\n'.join(ps)
def f2_of(js):
    ps=[clean(re.sub(r'^\s*فائدہ\s*[:：]?\s*(\.\.\.+)?\s*','',hs[j][3]['fawaid'])) for j in js if hs[j][3]['fawaid'].strip()]
    return '\n'.join(ps)
# new Arabic rows
ids={float(r[0]) for r in AR};newrows=[]
for j in new:
    h=hs[j][3];n=NUMX=assign.__globals__['base'](h['number']) or 0
    n=int(n);i=float(n);k=0
    while i in ids:
        k+=1;i=round(n+0.1*k,1) if k<9 else n+0.01*k
    ids.add(i);iid=int(i) if i==int(i) else i
    ar=re.sub(r'^\s*(\([۰-۹]+\)\s*)?-?\s*[۰-۹]+\s*[۔\-ـ.]?\s*-?\s*','',h['arabic'].strip(),count=1)
    newrows.append((j,iid,ar))
AR2=AR+[[iid,ar] for j,iid,ar in newrows];AR2.sort(key=lambda r:float(r[0]))
idx_ar={float(r[0]):r for r in AR2}
rowid={i:float(A['rows'][i][0]) for i in range(len(A['rows']))}
by={}
for i,js in rows_of.items():by[rowid[i]]=js
for j,iid,ar in newrows:by[float(iid)]=[j]
onlyids={float(x[0]) for x in AR2}-{float(x[0]) for x in UR}
URd={float(r[0]):list(r) for r in UR};cnt={'merge':0,'only2':0,'new':len(newrows)}
for f,js in by.items():
    u=u2_of(js);fw=f2_of(js)
    r=URd.get(f)
    if r and r[1].strip():
        while len(r)<3:r.append('')
        o=dict(r[3]) if len(r)>3 and isinstance(r[3],dict) else {}
        o['u2']=u
        if fw:o['f2']=fw
        URd[f]=r[:3]+[o];cnt['merge']+=1
    else:
        o={'u2':u,'only2':1}
        if fw:o['f2']=fw
        iid=int(f) if f==int(f) else f
        URd[f]=[iid,u,'',o];cnt['only2']+=1
UR2=sorted(URd.values(),key=lambda r:float(r[0]))
print(cnt,'ar rows',len(AR),'->',len(AR2),'ur rows',len(UR),'->',len(UR2),'json used',sum(len(v) for v in by.values()),'of',len(hs))
# front matter: sections of the 5 volumes -> intro
def paras(t):return [clean(x) for x in re.split(r'\n\s*\n|\n',t) if x.strip()]
intro=[]
seen=set()
for vi,v in enumerate(vols):
    for fm in v.get('front_matter',[]):
        t=clean(fm['text'])
        key=(fm['title'],t[:200])
        if key in seen:continue
        seen.add(key);intro.append(['%s (%s)'%(fm['title'],v['volume']) if sum(1 for x in vols for y in x.get('front_matter',[]) if y['title']==fm['title'])>1 else fm['title'],paras(fm['text'])])
    sec=v['intro'].get('sections',[]) if isinstance(v.get('intro'),dict) else []
    if vi==0:
        for s in sec:intro.append([s['heading'],paras(s['text'])])
print('intro entries',[(t,len(p)) for t,p in intro])
def write(lang,rowsl,bounds):
    for f in glob.glob('coll/%s_%s_*.js'%(KEY,lang)):os.remove(f)
    out=[];lo=None
    chunks=[[r for r in rowsl if float(r[0])<=bounds[0]],[r for r in rowsl if float(r[0])>bounds[0]]]
    for n,c in enumerate(chunks,1):
        body='COLLDATA("%s","%s",%s)'%(KEY,lang,json.dumps(c,ensure_ascii=False,separators=(',',':')))
        h=hashlib.md5(body.encode()).hexdigest()[:6];name='%s_%s_%d_%s.js'%(KEY,lang,n,h);open('coll/'+name,'w',encoding='utf8').write(body)
        out.append([1 if n==1 else bounds[0]+1,bounds[0] if n==1 else E['files'][lang][-1][1],name])
    return out
E['files']['ar']=write('ar',AR2,[E['files']['ar'][0][1]])
E['files']['ur']=write('ur',UR2,[E['files']['ur'][0][1]])
E['count']=E['count']+len(newrows)
E['trn']={'ur':'ڈاکٹر عبدالرحمٰن فریوائی','ar':'الدكتور عبد الرحمن الفريوائي','en':'Dr. Abdur Rahman Faryawai'}
E['trn2']={'ur':'مولانا محمد یحییٰ گوندلوی','ar':'الشيخ محمد يحيى كوندلوي','en':'Maulana Muhammad Yahya Gondalvi'}
E['pub2']={'ur':'انصار السنہ پبلیکیشنز، لاہور','ar':'أنصار السنة، لاهور','en':'Ansar as-Sunnah Publications, Lahore'}
E['intro']=intro;E['introUrOnly']=1
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
print('done; files',E['files']['ar'],E['files']['ur'])
