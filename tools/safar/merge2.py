# 01-01-2027: owner's corrected parts (Muse) 2..56 + new persons. usage: python3 tools/safar/merge2.py <parts dir> <corrected dir>
# existing persons keep structure/enrichment/coordinates/names; text leaves are taken from the corrected files where they carry a non-empty value
import json,glob,re,sys,copy
A,B=sys.argv[1],sys.argv[2]
def load(f):
    d=json.load(open(f,encoding='utf-8'));return d if isinstance(d,list) else d.get('imams',d)
new={}
for f in sorted(glob.glob(A+'/imams-journeys-[0-9]*.json'),key=lambda x:int(re.findall(r'-(\d+)\.json',x)[0])):
    for x in load(f):new[x['id']]=x
for f in glob.glob(B+'/*.json'):
    for x in load(f):new[x['id']]=x
D='data/imams_journeys.json'
cur=json.load(open(D,encoding='utf-8'));by={i['id']:i for i in cur['imams']}
PROT={'name','lat','lng','modern_country','order','id','stops','teachers'}
st={'upd':0,'add':0,'skip_stops':0}
def upd(c,n):
    for k,v in n.items():
        if k in PROT or v in (None,'',[],{}):continue
        if isinstance(v,dict) and isinstance(c.get(k),dict):upd(c[k],v)
        elif isinstance(v,(str,int,float,bool)) and isinstance(c.get(k),(str,int,float,bool,type(None))):
            if c.get(k)!=v:c[k]=v;st['upd']+=1
        elif isinstance(v,dict) and k not in c:c[k]=v;st['upd']+=1
def stopkey(s):return (s['city']['en'],s.get('year_hijri'))
for i,n in new.items():
    if i in by:
        c=by[i];upd(c,n)
        if len(c['stops'])==len(n['stops']) and all(stopkey(a)==stopkey(b) for a,b in zip(c['stops'],n['stops'])):
            for a,b in zip(c['stops'],n['stops']):
                upd(a,b)
                for t in ('teachers',):
                    if len(a.get(t,[]))==len(b.get(t,[])):
                        for x,y in zip(a.get(t,[]),b.get(t,[])):upd(x,y)
        else:st['skip_stops']+=1
    else:
        cur['imams'].append(n);by[i]=n;st['add']+=1
for im in cur['imams']:
    for s in im['stops']:
        if s.get('modern_country',{}).get('en')=='Israel':s['modern_country']={'ar':'فلسطين','ur':'فلسطین','en':'Palestine'}
json.dump(cur,open(D,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(st,len(cur['imams']))
