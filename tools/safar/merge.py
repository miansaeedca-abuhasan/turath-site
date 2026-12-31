# merges imams-journeys-N.json (new imams) and the enrichment file into data/imams_journeys.json
import json,sys,glob
D='data/imams_journeys.json'
cur=json.load(open(D,encoding='utf-8'))
by={i['id']:i for i in cur['imams']}
for f in sys.argv[1:]:
    d=json.load(open(f,encoding='utf-8'))
    for im in d.get('imams',[]):
        assert im['id'] not in by,im['id']
        cur['imams'].append(im); by[im['id']]=im
    for e in d.get('enrichments',[]):
        im=by[e['id']]
        orig={s['order']:s for s in im['stops']}
        # teachers: only on the original stop with that order AND the same English city
        for t in e.get('add_teachers',[]):
            s=orig.get(t['stop_order'])
            if not s or s['city']['en']!=t['city_en']:
                print('teacher stop not matched',e['id'],t['stop_order'],t['city_en']);continue
            have={x['en'] for x in s.get('teachers',[])}
            s.setdefault('teachers',[]).extend(x for x in t['teachers'] if x['en'] not in have)
        # new stops are inserted before the original stop whose number they carry (author's order), then all renumbered
        olds=sorted(im['stops'],key=lambda s:s['order'])
        adds=[(a['order'],k,a) for k,a in enumerate(e.get('add_stops',[]))]
        out=[]
        for s in olds:
            for o,k,a in adds:
                if o==s['order'] and not any(x is a for x in out): out.append(a)
            out.append(s)
        for o,k,a in adds:
            if not any(x is a for x in out): out.append(a)
        for n,s in enumerate(out,1): s['order']=n
        im['stops']=out
        ex={}
        if e.get('add_detail'): ex['detail']=e['add_detail']
        if e.get('corrections'): ex['corrections']=e['corrections']
        if e.get('add_sources'): ex['sources']=e['add_sources']
        if ex: im['extra']=ex
# owner rule 31-12-2026: the whole region is Palestine, the name Israel is never used for a country
for im in cur['imams']:
    for st in im['stops']:
        if st.get('modern_country',{}).get('en')=='Israel': st['modern_country']={'ar':'فلسطين','ur':'فلسطین','en':'Palestine'}
json.dump(cur,open(D,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(cur['imams']))
