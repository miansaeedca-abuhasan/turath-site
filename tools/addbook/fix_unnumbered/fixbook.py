#!/usr/bin/env python3
"""Al-Shari'ah (Ajurri) sh13035: the site had only the NUMBERED paragraphs of EPUB 13035 (1990 rows).  The EPUB also holds hadith WITHOUT a printed
number (and the opening of the book); they are inserted as rows in reading order.  Fragments of a hadith that the EPUB cut at a page end are put in front of
the numbered row they belong to.  Old rows keep their text.  Rewrites: coll/sh13035_ar_*, jx file, registry (sections, an, count, files), idb/ch_sh13035.js,
the word index coll/ix/*.js (postings of sh13035), offline.json.  Then run: python3 tools/pages/build.py 13035 ; python3 tools/rehash.py ; bump sw.js.
usage: shariah.py <epub> [--write]"""
import os,re,sys,json,glob,zipfile,html,hashlib,unicodedata
os.chdir('/home/claude/turath-site')
KEY=sys.argv[1];WRITE='--write' in sys.argv
sys.path.insert(0,'tools/pages')
from align import epubs
_MAP=json.load(open('tools/pages/map.json')) if os.path.exists('tools/pages/map.json') else {}
_eid=_MAP.get(KEY) or KEY[2:]
_f=epubs()[_eid][-1]
EPUB=_f if isinstance(_f,str) else None
assert EPUB,'epub inside a zip - not supported'
tr=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
DIA=re.compile(r'[ً-ْٰـ]');LET=re.compile(r'[^ء-ي]')
def nl(s): return LET.sub('',DIA.sub('',s))
def clean(t):
    t=re.sub(r'\s*⦗[٠-٩0-9]+⦘\s*',' ',t);t=t.replace('صلى الله عليه وآله وسلم','صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ')
    return re.sub(r'\s+',' ',t).strip()
# ---------------- EPUB items
z=zipfile.ZipFile(EPUB)
names=sorted([n for n in z.namelist() if re.search(r'page_(\d+)_(\d+)\.xhtml$',n)],key=lambda n:tuple(int(x) for x in re.search(r'page_(\d+)_(\d+)',n).groups()))
items=[]
for n in names:
    t=z.read(n).decode('utf8');body=t[t.index('<body>'):]
    for m in re.finditer(r'<(p|h2)([^>]*)>(.*?)</\1>',body,re.S):
        tag,attr,txt=m.groups()
        if 'text-center' in attr: continue
        txt=html.unescape(re.sub(r'<[^>]+>','',txt)).strip()
        if not txt: continue
        mm=re.match(r'^([٠-٩]+)\s*-\s*(.*)$',txt,re.S) if tag=='p' else None
        if mm: items.append(('num',int(mm.group(1).translate(tr)),mm.group(2)))
        else: items.append((tag,None,txt))
ST={'أخبرنا','حدثنا','وحدثنا','وأخبرنا','وأنا','حدثني','وحدثني','أخبرني','وأخبرني','أنبأنا','وأنبأنا','ثنا','نا','أنا','وثنا','ونا','فحدثنا','وأخبرناه','وحدثناه','أخبرناه','حدثناه','أنبأناه','وأنبأناه','أخبرنا'}
def starter(t): return DIA.sub('',t).split(' ')[0].strip(':،') in ST
# ---------------- units in reading order
units=[];heads=[];cur=None;prefix='';H2POS=[]
def new_unit(num,text):
    global cur,heads
    u={'num':num,'text':text,'heads':heads,'old':False};heads=[];units.append(u);cur=u;return u
for i,(k,num,txt) in enumerate(items):
    if k=='num':
        pre=prefix;prefix=''
        u=new_unit(num,clean(txt));u['num_marker']=True;u['pre']=pre
        if pre: u['text']=(pre+' '+u['text']).strip();u['prefixed']=True
        continue
    if k=='h2':
        if cur and cur['num']==1 and cur.get('num_marker') and cur['text']=='':      # hadith 1: the bab title carries the opening prose of the book
            full=clean(txt);j=full.find('قال محمد بن الحسين')
            cur['title']=full[:j].strip();cur['text']=full[j:].strip();cur['h1']=True
        else: heads.append(clean(txt));H2POS.append((clean(txt),len(units)))
        continue
    t=clean(txt)
    if not t: continue
    nxt=next((x for x in items[i+1:] if x[0]!='p' or clean(x[2])),None)
    if len(nl(t))<45 and nxt and nxt[0]=='num':     # a fragment cut at a page end: it belongs in front of the next numbered hadith
        prefix=(prefix+' '+t).strip();continue
    if starter(t) and len(nl(t))>=45 or cur is None: new_unit(None,t);continue
    cur['text']=(cur['text']+' '+t).strip()
# ---------------- old rows
reg=open('coll/index.js',encoding='utf8').read();REG=json.loads(reg[reg.index('COLLS(')+6:reg.rindex(')')]);B=[x for x in REG if x['key']==KEY][0]
OLDFILES=[f[2] for f in B['files']['ar']]
rows=[]
for _f2 in OLDFILES:
    t=open('coll/'+_f2,encoding='utf8').read();rows+=json.loads(t[t.index(',[[')+1:t.rindex(')')])
an={}
for st,num,cnt in B['an']['_r']:
    for k in range(cnt): an[st+k]=num+k
numbered=[u for u in units if u['num'] is not None and u['text'] and not u.get('h1')]
assert len(numbered)==len(rows),(len(numbered),len(rows))
bad=0
for u,r in zip(numbered,rows):
    assert u['num']==an.get(r[0],u['num']),(u['num'],r[0],an.get(r[0]))
    u['old']=True;u['rid']=r[0];u['rtext']=r[1]
    if nl(u['text'])[:40]!=nl(r[1])[:40] and not u.get('prefixed'): bad+=1
print('old rows matched',len(numbered),'prefix mismatches',bad)
# ---------------- numbers for the new units (only where the gap is filled exactly)
anch=[i for i,u in enumerate(units) if u['num'] is not None]
report=[]
for a,b in zip(anch,anch[1:]+[None]):
    run=[u for u in units[a+1:(b if b is not None else len(units))] if u['num'] is None]
    if not run: continue
    lo=units[a]['num'];hi=units[b]['num'] if b is not None else None
    if hi is not None and hi-lo-1==len(run):
        for k,u in enumerate(run): u['num']=lo+1+k;u['assigned']=True
    else: report.append((lo,hi,len(run)))
for u in units[:units.index(next(x for x in units if x['old']))]:   # nothing before the first numbered hadith is numbered, except hadith 1
    pass
newn=[u for u in units if not u['old']]
print('units',len(units),'new rows',len(newn),'numbered by gap',sum(1 for u in newn if u.get('assigned')),'hadith 1 row',sum(1 for u in newn if u.get('h1')))
print('gaps with no safe numbering (number before, number after, new rows):',report)
for u in newn[:200]:
    print(' NEW',u['num'],'|',u['text'][:60].replace('\n',' '),'…',len(u['text']))
# ---------------- ids
for k,u in enumerate(units): u['id']=k+1
N=len(units);old2new={u['rid']:u['id'] for u in units if u['old']}
mono=all(a<b for a,b in zip(sorted(old2new),sorted(old2new.values())))
print('rows',N,'monotone',mono)
json.dump({'units':units},open('/tmp/claude-0/-home-claude/c78c1915-dfa8-5395-875d-805b90bb4e15/scratchpad/units_'+KEY+'.json','w'),ensure_ascii=False)
if not WRITE: sys.exit()
exec(open('tools/addbook/fix_unnumbered/write_parts.py',encoding='utf8').read())
