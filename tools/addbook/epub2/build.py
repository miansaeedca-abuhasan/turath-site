#!/usr/bin/env python3
"""Arabic library book from an owner's turath EPUB (09-12-2026): Nishwar al-Muhadara (sh10275), Athar al-Bilad (sh9631).
rows: one per paragraph; h2/h3 = heading row + section start; footnotes (class hamesh) = own row «(n) …».
usage: python3 tools/addbook/epub2/build.py <epub-extract-dir> <key> <ar> <ur> <en> <authorkey> <ar-author> <ur-author> <en-author> <death>
then: tools/pages/build.py <id>, tools/rehash.py"""
import re,glob,html,json,os,sys,hashlib
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
D,KEY,AR,UR,EN,AK,AA,AU,AE,DY=sys.argv[1:11]
fs=sorted(glob.glob(D+'/OEBPS/text/*.xhtml'))
rows=[];secs=[]
FN=re.compile(r'^\(?\^?\[?([٠-٩0-9]+)\]?\)?\s*(?:-\s*)?(?=\S)')
for f in fs:
    t=open(f,encoding='utf-8').read();b=t[t.find('<body'):]
    for a,at,c in re.findall(r'<(h2|h3|p)([^>]*)>(.*?)</\1>',b,re.S):
        x=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',html.unescape(c))).strip()
        if not x or 'text-center' in at: continue
        if a in('h2','h3'):
            rows.append(x);secs.append([len(secs)+1,x,len(rows),len(rows)]);continue
        if 'hamesh' in at: x=FN.sub(r'(\1) ',x)
        rows.append(x)
for i,s in enumerate(secs): s[3]=(secs[i+1][2]-1) if i+1<len(secs) else len(rows)
if secs and secs[0][2]>1: secs.insert(0,[0,'مقدمة',1,secs[0][2]-1]);
for i,s in enumerate(secs): s[0]=i+1
data=[[i+1,r] for i,r in enumerate(rows)]
N=lambda s:re.sub(r'[^ء-ي٠-٩0-9]','',s)
print('rows',len(rows),'secs',len(secs))
files=[];cur=[];size=0
for f in glob.glob('coll/%s_ar_*'%KEY): os.remove(f)
def flush():
    global cur,size
    if not cur:return
    body='COLLDATA("%s","ar",%s)'%(KEY,json.dumps(cur,ensure_ascii=False,separators=(',',':')))
    h=hashlib.md5(body.encode()).hexdigest()
    name='%s_ar_%d_%s.js'%(KEY,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf-8').write(body)
    files.append([cur[0][0],cur[-1][0],name,len(body.encode()),h[:10]]);cur=[];size=0
for r in data:
    cur.append(r);size+=len(r[1])
    if size>90000:flush()
flush()
entry={"key":KEY,"ar":AR,"ur":UR,"en":EN,"sections":[[s[0],s[1],s[2],s[3]] for s in secs],"langs":["ar"],
"files":{"ar":[[a,b,n] for a,b,n,_,_ in files]},"count":len(rows),"an":{},"grp":"ar","author":[AK,AA,AU,AE,int(DY)]}
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
A=[e for e in A if e['key']!=KEY];A.append(entry)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+json.dumps(A,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json',encoding='utf-8'));o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
o['groups'].append({"id":"c_"+KEY,"k":"books","n":{"ur":UR,"en":EN,"ar":AR},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in files],"b":sum(f[3] for f in files)})
json.dump(o,open('offline.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(files),'files')
