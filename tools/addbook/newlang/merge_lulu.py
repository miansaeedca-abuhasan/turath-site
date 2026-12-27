#!/usr/bin/env python3
"""Owner 27-12-2026: «اللؤلؤ والمرجان (متفق علیہ)» (lulu, English, 1910 rows with isnad) and «اللؤلؤ والمرجان» (lulumarjan, 10 languages, 1906 hadith) are the SAME work.
The English layer is copied onto the lulumarjan rows (pairs in lulu_pairs.json: DP over tf-idf cosine of the Arabic, then checked by hand: lulu 968/969 = marjan 1082/1083 (order differs), lulu 1472+1473 = marjan 1469, lulu 1523 = marjan 1519+1520 (only 1519 carries the English)): lulu rows 950-953 are ONE hadith (Zainab / Umm Habiba, 3 narrations) and row 1591 repeats row 1590."""
import json,sys,re,collections
sys.path.insert(0,'tools/addbook/newlang');import lib,bn_merge as m
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')]);K={e['key']:e for e in A}
def rows(k,l):
    r=[];[r.extend(m.load('coll/'+x[2])) for x in K[k]['files'][l]];return r
a={r[0]:r[1] for r in rows('lulu','ar')};b={r[0]:r[1] for r in rows('lulumarjan','ar')};en={r[0]:r[1] for r in rows('lulu','en')}
PM={int(k):v for k,v in json.load(open('tools/addbook/newlang/lulu_pairs.json')).items()}
assert en[1590]==en[1591],'1591 is not a duplicate'
out=[]
for k in range(1,len(b)+1):
    if k in PM: out.append([k,'\n'.join(en[i] for i in PM[k])])
print('en rows',len(out))
B=K['lulumarjan'];fl=lib.write_files('lulumarjan','en',out);B['files']['en']=[[x,y,n] for x,y,n,_,_ in fl]
if 'en' not in B['langs']: B['langs'].insert(B['langs'].index('ur')+1,'en')
B['author']=K['lulu'].get('author')
o=json.load(open('offline.json',encoding='utf-8'));G=[x for x in o['groups'] if x['id']=='c_lulumarjan']
for g in G:
  g['f']=[x for x in g['f'] if not re.search(r'coll/lulumarjan_en_',x[0])]+[['coll/'+n,h,'coll/'+n,sz] for x,y,n,sz,h in fl];g['b']=sum(x[3] for x in g['f'])
open('coll/index.js','w',encoding='utf-8').write('COLLS('+lib.jd(A)+')');open('offline.json','w',encoding='utf-8').write(lib.jd(o))
