#!/usr/bin/env python3
"""Owner 27-12-2026: owner's file missing_urdu_filled.json (12 books, ids = site ids) -> empty Urdu rows filled.
Glyph/حضرت cleaning as in fill_urdu_gaps.clean; row shape follows each book's own layer; only rows still empty are written."""
import sys,json,re
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
import importlib.util
sp=importlib.util.spec_from_file_location('f','tools/addbook/newlang/fill_urdu_gaps.py');f=importlib.util.module_from_spec(sp);sp.loader.exec_module(f)
MAP={'جامع ترمذی':'tirmidhi','المستدرک للحاکم':'hakim','صحیح بخاری':'bukhari','صحیح مسلم (ترکی نسخہ)':'muslim','شمائل ترمذی':'shamail','سنن الدارقطني':'sh9771','سنن دارمی':'darimi','سنن ابن ماجہ':'ibnmajah','السنن الکبریٰ للنسائی':'kubranasai','سنن نسائی':'nasai'}
d=json.load(open(sys.argv[1],encoding='utf-8'))
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A}
o=json.load(open('offline.json',encoding='utf-8'));rep={}
for bk,key in MAP.items():
    H=[h for h in d[bk]['hadith'] if h['urdu'].strip()]
    if not H: continue
    rows=[]
    for x in K[key]['files']['ur']: rows.extend(m.load('coll/'+x[2]))
    have={r[0]:r for r in rows};style=sum(1 for r in rows if ' ،' in r[1])>len(rows)/2
    four=next((r for r in rows if len(r)==4),None);n=0
    for h in H:
        i=h['id'];t=f.clean(h['urdu'].strip())
        if i in have and have[i][1].strip(): continue
        new=[i,f.spaced(t) if (four and style) else f.tidy(t)]
        if four: new+=['',{'u2':f.tidy(t)}] if key in('muslim','nasai','ibnmajah') else ['',{}]
        if i in have: rows[rows.index(have[i])]=new
        else: rows.append(new)
        n+=1
    rows.sort(key=lambda r:r[0]);fl=lib.write_files(key,'ur',rows);K[key]['files']['ur']=[[a,b,nm] for a,b,nm,_,_ in fl]
    for g in o['groups']:
        if g['id']=='c_'+key:
            g['f']=[x for x in g['f'] if not re.search(r'coll/%s_ur_'%key,x[0])]+[['coll/'+nm,hh,'coll/'+nm,sz] for a,b,nm,sz,hh in fl];g['b']=sum(x[3] for x in g['f'])
    rep[key]=n;print(key,'filled',n)
open('offline.json','w',encoding='utf-8').write(lib.jd(o));open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')')
