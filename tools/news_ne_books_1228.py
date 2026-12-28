#!/usr/bin/env python3
"""28-12-2026: card 20261228f «New books: Nepali translation» for the 11 hadith books (ne layer), cloned from card 20261227zj (gu); also fixes the heading of card 20261227n (Devanagari «नेपाली» inside other UI languages -> each UI's own script). Idempotent. Run after tools/rehash.py is NOT needed."""
import json,re
NE={'ur':'نیپالی','ar':'النيبالية','en':'Nepali','bn':'নেপালি','hi':'नेपाली','gu':'નેપાળી','fr':'népalaise','ne':'नेपाली','rur':'Nepali','ta':'நேபாளி','id':'Nepal','tr':'Nepalce','de':'Nepalesisch','bs':'nepalski','es':'nepalí','pt':'nepalês','ru':'непальский','fa':'نپالی','sw':'Kinepali','ms':'Nepal','uz':'nepalcha','ps':'نیپالي'}
GU={'ur':'گجراتی','ar':None,'en':'Gujarati','bn':'গুজরাটি','hi':'गुजराती','gu':'ગુજરાતી','fr':'gujarati','ne':'गुजराती','rur':'Gujarati','ta':'குஜராத்தி','id':'Gujarat','tr':'Gujaratça','de':'Gujarati','bs':'gudžaratski','es':'gujarati','pt':'guzerate','ru':'гуджарати','fa':'گجراتی','sw':'Kigujarati','ms':'Gujarat','uz':'gujarotcha','ps':'ګجراتي'}
n=json.load(open('news.json',encoding='utf-8'));ids={c['id'] for c in n}
# 1. heading fix of the Nepali Talkhis card
fix=[c for c in n if c['id']=='20261227n'][0]
for u,v in fix['t'].items():
    if u in('ur','ar','en','bn','hi','gu','fr','ne'): continue
    fix['t'][u]=v.replace('नेपाली',NE[u])
# 2. new card
zj=[c for c in n if c['id']=='20261227zj'][0]
if '20261228f' not in ids:
    c=json.loads(json.dumps(zj));c['id']='20261228f';c['d']='28-12-2026'
    c['t']=json.loads(json.dumps(fix['t']))   # same headings as the (fixed) Nepali Talkhis card
    n.insert(0,c);new=[c]
else: new=[]
open('news.json','w',encoding='utf-8').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
h=open('index.html',encoding='utf-8').read().split('\n')
# inline copy: replace the line of 20261227n with the fixed card, add the new card on top of the 20261228e line
for k,l in enumerate(h):
    if l.lstrip().startswith('{"id":"20261227n"'):
        pre=l[:len(l)-len(l.lstrip())];h[k]=pre+json.dumps(fix,ensure_ascii=False,separators=(',',':'))+(',' if l.rstrip().endswith(',') else '')
if new:
    j=[k for k,l in enumerate(h) if l.lstrip().startswith('{"id":"20261228e"')][0];pre=h[j][:len(h[j])-len(h[j].lstrip())]
    h[j:j]=[pre+json.dumps(new[0],ensure_ascii=False,separators=(',',':'))+',']
open('index.html','w',encoding='utf-8').write('\n'.join(h));print('new card',len(new))
