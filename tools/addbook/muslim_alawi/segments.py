# Rows of the Turkish Muslim that hold several narrations: store where each narration starts (row ext `sg` = [[char offset, label],...])
# so the page shows them as separate hadith cards (same ids, so every language layer, index and page label stays valid).
# usage: python3 segments.py <Alawi json>   (needs /tmp/mal_sg.json from offsets.py)
import json,sys,re,hashlib,glob,os
d=json.load(open(sys.argv[1],encoding='utf-8'));sg=json.load(open('/tmp/mal_sg.json'))
plan={}
for h,l in sg.items():
    if any(p is None for p,_ in l):continue
    seen={}
    for p,e in sorted(l):
        if p not in seen:seen[p]=e
    if len(seen)<2:continue
    offs=sorted(seen);offs[0]=0
    lab=lambda e:re.match(r'\[([^\]]+)\]',d[e]['number']).group(1)
    plan[int(h)]=[[o,lab(seen[o] if o else seen[sorted(seen)[0]])] for o in offs]
print('rows to split',len(plan),sorted(plan))
REG=json.loads(open('coll/index.js',encoding='utf8').read()[len('COLLS('):-1]);E=[x for x in REG if x['key']=='muslim'][0]
o=json.load(open('offline.json'));g=[x for x in o['groups'] if x['id']=='c_muslim'][0]
for f in E['files']['ar']:
    fn='coll/'+f[2]
    if '_ar_3_' in fn:continue
    t=open(fn,encoding='utf8').read();i=t.index(',[[')+1;rows=json.loads(t[i:t.rindex(')')]);ch=0
    for r in rows:
        if r[0] in plan:
            ext=r[3] if len(r)>3 and isinstance(r[3],dict) else {}
            if len(r)>3 and not isinstance(r[3],dict):continue
            ext['sg']=plan[r[0]];ch+=1
            while len(r)<3:r.append('')
            if len(r)==3:r.append(ext)
            else:r[3]=ext
    if not ch:continue
    body='COLLDATA("muslim","ar",%s)'%json.dumps(rows,ensure_ascii=False,separators=(',',':'))
    n='muslim_ar_%s_%s.js'%(re.search(r'_ar_(\d)_',fn).group(1),hashlib.md5(body.encode()).hexdigest()[:6])
    os.remove(fn);open('coll/'+n,'w',encoding='utf8').write(body)
    g['f']=[x for x in g['f'] if x[0]!='coll/'+f[2]];bb=body.encode();g['f'].append(['coll/'+n,hashlib.md5(bb).hexdigest()[:10],'coll/'+n,len(bb)]);f[2]=n;print(fn,'->',n,ch)
g['b']=sum(x[3] for x in g['f'])
open('coll/index.js','w',encoding='utf8').write('COLLS('+json.dumps(REG,ensure_ascii=False,separators=(',',':'))+')')
json.dump(o,open('offline.json','w'),ensure_ascii=False,separators=(',',':'))
