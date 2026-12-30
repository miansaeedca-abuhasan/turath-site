"""30-12-2026 (owner): the Urdu Al-Haq as-Sarih leaves the book `mishkat` (4th edition 'h') and lives as its own book `haqsarihur` (build_urdu.py). Run once."""
import os,re,json,hashlib,glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
KEY='mishkat'
s=open('coll/index.js',encoding='utf8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
E=[e for e in A if e['key']==KEY][0]
o=json.load(open('offline.json'));gp=[x for x in o['groups'] if x['id']=='c_'+KEY][0]
def strip_row(r):
    if len(r)<4 or not isinstance(r[3],dict):return r
    ex=dict(r[3])
    if 'ed' in ex:ex['ed']=ex['ed'].replace('h','')
    oo=dict(ex.get('o',{}));oo.pop('h',None)
    if oo:ex['o']=oo
    else:ex.pop('o',None)
    ex.pop('kb',None)
    if ex.get('ed')=='g' and set(ex)=={'ed'}:return [r[0],r[1],r[2]] if len(r)>2 and r[2] else [r[0],r[1]]
    return [r[0],r[1],r[2] if len(r)>2 else "",ex]
newf={};chg=0
for lang,fl in E['files'].items():
    if lang in('hs',):continue
    out=[]
    for a,b,name in fl:
        body=open('coll/'+name,encoding='utf8').read()
        m=re.match(r'COLLDATA\("(\w+)","(\w+)",(.*)\)\s*$',body,re.S)
        if not m or lang not in('ar','ur','en','hi','rur') or '"h"' not in body and ',"ed":"' not in body and 'h' not in body[:0]:
            out.append([a,b,name]);continue
        rows=json.loads(m.group(3));new=[strip_row(r) for r in rows]
        if new==rows:out.append([a,b,name]);continue
        chg+=1
        nb='COLLDATA("%s","%s",%s)'%(m.group(1),m.group(2),json.dumps(new,ensure_ascii=False,separators=(',',':')))
        h=hashlib.md5(nb.encode()).hexdigest();nn=re.sub(r'_[0-9a-f]{6}\.js$','_%s.js'%h[:6],name)
        open('coll/'+nn,'w',encoding='utf8').write(nb);os.remove('coll/'+name)
        for x in gp['f']:
            if x[0]=='coll/'+name:x[0]=x[2]='coll/'+nn;x[1]=h[:10];x[3]=len(nb.encode())
        out.append([a,b,nn])
    newf[lang]=out
for name in [x[2] for x in E['files'].get('hs',[])]:
    if os.path.exists('coll/'+name):os.remove('coll/'+name)
gp['f']=[x for x in gp['f'] if '_hs_' not in x[0]]
oldnt=E['ntx'][0][2];os.remove('coll/'+oldnt);gp['f']=[x for x in gp['f'] if oldnt not in x[0]]
E['files']=newf;E['ntx']=[x for x in E['ntx'] if x[2]!=oldnt];
if not E['ntx']:del E['ntx']
E['sections']=[x for x in E['sections'] if x[0]<33]
E['eds']=[e for e in E['eds'] if e['id']!='h']
gp['b']=sum(x[3] for x in gp['f'])
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(A,ensure_ascii=False,separators=(',',':'))+')')
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
print('files rewritten',chg,'sections',len(E['sections']))
