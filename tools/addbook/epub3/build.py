#!/usr/bin/env python3
"""Arabic library book from an owner's EPUB of the 'oulo' / Section kinds (31-12-2026): Sharh Thalathat al-Usul, Mudhakkira Wasitiyya,
Makarim al-Akhlaq (Uthaymeen), Ma tarakahunna (al-Muzani). Paragraph rows, footnotes = own rows «(n) …» after the paragraph, sections from toc.ncx.
usage: python3 tools/addbook/epub3/build.py <extracted epub dir> <key> <ar> <ur> <en> <authorkey> <ar-author> <ur-author> <en-author> <death> <cat>"""
import re,os,sys,json,glob,hashlib,html
from bs4 import BeautifulSoup,NavigableString
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
D,KEY,AR,UR,EN,AK,AA,AU,AE,DY,CAT=sys.argv[1:12]
T=D+'/OEBPS/'
AD=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁽⁾','0123456789  ')
FROM=str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹','01234567890123456789')
def num(s):
    s=s.translate(SUP).translate(FROM);m=re.search(r'\d+',s);return int(m.group(0)) if m else None
opf=open(T+'content.opf',encoding='utf8').read()
mf={}
for it in re.findall(r'<item\b[^>]*>',opf):
    i=re.search(r'\bid="([^"]+)"',it);h=re.search(r'\bhref="([^"]+)"',it)
    if i and h: mf[i.group(1)]=h.group(1)
spine=[mf[x] for x in re.findall(r'<itemref idref="([^"]+)"',opf) if x in mf]
def soup(f): return BeautifulSoup(open(T+f,encoding='utf8').read(),'lxml')
# notes files: name Notes*, or every non-empty block starts with a marker anchor
MK=re.compile(r'[\s⁰¹²³⁴⁵⁶⁷⁸⁹⁽⁾\d٠-٩]+')
def is_notes(f):
    if os.path.basename(f).startswith('Notes'): return True
    S=soup(f);bl=[p for p in S.find_all(['p','div']) if not p.find(['p','div']) and p.get_text(strip=True)]
    if not bl: return False
    for p in bl:
        c=next((x for x in p.contents if not (isinstance(x,NavigableString) and not str(x).strip())),None)
        if not(c is not None and getattr(c,'name',None)=='a' and MK.fullmatch(c.get_text()) and c.get_text(strip=True)): return False
    return True
targets={f for f in spine if is_notes(f)}
def clean(s): return re.sub(r'\s+',' ',s.replace('\xa0',' ').replace('ﷺ','صلى الله عليه وسلم')).strip()   # no ﷺ symbol (owner rule)
_nc={}
def notes_of(f):
    if f in _nc: return _nc[f]
    S=soup(f);res={'ids':{},'nums':{}}
    for p in S.find_all(['p','div']):
        if p.find(['p','div']): continue
        for a in p.find_all('a'):
            if not a.get_text(strip=True): a.decompose()
        # numbered file: several notes in one block separated by <br><br>, each starting with <a>marker</a>
        anchors=[a for a in p.find_all('a') if True or re.fullmatch(r'[\s⁰¹²³⁴⁵⁶⁷⁸⁹⁽⁾\d٠-٩]+',a.get_text())]
        if anchors or re.match(r'^\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+[\s\xa0]',p.get_text()):
            html_=str(p);html_=re.sub(r'^(<[^>]+>)*\s*([⁰¹²³⁴⁵⁶⁷⁸⁹]+)(?=[\s\xa0])',lambda m:m.group(0)[:len(m.group(0))-len(m.group(2))]+'<a>'+m.group(2)+'</a>',html_);parts=re.split(r'(?=<a\b[^>]*>[⁰¹²³⁴⁵⁶⁷⁸⁹⁽⁾\d٠-٩\s]+</a>)',html_)
            for part in parts:
                q=BeautifulSoup(part,'lxml');a=q.find('a')
                if not a: continue
                n=num(a.get_text());a.decompose();t=clean(q.get_text(' '))
                if n is not None and t: res['nums'][n]=t
        else:
            t=clean(p.get_text(' '));m=re.match(r'^[⁽\(]?[⁰¹²³⁴⁵⁶⁷⁸⁹\d٠-٩]+[⁾\)]?\s*',t)
            if m and p.get('id'): res['ids'][p['id']]=(num(m.group(0)),clean(t[m.end():]))
    _nc[f]=res;return res
rows=[];fileat={};idat={}
def addrow(t,f,eid=None):
    t=clean(t)
    if not t: return None
    rows.append(t);fileat.setdefault(f,len(rows));
    if eid: idat.setdefault((f,eid),len(rows))
    return len(rows)
BLK=['h1','h2','h3','h4','p','div','li']
for f in spine:
    if f in targets or re.search(r'cover|oulo-|nav',f): continue
    _tx=re.sub(r'[ً-ْٰـ]','',soup(f).get_text())
    if 'الحقوق محفوظة' in _tx[:400] and 'قناة' in _tx[:700]: continue
    S=soup(f);body=S.body
    if not body: continue
    for x in body.select('.running-hdr'): x.decompose()
    first=len(rows)+1
    for el in body.find_all(BLK):
        if el.find(BLK): continue
        txt_parts=[[]];
        marks=[]
        def walk(n):
            for c in n.children:
                if isinstance(c,NavigableString): txt_parts[-1].append(str(c))
                elif c.name=='br':
                    if txt_parts[-1] and txt_parts[-1][-1]=='\n': txt_parts.append([]);
                    else: txt_parts[-1].append('\n')
                elif c.name=='a' and c.get('href') and re.fullmatch(r'[\s⁰¹²³⁴⁵⁶⁷⁸⁹⁽⁾\d٠-٩]+',c.get_text()) and c.get_text(strip=True):
                    tf=os.path.normpath(os.path.join(os.path.dirname(f),c['href'].split('#')[0]));fr=c['href'].split('#')[1] if '#' in c['href'] else None
                    N=notes_of(tf);n=num(c.get_text());tx=None
                    if fr and fr in N['ids']: n2,tx=N['ids'][fr];n=n or n2
                    elif n in N['nums']: tx=N['nums'][n]
                    k=len(marks)+1 if n is None else n
                    txt_parts[-1].append(' (%s) '%str(k).translate(AD));marks.append((k,tx))
                else: walk(c)
        walk(el)
        paras=[clean(''.join(p).replace('\n',' ')) for p in txt_parts]
        head=el.name in('h1','h2','h3','h4')
        for pi,pp in enumerate(paras):
            if not pp: continue
            eid=el.get('id') or (el.find(id=True).get('id') if el.find(id=True) else None)
            r=addrow(pp,f,eid)
            if head and r: rows[-1]='§'+rows[-1]
            used=[(k,t) for k,t in marks if '(%s)'%str(k).translate(AD) in pp]
            for k,t in used:
                if t: addrow('(%s) %s'%(str(k).translate(AD),t),f)
                else: print('NOTE TEXT MISSING',f,k)
rows=[r for r in rows if 'صفحة فارغة' not in r]
for i in range(len(rows)-1,max(len(rows)-8,0),-1):
    if re.sub(r'[ً-ْٰ]','',rows[i]).strip() in ('فهرس الكتاب','فهرس الموضوعات') : rows=rows[:i];break
# printed TOC rows (title — page) are dropped; a paragraph that begins with a mark + punctuation joins the previous body row
import itertools
keep=[];remap={}
for i,r in enumerate(rows,1):
    if re.search(r' — [٠-٩]{1,3}$',r) and len(r)<160: remap[i]=None;continue
    if re.fullmatch(r'الصفحة: ?\d+',r): remap[i]=None;continue   # turath page footer («الصفحة: 75»): not text; the page numbers come from tools/pages/build.py
    keep.append(r);remap[i]=len(keep)
def newidx(i):
    while i<=len(rows) and remap.get(i) is None: i+=1
    return remap.get(i,len(keep)+1)
fileat={k:newidx(v) for k,v in fileat.items()};idat={k:newidx(v) for k,v in idat.items()}
rows=keep
for i in range(len(rows)-1):   # a heading cut by the EPUB in the middle of a bracket «… [» + «آل عمران: ٣٧]» = one heading
    if rows[i].startswith('§') and rows[i].rstrip().endswith('[') and re.fullmatch(r'[^\[\]]{1,60}\]',rows[i+1]): rows[i]=rows[i].rstrip()+rows[i+1];rows[i+1]=''
for i in range(len(rows)):
    m=re.match(r'^(\([٠-٩]+\)) ([.،؛:])',rows[i])
    if m and i>0:
        j=i-1
        while j>=0 and re.match(r'^\([٠-٩]+\) ',rows[j]): j-=1
        if j>=0 and not rows[j].endswith(m.group(1)):
            rows[j]=rows[j]+' '+m.group(1)+m.group(2);rows[i]=rows[i][m.end():].strip()
_k=[];_m={}
for i,r in enumerate(rows,1):
    if r.strip(): _k.append(r)
    _m[i]=len(_k) if r.strip() else None
def _ni(i):
    while i<=len(rows) and _m.get(i) is None: i+=1
    return _m.get(i,len(_k)+1)
fileat={k:_ni(v) for k,v in fileat.items()};idat={k:_ni(v) for k,v in idat.items()};rows=_k
# sections from toc.ncx
ncx=open(T+'toc.ncx',encoding='utf8').read();secs=[]
for np_ in re.findall(r'<navPoint\b.*?</navLabel>\s*<content[^>]*src="([^"]+)"',ncx,re.S):pass
for lab,src in re.findall(r'<navLabel>\s*<text>([^<]*)</text>\s*</navLabel>\s*<content[^>]*src="([^"]+)"',ncx):
    lab=clean(html.unescape(lab))
    if not lab or lab=='[No data]' or lab.startswith('فهرس') : continue
    f,_,fr=src.partition('#');f=os.path.normpath(f)
    st=idat.get((f,fr)) if fr else None
    if st is None: st=fileat.get(f)
    if st is None: continue
    secs.append([lab,st])
secs.sort(key=lambda s:s[1])
out=[];seen=set()
for lab,st in secs:
    if st in seen: continue
    seen.add(st);out.append([len(out)+1,lab,st,0])
if not out or out[0][2]>1: out.insert(0,[0,'مقدمة',1,0])
for i,s in enumerate(out): s[0]=i+1; s[3]=(out[i+1][2]-1) if i+1<len(out) else len(rows)
out=[s for s in out if s[3]>=s[2]]
for s_ in out:   # contents label cut by the EPUB in the middle of a bracket: take the joined heading row
    if s_[1].rstrip().endswith('[') and rows[s_[2]-1].startswith('§'): s_[1]=rows[s_[2]-1][1:].strip()

for i,s in enumerate(out): s[0]=i+1
print('rows',len(rows),'secs',len(out))
data=[[i+1,r] for i,r in enumerate(rows)]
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
entry={"key":KEY,"ar":AR,"ur":UR,"en":EN,"sections":out,"langs":["ar"],"files":{"ar":[[a,b,n] for a,b,n,_,_ in files]},"count":len(rows),"an":{},"grp":"ar","author":[AK,AA,AU,AE,int(DY)]}
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
A=[e for e in A if e['key']!=KEY];A.append(entry)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+json.dumps(A,ensure_ascii=False,separators=(',',':'))+')')
o=json.load(open('offline.json',encoding='utf-8'));o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
o['groups'].append({"id":"c_"+KEY,"k":"books","n":{"ur":UR,"en":EN,"ar":AR},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in files],"b":sum(f[3] for f in files)})
json.dump(o,open('offline.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
open('/tmp/epub3_cat.txt','a').write('%s %s\n'%(KEY,CAT))
