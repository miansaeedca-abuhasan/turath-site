#!/usr/bin/env python3
"""Kitab az-Zuhd wa ar-Raqa'iq (Imam Abdullah ibn al-Mubarak), Urdu translation (owner's corrected JSON, 02-12-2026) -> coll book `zuhdmubarakur`.
Source: list of {page, content}, one JSON entry per printed page (page = printed = PDF page). Publisher Ansar as-Sunnah Publications (Islami Academy, Lahore),
translation Prof. Abu Hamza Saeed Mujtaba as-Saeedi, takhrij Naseer Ahmad Kashif, taqriz Abdullah Nasir Rahmani.
usage: python3 tools/addbook/zuhdmubarak/build.py <json>   then: tools/takhrij_short.py zuhdmubarakur ; tools/order_tail.py ; tools/rehash.py ; bump sw.js
ids = running 1..N, registry `an` = printed numbers (sequential)."""
import json,re,sys,os,hashlib
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(here,'..','muwatta'))
os.chdir(os.path.join(here,'..','..','..'))
import common
common.seg_fix=lambda t:t.replace('؁','').replace('ـ','')      # dagger alif stays (owner ruling 21-11-2026)
from common import urx,final_clean,ar_clean,verse_line
KEY='zuhdmubarakur'
P=json.load(open(sys.argv[1],encoding='utf-8'))
# corrections from the page-by-page comparison with the printed PDF (02-12-2026): (page, old, new, which occurrence: 0 first / -1 last)
PRINT_FIX=[(99,'﴿وَسِيمَاهُمْ','﴿سِيمَاهُمْ',0),(148,'ہاں اور کی ہے','ہاں کی ہے',0),(223,'حلیۃ الأولیاء: +366/5','حلیۃ الأولیاء: 366/5',0),
 (290,'فَكَلَّمَنَا أَبُو الْأَشْعَرِيُّ','فَكَلَّمَنَا أَبُو مُوسَى الْأَشْعَرِيُّ',0),(310,'حضور محمد صلی اللہ علیہ وسلم سے اور حضرت','حضرت محمد صلی اللہ علیہ وسلم سے اور حضرت',0),
 (342,'تیراندازی کے دران','تیراندازی کے دوران',0),(384,'رضی اللہ عنہ بیان: مسند احمد: 231/2','رضی اللہ عنہ: مسند احمد: 231/2',0),
 (390,'مِنْ أَنْ يَحْسِبَ مَالًا','مِنْ أَنْ يَكْسِبَ مَالًا',0),(405,'کتابوں کی تلاوت کرتے ہی تھے۔','کتابوں کی تلاوت کرتے تھے۔',-1),(458,'رقم: 838 میں','رقم: 833 میں',0),
 (460,'هُوَ الْعَذَابُ الْأَلِيمُ﴾ (الحجر: 49، 50) میں','هُوَ الْعَذَابُ (الحجر: 49، 50) میں',0),(500,'دو قد بچے','دو قدمچے',0),(607,'عقبہ بن حکیم کو سنا','عتبہ بن حکیم کو سنا',0),
 (615,'نے اس اپنے قریب','نے اپنے قریب',0),(627,'عبداللہ بن عمرو العاص','عبداللہ بن عمرو بن العاص',0)]
for pg,old,new,occ in PRINT_FIX:
    c=[p for p in P if p['page']==pg][0]['content']; n=c.count(old); assert n>=1,(pg,old)
    i=c.find(old) if occ==0 else c.rfind(old)
    [p for p in P if p['page']==pg][0]['content']=c[:i]+new+c[i+len(old):]
TERM='.۔؟!”"»’)]'
RH=re.compile(r'^\.*\[(\d{1,4})\]\s*\.*\s*(.*)$',re.S)
RT=re.compile(r'^تحق[یي]ق\s*و\s*تخر[یي]ج\s*[:：]?\s*(.*)$',re.S)
RR=re.compile(r'^ترجم[ةۃ]\s*الح[دد][یي]ث\s*[:：]?\s*(.*)$',re.S)
RAB=re.compile(r'^بَاب[ٌُِ]')
RB=re.compile(r'^باب\s*[:：]\s*(.*)$')
def kind(l):
    if RH.match(l):return 'H'
    if RT.match(l):return 'T'
    if RR.match(l):return 'R'
    if RAB.match(l):return 'AB'
    if RB.match(l):return 'B'
    return 'x'
# 1. lines of printed pages 29..658 with page tags; a page that ends mid-sentence continues on the next page
L=[]
for p in P:
    if not 29<=p['page']<=658:continue
    for l in p['content'].split('\n'):
        l=l.strip()
        if not l or re.match(r'^الجزء\s',l) and len(l)<20:continue
        L.append([p['page'],l,False])
M=[];merged=0
for i,(pg,l,_) in enumerate(L):
    if M and pg!=M[-1][0] and kind(l)=='x' and M[-1][3]!='page_end_ok':
        pk=kind(M[-1][1]);prev=M[-1][1]
        if pk not in('AB','B') and prev[-1] not in TERM:
            M[-1][1]=prev+' '+l;M[-1][0]=pg;merged+=1;continue
    M.append([pg,l,False,''])
# 2. state machine
secs=[];H=[];cur=None;pending=None;opening=[];state='pre'
for pg,l,_,_ in M:
    k=kind(l)
    if k=='AB':
        pending={'ar':l};continue
    if k=='B':
        pending=pending or {'ar':''};pending['ur']=RB.match(l).group(1).strip();secs.append((len(H)+1,pending));pending=None;continue
    if k=='H':
        m=RH.match(l);cur={'n':int(m.group(1)),'ar':m.group(2).strip(),'tk':'','tr':[],'pg':pg};H.append(cur);state='ar';continue
    if cur is None:opening.append(l);continue
    if k=='T':cur['tk']=RT.match(l).group(1).strip();state='tk';continue
    if k=='R':
        r=RR.match(l).group(1).strip();state='tr'
        if r:cur['tr'].append(r)
        continue
    if state=='ar':cur['ar']+=' '+l
    elif state=='tk':cur['tk']+=' '+l
    else:cur['tr'].append(l)
assert pending is None
assert [h['n'] for h in H]==list(range(1,len(H)+1)),'numbering'
# source-layout repairs (checked on the JSON pages 187-188 and 450-451)
byn={h['n']:h for h in H}
t355,t356=byn[355]['tr'],byn[356]['tr']
a,b=t356[0].split(' ایک آدمی کا بیان ہے کہ میں نے عبد اللہ بن عباس',1)
byn[354]['tr']=t355; byn[355]['tr']=[a.strip()]; byn[356]['tr']=['ایک آدمی کا بیان ہے کہ میں نے عبد اللہ بن عباس'+b]
tk,tr=byn[833]['tk'].split(' حبیب بن عبید کا بیان',1)
byn[833]['tk']=tk.strip(); byn[833]['tr']=['حبیب بن عبید کا بیان'+tr]
bad=[h['n'] for h in H if not h['ar'] or not h['tr']];print('hadith',len(H),'sections',len(secs),'no-ar/no-tr',bad,'tk missing',[h['n'] for h in H if not h['tk']][:20],'page merges',merged)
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
AH=[('صلی اللہ علیہ وسلم','صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ'),('صلى الله عليه وسلم','صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ'),('رضی اللہ عنہما','رَضِيَ اللَّهُ عَنْهُمَا'),('رضی اللہ عنہم','رَضِيَ اللَّهُ عَنْهُمْ'),('رضی اللہ عنہا','رَضِيَ اللَّهُ عَنْهَا'),('رضی اللہ عنہ','رَضِيَ اللَّهُ عَنْهُ'),('رحمہ اللہ','رَحِمَهُ اللَّهُ'),('علیہ السلام','عَلَيْهِ السَّلَامُ')]
cnt={'ar_honorific':0}
def AR(t):
    t=ar_clean(t)
    for a,b in AH: cnt['ar_honorific']+=t.count(a); t=t.replace(a,b)
    t=t.replace('۔','.'); t=re.sub(r'\s+([\.،:؟])',r'\1',t); t=re.sub(r'\s+',' ',t).strip()
    if t and not re.search(r'[\.:؟»\)\]]$',t): t+='.'
    return t
ar=[];ur=[];AN={}
for i,h in enumerate(H,1):
    tr='\n'.join(U(x).strip() for x in h['tr'] if x.strip())
    k=final_clean(h['tk'].replace('\n',' '))
    ex={'k':'(1) '+k} if k else {}
    ur.append([i,tr+(' (1)' if k else ''),'',ex] if ex else [i,tr])
    ar.append([i,AR(h['ar'])])
    if h['n']!=i:AN[str(i)]=str(h['n'])
SEC=[];HEADS=[]
for j,(start,s) in enumerate(secs):
    end=(secs[j+1][0]-1) if j+1<len(secs) else len(H)
    ar_t=re.sub(r'\s+',' ',s['ar']).strip();SEC.append([j+1,s['ur'],start,end,ar_t])
assert SEC[0][2]==1
# intro: publisher's note, taqriz, preface (pages 7-28) + the opening isnad of the book
def para(t):return [U(x.strip()) for x in t.split('\n') if x.strip()]
def pages(a,b):return '\n'.join(p['content'] for p in P if a<=p['page']<=b)
def joinp(a,b):   # pages a..b, a page break inside a sentence is joined
    out=[]
    for p in P:
        if not a<=p['page']<=b:continue
        for l in p['content'].split('\n'):
            l=l.strip()
            if not l:continue
            out.append(l)
    res=[]
    for l in out:
        if res and res[-1][-1] not in TERM+':' and not re.match(r'^[؀-ۿ]{1,25}[:：]$',l) and len(res[-1])>110 and kind(l)=='x' and l[0] not in '"“(' :
            res[-1]+=' '+l
        else:res.append(l)
    return res
def strip_bism(L):return [x for x in L if x.strip()!='بسم اللہ الرحمن الرحیم']
ne=joinp(7,8);tq=joinp(9,10);pl=joinp(11,28)
HDRS={'عرض ناشر','تقریظ','پیش لفظ'}
INTRO=[['عرض ناشر',[U(x) for x in ne if x!='عرض ناشر']],['تقریظ',[U(x) for x in tq if x!='تقریظ']],['پیش لفظ اور سوانح امام عبد اللہ بن مبارک',[U(x) for x in pl if x!='پیش لفظ']]]
INTRO.append(['کتاب کی ابتدائی سند (عربی)',[AR(' '.join(opening))]])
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
entry={"key":KEY,"ar":"الزهد والرقائق لابن المبارك (الترجمة الأردية)","ur":"کتاب الزہد والرقائق (امام عبد اللہ بن مبارک) اردو ترجمہ و تخریج","en":"Az-Zuhd war-Raqa'iq (Ibn al-Mubarak), Urdu translation and takhrij","langs":["ar","ur"],
 "sections":SEC,"count":len(H),"intro":INTRO,"an":AN,
 "sub":{"ur":"ترجمہ: پروفیسر ابو حمزہ سعید مجتبیٰ السعیدی، تحقیق و تخریج: نصیر احمد کاشف","ar":"ترجمة: الشيخ أبو حمزة سعيد مجتبى السعيدي، تحقيق وتخريج: نصير أحمد كاشف","en":"Translation by Prof. Abu Hamza Saeed Mujtaba as-Saeedi, takhrij by Naseer Ahmad Kashif"},
 "author":["ibnmubarak","عبد الله بن المبارك","امام عبد اللہ بن المبارک","Abdullah ibn al-Mubarak",181],
 "trn":{"ur":"پروفیسر ابو حمزہ سعید مجتبیٰ السعیدی","en":"Prof. Abu Hamza Saeed Mujtaba as-Saeedi"},
 "pub":{"ur":"انصار السنہ پبلیکیشنز، لاہور","ar":"أنصار السنة للنشر، لاهور","en":"Ansar as-Sunnah Publications, Lahore"},"showpub":True,
 "files":{"ar":[[a,b,n] for a,b,n,_,_ in FA],"ur":[[a,b,n] for a,b,n,_,_ in FU]}}
A=[e for e in A if e['key']!=KEY]; A.append(entry)
open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8')); o['groups']=[g for g in o['groups'] if g['id']!='c_'+KEY]
F=FA+FU
o['groups'].append({"id":"c_"+KEY,"k":"books","n":{"ur":entry['ur'],"en":entry['en'],"ar":entry['ar']},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in F],"b":sum(x[3] for x in F)})
open('offline.json','w',encoding='utf-8').write(jd(o))
print('rows',len(H),'ar files',len(FA),'ur files',len(FU),cnt,'sections',len(SEC),'intro paras',[len(x[1]) for x in INTRO])
