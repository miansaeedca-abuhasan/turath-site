#!/usr/bin/env python3
"""Fourth batch (28-12-2026): interface language pa Punjabi (Gurmukhi). Run ONCE (refuses if /*NEWUI4*/ present). Texts: tools/ui_new/txt/pa.txt (314 lines, order of tr.S)."""
import sys,json,re
sys.path.insert(0,'tools/ui_new')
import tr
KEYS=list(tr.S)
ALL4=['ur','ar','en','bn','hi','gu','fr','ne','pa','rur','ta','id','tr','de','bs','es','pt','ru','fa','sw','ms','uz','ps']
js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
TJ=['ਹਮਜ਼ਤ ਅਲ-ਵਸਲ','ਸ਼ਮਸੀ ਲਾਮ','ਨਾ ਪੜ੍ਹਿਆ ਜਾਣ ਵਾਲਾ ਹਰਫ਼','ਕੁਦਰਤੀ ਮੱਦ (੨)','ਮੱਦ ਆਰਿਜ਼ / ਲੀਨ (੨, ੪, ੬)','ਮੱਦ ਮੁੱਤਸਿਲ (੪, ੫)','ਮੱਦ ਮੁਨਫ਼ਸਿਲ (੪, ੫)','ਮੱਦ ਲਾਜ਼ਿਮ (੬)','ਗ਼ੁੰਨਾ','ਇਖ਼ਫ਼ਾ','ਬੁੱਲ੍ਹਾਂ ਦਾ ਇਖ਼ਫ਼ਾ','ਗ਼ੁੰਨੇ ਨਾਲ ਇਦਗ਼ਾਮ','ਬਿਨਾਂ ਗ਼ੁੰਨੇ ਇਦਗ਼ਾਮ','ਬੁੱਲ੍ਹਾਂ ਦਾ ਇਦਗ਼ਾਮ','ਇਦਗ਼ਾਮ ਮੁਤਜਾਨਿਸੈਨ','ਇਦਗ਼ਾਮ ਮੁਤਕਾਰਿਬੈਨ','ਇਕਲਾਬ','ਕ਼ਲਕ਼ਲਾ']
G=({'agreed':'ਮੁੱਤਫ਼ਕ਼ ਅਲੈਹ','s':'ਸਹੀਹ','h':'ਹਸਨ','d':'ਜ਼ਈਫ਼'},{'translation':'ਤਰਜਮਾ','intro_kitab':'ਕਿਤਾਬ ਦਾ ਮੁੱਖਬੰਧ','intro_majmu':'ਸੰਗ੍ਰਹਿ ਦਾ ਮੁੱਖਬੰਧ','intro':'ਬਾਬ ਦਾ ਮੁੱਖਬੰਧ','sharh':'ਸ਼ਰਹ','alfaz':'ਸ਼ਬਦਾਂ ਦੇ ਅਰਥ','buhuth':'ਹਦੀਸ ਉੱਤੇ ਵਿਚਾਰ','duroos':'ਸਬਕ','extra':'ਵਾਧੂ ਨੋਟ'},{'matn':'ਮਤਨ','sanad':'ਸਨਦ','chapter':'ਬਾਬ','takhrij':'ਤਖ਼ਰੀਜ','translation':'ਤਰਜਮਾ','sharh':'ਸ਼ਰਹ','alfaz':'ਸ਼ਬਦ','buhuth':'ਵਿਚਾਰ','duroos':'ਸਬਕ','extra':'ਨੋਟ','number':'ਨੰਬਰ','semantic':'ਭਾਵ','ref':'ਸਰੋਤ','intro':'ਮੁੱਖਬੰਧ','intro_kitab':'ਮੁੱਖਬੰਧ','intro_majmu':'ਮੁੱਖਬੰਧ'})
NAMES=dict(zip(ALL4,['ਉਰਦੂ','ਅਰਬੀ','ਅੰਗਰੇਜ਼ੀ','ਬੰਗਾਲੀ','ਹਿੰਦੀ','ਗੁਜਰਾਤੀ','ਫ਼ਰਾਂਸੀਸੀ','ਨੇਪਾਲੀ','ਪੰਜਾਬੀ','ਰੋਮਨ ਉਰਦੂ','ਤਾਮਿਲ','ਇੰਡੋਨੇਸ਼ੀਆਈ','ਤੁਰਕੀ','ਜਰਮਨ','ਬੋਸਨੀਆਈ','ਸਪੇਨੀ','ਪੁਰਤਗਾਲੀ','ਰੂਸੀ','ਫ਼ਾਰਸੀ','ਸਵਾਹਿਲੀ','ਮਲਾਈ','ਉਜ਼ਬੇਕ','ਪਸ਼ਤੋ']))
PANAME=dict(ur='پنجابی',ar='البنجابية',en='Punjabi',bn='পাঞ্জাবি',hi='पंजाबी',gu='પંજાબી',fr='Pendjabi',ne='पन्जाबी',rur='Punjabi',ta='பஞ்சாபி',id='Punjabi',tr='Pencapça',de='Punjabi',bs='Pandžabi',es='Panyabí',pt='Punjabi',ru='Панджаби',fa='پنجابی',sw='Kipunjabi',ms='Punjabi',uz='Panjobcha',ps='پنجابي')
W=dict(h='ਹਦੀਸ',hno='ਹਦੀਸ ਨੰਬਰ',bk='ਕਿਤਾਬਾਂ',tot='ਕੁੱਲ ਹਦੀਸਾਂ',vs='ਆਇਤਾਂ',juz='ਪਾਰਾ',ruku='ਰੁਕੂਅ',sura='ਸੂਰਤ',taf='ਆਇਤ ਦੀ ਤਫ਼ਸੀਰ',more='ਹੋਰ ਨਤੀਜੇ — ਖੋਜ ਘਟਾਉਣ ਲਈ ਸ਼ਬਦ ਵਧਾਓ',eve='ਸ਼ਾਮ ਦੇ ਅਜ਼ਕਾਰ',mor='ਸਵੇਰ ਦੇ ਅਜ਼ਕਾਰ',adv='ਨਸੀਹਤ',par='ਪੈਰ੍ਹਾ',pars='ਪੈਰ੍ਹੇ',prn='ਛਪਾਈ ਨੰਬਰ',sim='ਮਿਲਦੇ-ਜੁਲਦੇ',cho='ਚੁਣੇ ਹੋਏ',rep='ਦੁਹਰਾਓ',rnd='ਗੇੜ',va='ਅਰਬੀ ਆਵਾਜ਼',vu='ਉਰਦੂ ਆਵਾਜ਼',ve='ਅੰਗਰੇਜ਼ੀ ਆਵਾਜ਼',nov='ਇਸ ਫ਼ੋਨ/ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਆਵਾਜ਼ ਨਹੀਂ ਮਿਲੀ:',first='ਪਹਿਲੇ',shown='ਵਿਖਾਏ ਗਏ — ਖੋਜ ਘਟਾਉਣ ਲਈ ਸ਼ਬਦ ਵਧਾਓ',d='ਵਫ਼ਾਤ',ah='ਹਿ.',ib='ਵਿੱਚ',ob='ਹੋਰ ਕਿਤਾਬਾਂ',wd='ਸ਼ਬਦ ਜਾਂ ਹਦੀਸ ਨੰਬਰ',ahd='ਹਦੀਸਾਂ',ab='ਅਰਬੀ',ub='ਉਰਦੂ',eb='ਅੰਗਰੇਜ਼ੀ',ch='ਚੁਣੀਆਂ ਹਦੀਸਾਂ',all='ਸਲਫ਼ ਦੀਆਂ ਸਾਰੀਆਂ ਨਸੀਹਤਾਂ',nowh='ਹਦੀਸ',inb='{b} ਕਿਤਾਬਾਂ ਵਿੱਚ',noay='ਇਸ ਸੂਰਤ ਵਿੱਚ ਇਸ ਨੰਬਰ ਦੀ ਆਇਤ ਨਹੀਂ:')
FT=["ਹਦੀਸ ਦਾ ਮਤਨ","ਪੂਰੀ ਸਨਦ ਸਮੇਤ ਹਦੀਸ","ਇਸ ਹਦੀਸ ਦਾ ਸਨਦ ਸਮੇਤ ਪੂਰਾ ਮਤਨ ਸਾਡੀਆਂ ਕਿਤਾਬਾਂ ਵਿੱਚ ਨਹੀਂ ਮਿਲਿਆ।","ਅਲ-ਜਾਮਿਅ ਦਾ ਮਤਨ ਆਮ ਲਿਖਤ ਵਿੱਚ ਹੈ; ਹਦੀਸ ਦਾ ਬਾਕੀ ਹਿੱਸਾ ਅਤੇ ਉਸ ਦੀ ਸਨਦ ਫਿੱਕੇ ਹਨ"]
AL=dict(hd="ਅੰਗਰੇਜ਼ੀ ਆਡੀਓ",ch="ਪੂਰਾ ਬਾਬ ਸੁਣੋ (ਅੰਗਰੇਜ਼ੀ)",stop="ਰੋਕੋ",nx="ਅਗਲਾ",pv="ਪਿਛਲਾ",title="ਬਾਬ ਦਾ ਸਿਰਲੇਖ",had="ਹਦੀਸ",min="ਮਿੰ")
GP=["ਐਪ ਇੰਸਟਾਲ ਕਰੋ","ਇੱਥੇ ਉਪਲਬਧ"];IP=["ਹੋਮ ਸਕ੍ਰੀਨ ਉੱਤੇ ਜੋੜੋ","ਆਈਫ਼ੋਨ"];DP=["ਕੰਪਿਊਟਰ ਉੱਤੇ ਇੰਸਟਾਲ ਕਰੋ","ਡੈਸਕਟਾਪ"]
DH=["ਕਰੋਮ ਜਾਂ ਐਜ ਵਿੱਚ: ਪਤਾ ਪੱਟੀ ਦੇ ਸੱਜੇ ਪਾਸੇ ਇੰਸਟਾਲ ਦਾ ਨਿਸ਼ਾਨ ਦਬਾਓ, ਫਿਰ «Install» ਚੁਣੋ।","ਸਫ਼ਾਰੀ (ਮੈਕ) ਵਿੱਚ: ਫ਼ਾਈਲ ਮੀਨੂ ਤੋਂ «Add to Dock» ਚੁਣੋ।","ਫ਼ਾਇਰਫ਼ੌਕਸ ਇਹ ਸਹੂਲਤ ਨਹੀਂ ਦਿੰਦਾ; ਸਾਈਟ ਨੂੰ ਕਰੋਮ ਜਾਂ ਐਜ ਵਿੱਚ ਖੋਲ੍ਹੋ।"]
PM=["ਐਪ ਵਾਂਗ ਵਰਤੋ: ਜਲਦੀ ਖੁੱਲ੍ਹਦੀ ਹੈ ਅਤੇ ਵਰਤਣੀ ਸੌਖੀ ਹੈ।","ਬਾਅਦ ਵਿੱਚ"]
MM=["ਅੱਪਡੇਟ ਉਪਲਬਧ ਹੈ: ਨਵੀਆਂ ਕਿਤਾਬਾਂ ਅਤੇ ਸੁਧਾਰ ਲੈਣ ਲਈ ਰੀਫ਼ਰੈਸ਼ ਕਰੋ","ਰੀਫ਼ਰੈਸ਼"]
s=open('index.html',encoding='utf-8').read()
assert '/*NEWUI4*/' not in s
n0=len(s)
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:90],s.count(a))
    s=s.replace(a,b)
# A. names blocks
m=re.search(r"/\*NEWUI\*/const NLC=\[(.*?)\];/\*NEWUI2\*/const NLN=(\{.*?\}\}),OLN=(\{.*?\}\});/\*NEWUI3\*/\n",s,re.S)
assert m
nlc=[x.strip("'") for x in m.group(1).split(',')]
NLN=json.loads(m.group(2));OLN=json.loads(m.group(3))
for u,d in NLN.items(): d['pa']=PANAME[u]
NLN['pa']={k:NAMES[k] for k in nlc+['pa']}
OLN['pa']={k:NAMES[k] for k in ['ur','ar','en','bn','hi','gu','fr','ne','pa']}
nlc.append('pa')
s=s[:m.start()]+"/*NEWUI*/const NLC=[%s];/*NEWUI2*/const NLN=%s,OLN=%s;/*NEWUI3*//*NEWUI4*/\n"%(','.join("'%s'"%x for x in nlc),js(NLN),js(OLN))+s[m.end():]
# B. I.pa block after the last I.ps= line
lines=s.split('\n');ix=max(i for i,l in enumerate(lines) if l.startswith('I.ps=I.ps||{}'))
vals=open('tools/ui_new/txt/pa.txt',encoding='utf-8').read().split('\n')
if vals and vals[-1]=='':vals.pop()
assert len(vals)==len(KEYS),len(vals)
d=dict(zip(KEYS,vals));d['grade']=G[0];d['kind']=G[1];d['field']=G[2];d['tjNames']=TJ;d['langs']=dict(NAMES)
lines.insert(ix+1,"I.pa=I.pa||{};Object.assign(I.pa,%s);"%js(d))
s='\n'.join(lines)
# C. NFW word table
mm=re.search(r"const NFW=(\{.*?\});const NFJ=",s,re.S);assert mm
nfw=json.loads(mm.group(1));nfw['pa']=W
s=s[:mm.start(1)]+js(nfw)+s[mm.end(1):]
# D. FT
i=s.index('\n ps:["د حدیث متن"');k=s.index(']',i+10)
s=s[:k+1]+",\n pa:"+js(FT)+s[k+1:]
# E. ascii code lists: add 'pa' after 'ps' (no duplicates)
def addpa(mo):
    t=mo.group(0)
    if "'pa'" in t: return t
    inner=re.findall(r"'([^']*)'",t)
    if not all(re.fullmatch(r'[a-z]{2,3}',x) for x in inner): return t
    return re.sub(r"'ps'(\s*\])",lambda q:"'ps',"+("" if ', ' not in t else " ")+"'pa'"+q.group(1),t)
s=re.sub(r"\[[^\[\]]*'ps'\s*\]",addpa,s)
# pair lists with names
cnt=s.count("['ps','پښتو','ps']");assert cnt==1
s=s.replace("['ps','پښتو','ps']","['ps','پښتو','ps'],['pa','ਪੰਜਾਬੀ','pa']")
s=s.replace("['ps','پښتو']]","['ps','پښتو'],['pa','ਪੰਜਾਬੀ']]")
# F. keyed objects
rep('ps:"د غږ لپاره سکرین ټک کړئ"}','ps:"د غږ لپاره سکرین ټک کړئ",pa:"ਆਵਾਜ਼ ਲਈ ਸਕ੍ਰੀਨ ਛੂਹੋ"}')
rep("ps: ['تلخیص الجامع الکامل — پښتو', 'Talkhis Al-Jame Al-Kamil — پښتو']}","ps: ['تلخیص الجامع الکامل — پښتو', 'Talkhis Al-Jame Al-Kamil — پښتو'],pa: ['تلخیص الجامع الکامل — ਪੰਜਾਬੀ', 'Talkhis Al-Jame Al-Kamil — ਪੰਜਾਬੀ']}")
rep(',ps:["سیره","دعاګانې"]}',',ps:["سیره","دعاګانې"],pa:["ਸੀਰਤ","ਦੁਆਵਾਂ"]}')
rep(",ps:'ps'}[ui]||'en-GB'",",ps:'ps',pa:'pa'}[ui]||'en-GB'")
rep("ps:'Pashto'};\nconst UI_LANGS","ps:'Pashto',pa:'Punjabi'};\nconst UI_LANGS")
for nm,val,ends in (('GP',GP,'ps:["اپ نصب کړئ","شتون لري په"]'),('IP',IP,'ps:["کور سکرین ته اضافه کړئ","آیفون"]'),('DP',DP,'ps:["په کمپیوټر نصب کړئ","ډیسټاپ"]')):
    rep(ends,ends+',pa:'+js(val))
mo=re.search(r'ps:\["په کروم یا اېج کې[^\]]*\]',s);assert mo
s=s[:mo.end()]+',pa:'+js(DH)+s[mo.end():]
mo=re.search(r'ps:\["د اپ په توګه یې وکاروئ[^\]]*\]',s);assert mo
s=s[:mo.end()]+',pa:'+js(PM)+s[mo.end():]
rep('ps:["تازه کول شته: نوي کتابونه او ښه والی ترلاسه کولو لپاره بیا بار کړئ","بیا بار کړئ"]','ps:["تازه کول شته: نوي کتابونه او ښه والی ترلاسه کولو لپاره بیا بار کړئ","بیا بار کړئ"],pa:'+js(MM))
rep('h.dir=(LTR()&&ui!==\'fa\'&&ui!==\'ps\')','h.dir=(LTR()&&ui!==\'fa\'&&ui!==\'ps\')')
open('index.html','w',encoding='utf-8').write(s)
a=open('audio-en.js',encoding='utf-8').read()
mk=a.index('    ps: {hd:');e=a.index('}',mk)
a=a[:e+1]+',\n    pa: {%s}'%', '.join('%s: %s'%(x,json.dumps(y,ensure_ascii=False)) for x,y in AL.items())+a[e+1:]
open('audio-en.js','w',encoding='utf-8').write(a)
t=open('tools/mkmeta.js',encoding='utf-8').read()
old="ps:['تلخیص الجامع الکامل — پښتو','Talkhis Al-Jame Al-Kamil — پښتو']"
if old in t:
    t=t.replace(old,old+",pa:['تلخیص الجامع الکامل — ਪੰਜਾਬੀ','Talkhis Al-Jame Al-Kamil — ਪੰਜਾਬੀ']");open('tools/mkmeta.js','w',encoding='utf-8').write(t)
else: print('mkmeta: ps entry not found')
dd=open('data/d1.js',encoding='utf-8').read()
if '"uz","ps"],"mkrow"' in dd:
    dd=dd.replace('"uz","ps"],"mkrow"','"uz","ps","pa"],"mkrow"',1);open('data/d1.js','w',encoding='utf-8').write(dd)
else: print('d1 list not found')
print('wired4',len(s)-n0)
