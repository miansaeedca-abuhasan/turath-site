#!/usr/bin/env python3
"""enrich.py <sec> [maxchars] : for the person of section <sec> find entries in all site books (Ibn Sa'd, Hilya, Dimashq, Tarikh al-Islam, Isaba, Baghdad, Mizan, Bidaya) by name; prints row id + printed vol/page + text"""
import sys,re,json,glob,pickle,os
sys.path.insert(0,'tools/salaf')
from src import rows,norm
sec=int(sys.argv[1]);MX=int(sys.argv[2]) if len(sys.argv)>2 else 1800
ar=None
for f in glob.glob('tools/salaf/bio/*.json'):
    for b in json.load(open(f,encoding='utf8')):
        if b['replace']==sec: ar=b['ar']
if ar is None:
    m=json.load(open('tools/salaf/base/meta.json',encoding='utf8'))['sections']
    for s in m:
        if s[0]==sec: ar=s[4]
STOP={'ابو','ابن','بن','ابي','رحمه','الله','رضي','عنه','امام','الشيخ'}
name=norm(re.sub(r'\(.*?\)','',ar))
toks=[t for t in re.sub(r'ت \d+.*','',name).split() if t not in STOP]
print('SEC',sec,ar,'| tokens',toks)
BK=[('sh146','ابن سعد'),('sh10495','حلیہ'),('sh71','دمشق'),('sh12397','تاریخ الاسلام'),('sh9767','اصابہ'),('sh23764','بغداد'),('sh1692','میزان'),('sh4445','بدایہ'),('sh2170','جرح و تعدیل'),('sh1290','تہذیب التہذیب'),('sh2171','کاشف'),('sh9170','ثقات عجلی'),('sh149213','تذہیب'),('sh5885','طبقات نسائی'),('sh1714','تاریخ اصبہان'),('sh11077','تاریخ جرجان'),('sh12288','استیعاب'),('sh1110','اسد الغابہ'),('sh21481','معرفہ ابن مندہ'),('sh10490','معرفہ ابو نعیم'),('sh13041','ضعفاء عقیلی'),('sh12579','کامل ابن عدی'),('sh36357','لسان المیزان'),('sh1893','تعجیل'),('sh5836','مغنی'),('sh3508','ابن معین دوری'),('sh148','ابن معین دارمی'),('sh101','ابن معین ابن محرز'),('sh1440','ابن ابی خیثمہ 2'),('sh8477','ابن ابی خیثمہ 3'),('sh2331','علل احمد'),('sh8274','طبقات ابو عروبہ'),('sh12993','ارشاد خلیلی'),('sh96228','تکمیل'),('sh20881','جامع علوم احمد'),('sh5881','دارقطنی تابعین'),('sh5782','تاریخ اوسط بخاری')]
need=toks[:3]
for key,lab in BK:
    cache='/tmp/enr_%s.pkl'%key
    if os.path.exists(cache): R=pickle.load(open(cache,'rb'))
    else:
        R=[(r[0],norm(r[1]),r[1]) for r in rows(key)];pickle.dump(R,open(cache,'wb'))
    hits=0
    for rid,n,raw in R:
        if key=='sh12397':
            for m in re.finditer(r'[٠-٩]+\s*-\s*',raw):
                seg=norm(raw[m.end():m.end()+90])
                if all(w in seg for w in need):
                    s=m.end();m2=re.search(r'\s[٠-٩]{1,3}\s*-\s+(?=\S)',raw[s+20:]);e=s+20+m2.start() if m2 else len(raw)
                    print('##',lab,rid,raw[s:min(e,s+MX)].replace('\n',' '));hits+=1;break
        else:
            if all(w in n[:160] for w in need):
                print('##',lab,rid,len(raw),raw[:MX].replace('\n',' '));hits+=1
        if hits>=2:break
    if not hits:print('##',lab,'-- none')
