#!/usr/bin/env python3
"""Musnad Abu Hurayra (Urdu) `musnadabuhurairaur` — owner's clean JSON `Musnad-Abu-Huraira.json` (15-12-2026; Ibrahim b. Harb al-Askari al-Simsar; tr. Amanullah Asim; Ansar as-Sunnah Publications).
100 hadith (one per bab), ids 1..100, registry `an` = printed numbers where they differ (file slips: id 21 printed «121», id 64 printed «64» twice -> 63).
Sharh -> `e` tab; the page-foot notes of the sharh have NO marks in the file -> appended as plain lines under «حواشی:».  usage: python3 tools/addbook/musnadabuhuraira/build.py <json>
Then: python3 tools/takhrij_short.py musnadabuhurairaur ; python3 tools/order_tail.py ; python3 tools/rehash.py ; bump sw.js"""
import json,re,sys,os,hashlib
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(here,'..','muwatta'))
os.chdir(os.path.join(here,'..','..','..'))
import common
common.seg_fix=lambda t:t.replace('؁','').replace('ـ','')
from common import urx,final_clean,ar_clean,verse_line
KEY='musnadabuhurairaur'
d=json.load(open(sys.argv[1],encoding='utf-8'))
B=d['abwab'];H=[h for b in B for h in b['ahadith']]
assert len(H)==100==len(B)
D2A=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
def quotes(t):
    o=[]
    for i,ch in enumerate(t):
        if ch not in '”“"': o.append(ch);continue
        prev=t[i-1] if i else ' ';nxt=t[i+1] if i+1<len(t) else ' '
        o.append('’’' if (prev in ' \n(:،[' or i==0) and nxt not in ' \n' else '‘‘')
    return ''.join(o)
VR=re.compile(r'\s*﴿\s*([^﴾]*?)\s*﴾\s*[\(\[]([^()\[\]]{2,40})[\)\]]\s*(?:[”“"]([^”“"]*)[”“"])?',re.S)
def verses(t):
    def f(m):
        v,ref,tr=m.group(1),m.group(2),m.group(3)
        line=verse_line('﴿ '+v+' ﴾ ('+ref+')') or m.group(0)
        out='\n'+line+'\n'
        if tr is not None: out+='’’'+tr.strip()+'‘‘\n'
        return out
    return VR.sub(f,t)
def U(t): return urx(quotes(verses(t.replace('\r',''))))
AH=[('صلی اللہ علیہ وسلم','صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ'),('صلى الله عليه وسلم','صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ'),('رضی اللہ عنہما','رَضِيَ اللَّهُ عَنْهُمَا'),('رضی اللہ عنہم','رَضِيَ اللَّهُ عَنْهُمْ'),('رضی اللہ عنہا','رَضِيَ اللَّهُ عَنْهَا'),('رضی اللہ عنہ','رَضِيَ اللَّهُ عَنْهُ'),('رحمہ اللہ','رَحِمَهُ اللَّهُ'),
    ('رضي الله عنهما','رَضِيَ اللَّهُ عَنْهُمَا'),('رضي الله عنهم','رَضِيَ اللَّهُ عَنْهُمْ'),('رضي الله عنها','رَضِيَ اللَّهُ عَنْهَا'),('رضي الله عنه','رَضِيَ اللَّهُ عَنْهُ'),('رحمه الله','رَحِمَهُ اللَّهُ')]
def AR(t):
    t=ar_clean(t).strip()
    t=re.sub(r'^[\.\s…]+','',t)
    for a,b in AH: t=t.replace(a,b)
    t=t.replace('۔','.')
    t=re.sub(r'\s+([\.،:؟])',r'\1',t); t=re.sub(r'\s+',' ',t).strip()
    if t and not re.search(r'[\.:؟»\)\]]$',t): t+='.'
    return t
def paras(t): return [p.strip() for p in U(t).replace('\r','').split('\n\n') if p.strip()]
def prep(t):
    t=t.translate(D2A)
    t=t.replace('داؤد','داود').replace('ماجة','ماجه').replace('ماجہ','ماجه')
    t=re.sub(r'\s-\s(?=(?:صحيح|سنن|مصنف|مسند|مستدرك|موطأ|الأدب|الدعاء))','، ',t)
    t=re.sub(r'(صحيح مسلم(?:(?!صحيح|سنن|مسند|مصنف).){0,250}?(?:حديث:\s*|،\s*))(\d+)\s*-\s*\((\d+)\)',r'\1\3/\2',t)   # Muslim: Fuad number / other number
    t=re.sub(r'(باب[^،]*?)،\s*(\d+/\d+)(?=،|$|\s-)',r'\1، حديث: \2',t)
    t=re.sub(r'(\d+)\s*تا\s*(\d+)',r'\1-\2',t)
    t=re.sub(r':\s*\d+/\d+،\s*حديث:\s*(\d+)',r': \1',t)   # volume/page + hadith number -> hadith number
    return t
ar=[];ur=[];AN={}
for n,h in enumerate(H,1):
    pr=h['number'].translate(D2A).strip()
    if n==21: pr='21'
    if n==64: pr='63'
    if pr!=str(n): AN[str(n)]=pr
    tk=final_clean(h['takhreej'].replace('\n',' ')).strip()
    if h['hukm'].strip(): tk=(h['hukm'].strip()+': '+tk) if tk else h['hukm'].strip()
    tk=prep(tk)
    ex={}
    if tk: ex['k']='(1) '+tk
    sh=[]
    if h['sharh'].strip(): sh=paras(h['sharh'])
    elif h['fawaid'].strip(): sh=paras(h['fawaid'])
    fn=[final_clean(f['text'].replace('\n',' ')) for f in h.get('footnotes',[])]
    if fn: sh+=['حواشی:']+fn
    if sh: ex['e']='\n'.join(sh)
    ur.append([n,U(h['urdu']).strip()+(' (1)' if tk else ''),'',ex] if ex else [n,U(h['urdu']).strip()])
    ar.append([n,AR(h['arabic'])])
SEC=[[i,urx(b['bab']),i,i,''] for i,b in enumerate(B,1)]
INTRO=[]
for fm in d['front_matter']:
    L=paras(fm['text'])
    fn=[final_clean(f['text'].replace('\n',' ')) for f in fm.get('footnotes',[])]
    if fn: L+=['حواشی:']+fn
    INTRO.append([urx(fm['title']),L])
INTRO.append(['سندِ مخطوطہ',[AR(p) for p in d['intro']['text'].split('\n\n') if p.strip()]])
src=[str(s['number']).translate(D2A)+'- '+final_clean(s['text'].replace('\n',' ')) for s in d['sources']]
INTRO.append(['مصادر و مراجع',src])
def jd(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
for f in os.listdir('coll'):
    if f.startswith(KEY+'_'): os.remove('coll/'+f)
def write(l,rows):
    files=[];cur=[];size=0
    def fl():
        nonlocal cur,size
        if not cur: return
        body='COLLDATA("%s","%s",%s)'%(KEY,l,jd(cur)); h=hashlib.md5(body.encode()).hexdigest()[:6]; nm=f'{KEY}_{l}_{len(files)+1}_{h}.js'
        open('coll/'+nm,'w',encoding='utf-8').write(body); files.append([cur[0][0],cur[-1][0],nm,len(body.encode()),hashlib.md5(body.encode()).hexdigest()[:10]]); cur=[];size=0
    for r in rows:
        cur.append(r); size+=len(jd(r))
        if size>150000: fl()
    fl(); return files
FA=write('ar',ar);FU=write('ur',ur)
s=open('coll/index.js',encoding='utf-8').read(); A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
entry={"key":KEY,"ar":"مسند أبي هريرة (الترجمة الأردية)","ur":"مسند ابو ہریرہ رضی اللہ عنہ (اردو ترجمہ و تخریج)","en":"Musnad Abu Hurayra (Urdu translation and takhrij)","langs":["ar","ur"],
 "sections":SEC,"count":len(H),"intro":INTRO,"an":AN,
 "sub":{"ur":"ترجمہ: امان اللہ عاصم","ar":"ترجمة: أمان الله عاصم","en":"Translated by Amanullah Asim"},
 "author":["ibrahimharb","إبراهيم بن حرب العسكري السمسار","امام ابراہیم بن حرب عسکری سمسار","Ibrahim b. Harb al-Askari al-Simsar",0],
 "trn":{"ur":"امان اللہ عاصم","en":"Amanullah Asim"},
 "pub":{"ur":"انصار السنہ پبلیکیشنز، لاہور","ar":"أنصار السنة للنشر، لاهور","en":"Ansar as-Sunnah Publications, Lahore"},"showpub":True,
 "files":{"ar":[[a,b,n] for a,b,n,_,_ in FA],"ur":[[a,b,n] for a,b,n,_,_ in FU]}}
A=[e for e in A if e['key']!=KEY]
A.append(entry)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8')); o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
F=FA+FU
o['groups'].append({"id":"c_"+KEY,"k":"books","n":{"ur":entry['ur'],"en":entry['en'],"ar":entry['ar']},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in F],"b":sum(x[3] for x in F)})
open('offline.json','w',encoding='utf-8').write(jd(o))
print('hadith',len(H),'an',AN,'with e',sum(1 for r in ur if len(r)>3 and 'e' in r[3]))
