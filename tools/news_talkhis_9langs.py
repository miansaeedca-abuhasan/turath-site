#!/usr/bin/env python3
"""27-12-2026: 9 more Talkhis translation languages -> 9 news cards 20261227za..zi cloned from card 20261227z (heading language name replaced). Idempotent."""
import json,re
OLD={'ur':'آذربائیجانی','ar':'أذربيجانية','en':'Azerbaijani','bn':'আজারবাইজানি','hi':'अज़रबैजानी','gu':'અઝરબૈજાની','fr':'azerbaïdjanaise','*':'Azərbaycanca'}
# code: (ur, ar, en, bn, hi, gu, fr, native)
N=[('za','fil','فلپینو','الفلبينية','Filipino','ফিলিপিনো','फ़िलिपीनो','ફિલિપિનો','philippine','Filipino'),
('zb','it','اطالوی','الإيطالية','Italian','ইতালীয়','इतालवी','ઇટાલિયન','italienne','Italiano'),
('zc','ja','جاپانی','اليابانية','Japanese','জাপানি','जापानी','જાપાનીઝ','japonaise','日本語'),
('zd','jv','جاوی','الجاوية','Javanese','জাভানিজ','जावानी','જાવાનીઝ','javanaise','Basa Jawa'),
('ze','tg','تاجک','الطاجيكية','Tajik','তাজিক','ताजिक','તાજિક','tadjike','Тоҷикӣ'),
('zf','tt','تاتار','التترية','Tatar','তাতার','तातार','તતાર','tatare','Татарча'),
('zg','tk','ترکمان','التركمانية','Turkmen','তুর্কমেন','तुर्कमेन','તુર્કમેન','turkmène','Türkmençe'),
('zh','ug','اویغور','الأويغورية','Uyghur','উইঘুর','उइगुर','ઉઇગુર','ouïghoure','ئۇيغۇرچە'),
('zi','wo','ولوف','الولوف','Wolof','ওলোফ','वोलोफ़','વોલોફ','wolof','Wolof')]
n=json.loads(open('news.json',encoding='utf-8').read());base=[c for c in n if c['id']=='20261227z'][0]
def mk(r):
    c=json.loads(json.dumps(base));c['id']='20261227'+r[0]
    new=dict(zip(['ur','ar','en','bn','hi','gu','fr'],r[2:9]))
    for u,v in c['t'].items():
        o=OLD.get(u,OLD['*']);assert o in v,(u,v);c['t'][u]=v.replace(o,new.get(u,r[9]))
    return c
ids={c['id'] for c in n}
new=[mk(r) for r in N if '20261227'+r[0] not in ids]
n=new[::-1]+n if new else n   # newest first: zi ... za, then z
open('news.json','w',encoding='utf-8').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
h=open('index.html',encoding='utf-8').read().split('\n')
j=[k for k,l in enumerate(h) if l.lstrip().startswith('{"id":"20261227z"')][0];pre=h[j][:len(h[j])-len(h[j].lstrip())]
h[j:j]=[pre+json.dumps(c,ensure_ascii=False,separators=(',',':'))+',' for c in new[::-1]]
open('index.html','w',encoding='utf-8').write('\n'.join(h));print('cards',len(new))
