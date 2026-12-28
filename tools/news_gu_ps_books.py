#!/usr/bin/env python3
"""27-12-2026: news cards «نئی کتب: گجراتی ترجمہ» / «پشتو ترجمہ» for Bukhari, Muslim, Shamail, Abu Dawud, Tirmidhi (gu / ps layers). Cards 20261227zj (gu), 20261227zk (ps). Idempotent."""
import json,re
src=open('tools/news_unify.py',encoding='utf8').read();src=src[:src.index("nj=json.load(open('news.json'")]
g={'__file__':'tools/news_unify.py'};exec(src,g)
name,author,CNT,AU,LG=g['name'],g['author'],g['CNT'],g['AU'],g['LG']
import sys;sys.path.insert(0,'tools/addbook/newlang');import bn_merge as _m
def cnt(k,lg):   # 28-12-2026: a hadith row counts when it has any text (rows that are only a '§' line are real hadith too)
    return sum(1 for a,b,f in g['REG'][k]['files'].get(lg,[]) for r in _m.load('coll/'+f) if (r[1] or '').strip())
BOOKS=['bukhari','muslim','shamail','abudawud','tirmidhi','nasai','ibnmajah','muwattaansar','darimi','sh9771','hakim']
BL={'hi':['darimi','sh9771','hakim'],'rur':['darimi','sh9771','hakim']}
NM={'hi':('ہندی','هندية','Hindi','হিন্দি','हिन्दी','હિન્દી','hindi','हिन्दी'),'rur':('رومن اردو','أردو بالحروف اللاتينية','Roman Urdu','রোমান উর্দু','रोमन उर्दू','રોમન ઉર્દૂ','ourdou romanisé','Roman Urdu'),'gu':('گجراتی','غوجاراتية','Gujarati','গুজরাটি','गुजराती','ગુજરાતી','gujarati','ગુજરાતી'),'ps':('پشتو','بشتوية','Pashto','পশতু','पश्तो','પશ્તો','pachto','پښتو')}
OLD={'ur':'آذربائیجانی','ar':'أذربيجانية','en':'Azerbaijani','bn':'আজারবাইজানি','hi':'अज़रबैजानी','gu':'અઝરબૈજાની','fr':'azerbaïdjanaise','*':'Azərbaycanca'}
n=json.loads(open('news.json',encoding='utf8').read());base=[c for c in n if c['id']=='20261227z'][0]

# 28-12-2026 owner: every language shows names in its OWN script (no English in ne/ta/ru/fa/ps/bn/hi/gu lines)
KEYS=['bukhari','muslim','shamail','abudawud','tirmidhi','nasai','ibnmajah','muwattaansar','darimi','sh9771','hakim']
AK=['bukhari','muslim','tirmidhi','abudawud','nasai','ibnmajah','malik','darimi','daraqutni','hakim']
def _a(t): return t.split('|')
BN={'ne':_a('सहीह बुखारी|सहीह मुस्लिम (टर्की संस्करण)|शमाइल तिर्मिजी|सुनन अबू दाऊद|जामे तिर्मिजी|सुनन नसाई|सुनन इब्ने माजा|मुवत्ता इमाम मालिक|सुनन दारिमी|सुनन दारकुत्नी|मुस्तदरक हाकिम'),
'ta':_a('ஸஹீஹ் புகாரி|ஸஹீஹ் முஸ்லிம் (துருக்கிய பதிப்பு)|ஷமாயில் திர்மிதி|சுனன் அபூ தாவூத்|ஜாமிஉத் திர்மிதி|சுனன் நஸாயீ|சுனன் இப்னு மாஜா|முவத்தா இமாம் மாலிக்|சுனன் தாரிமி|சுனன் தாரகுத்னீ|முஸ்தத்ரக் ஹாகிம்'),
'ru':_a('Сахих аль-Бухари|Сахих Муслим (турецкое издание)|Шамаиль ат-Тирмизи|Сунан Абу Дауд|Джами ат-Тирмизи|Сунан ан-Насаи|Сунан Ибн Маджа|Муватта имама Малика|Сунан ад-Дарими|Сунан ад-Даракутни|Аль-Мустадрак аль-Хакима'),
'fa':_a('صحیح بخاری|صحیح مسلم (نسخه ترکی)|شمائل ترمذی|سنن ابوداود|جامع ترمذی|سنن نسائی|سنن ابن ماجه|موطأ امام مالک|سنن دارمی|سنن دارقطنی|مستدرک حاکم'),
'ps':_a('صحیح بخاري|صحیح مسلم (ترکي نسخه)|شمائل ترمذي|سنن ابو داود|جامع ترمذي|سنن نسايي|سنن ابن ماجه|موطا امام مالک|سنن دارمي|سنن دارقطني|مستدرک حاکم')}
AN={'ne':_a('इमाम बुखारी|इमाम मुस्लिम|इमाम तिर्मिजी|इमाम अबू दाऊद|इमाम नसाई|इमाम इब्ने माजा|इमाम मालिक|इमाम दारिमी|इमाम दारकुत्नी|इमाम हाकिम'),
'ta':_a('இமாம் புகாரி|இமாம் முஸ்லிம்|இமாம் திர்மிதி|இமாம் அபூ தாவூத்|இமாம் நஸாயீ|இமாம் இப்னு மாஜா|இமாம் மாலிக்|இமாம் தாரிமி|இமாம் தாரகுத்னீ|இமாம் ஹாகிம்'),
'ru':_a('Имам аль-Бухари|Имам Муслим|Имам ат-Тирмизи|Имам Абу Дауд|Имам ан-Насаи|Имам Ибн Маджа|Имам Малик|Имам ад-Дарими|Имам ад-Даракутни|Имам аль-Хаким'),
'fa':_a('امام بخاری|امام مسلم|امام ترمذی|امام ابوداود|امام نسائی|امام ابن ماجه|امام مالک|امام دارمی|امام دارقطنی|امام حاکم'),
'ps':_a('امام بخاري|امام مسلم|امام ترمذي|امام ابو داود|امام نسايي|امام ابن ماجه|امام مالک|امام دارمي|امام دارقطني|امام حاکم')}
CW={'ne':('हदीस','लेखक'),'ta':('ஹதீஸ்கள்','ஆசிரியர்'),'ru':('хадисов','Автор'),'fa':('حدیث','نویسنده'),'ps':('حدیثونه','لیکوال')}
LNM={'ne':{'gu':'गुजराती','ps':'पश्तो','hi':'हिन्दी','rur':'रोमन उर्दू'},'ta':{'gu':'குஜராத்தி','ps':'பஷ்தோ','hi':'இந்தி','rur':'ரோமன் உருது'},
'ru':{'gu':'гуджарати','ps':'пушту','hi':'хинди','rur':'романизированный урду'},'fa':{'gu':'گجراتی','ps':'پشتو','hi':'هندی','rur':'اردوی رومی'},'ps':{'gu':'ګجراتي','ps':'پښتو','hi':'هندي','rur':'رومن اردو'}}
SPEC={'bn':{'hakim':('মুস্তাদরাক হাকিম','ইমাম হাকিম'),'darimi':('সুনান আদ-দারিমী','ইমাম দারিমী'),'sh9771':('সুনান আদ-দারাকুতনী','ইমাম দারাকুতনী')},
'hi':{'darimi':('सुनन दारिमी','इमाम दारिमी'),'hakim':('मुस्तदरक हाकिम','इमाम हाकिम')},'gu':{'darimi':('સુનન દારિમી','ઇમામ દારિમી'),'hakim':('મુસ્તદરક હાકિમ','ઇમામ હાકિમ')}}
def nativize(c,lg,BK):
    for u in list(c['i']):
        if u in BN:
            ln=[]
            for k in BK:
                nu='{:,}'.format(cnt(k,lg));ak={'shamail':'tirmidhi','muwattaansar':'malik','sh9771':'daraqutni'}.get(k,k)
                ln.append('%s (%s %s)\n{%s: %s}'%(BN[u][KEYS.index(k)],nu,CW[u][0],CW[u][1],AN[u][AK.index(ak)]))
            c['i'][u]=ln
        elif u in SPEC:
            for j,k in enumerate(BK):
                if k in SPEC[u]:
                    t=c['i'][u][j].split('\n');t[0]=SPEC[u][k][0]+t[0][t[0].rindex(' ('):];t[1]=t[1][:t[1].index(': ')+2]+SPEC[u][k][1]+'}';c['i'][u][j]='\n'.join(t)
def mk(cid,lg):
    c=json.loads(json.dumps(base));c['id']=cid;nm=dict(zip(['ur','ar','en','bn','hi','gu','fr'],NM[lg][:7]))
    for u,v in c['t'].items():
        o=OLD.get(u,OLD['*']);assert o in v;c['t'][u]=v.replace(o,LNM[u][lg] if u in LNM else nm.get(u,NM[lg][7]))
    c['i']={};BK=BL.get(lg,BOOKS);c['l']=['#/s/'+k for k in BK]
    for u in base['i']:
        L=u if u in LG else None;lines=[]
        for k in BK:
            r=g['REG'][k];nu=cnt(k,lg);ns='{:,}'.format(nu);LL=L or 'en'
            line=name(r,LL)+' (%s %s)'%(ns,CNT[LL]);a=author(k,r,LL)
            if a: line+='\n{%s: %s}'%(AU[LL],a)
            lines.append(line)
        FIXN={'hi':('सुनन अद-दारक़ुत्नी','इमाम दारक़ुत्नी'),'gu':('સુનન અદ-દારકુત્ની','ઇમામ દારકુત્ની')}
        if u in FIXN and 'sh9771' in BK:
            j=BK.index('sh9771');t=lines[j].split('\n');t[0]=t[0].replace('Sunan ad-Daraqutni',FIXN[u][0]);t[1]=t[1].replace('Ad-Daraqutni',FIXN[u][1]);lines[j]='\n'.join(t)
        c['i'][u]=lines
    nativize(c,lg,BK)
    return c
n=[c for c in n if c['id'] not in('20261227zj','20261227zk','20261227zl','20261227zm')];ids={c['id'] for c in n}
new=[mk(i,l) for i,l in (('20261227zm','rur'),('20261227zl','hi'),('20261227zk','ps'),('20261227zj','gu')) if i not in ids]
n=new+n;open('news.json','w',encoding='utf-8').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
h=[l for l in open('index.html',encoding='utf-8').read().split('\n') if not re.match(r'\s*\{"id":"20261227z[jklm]"',l)]
j=[k for k,l in enumerate(h) if l.lstrip().startswith('{"id":"20261227zi"')][0];pre=h[j][:len(h[j])-len(h[j].lstrip())]
h[j:j]=[pre+json.dumps(c,ensure_ascii=False,separators=(',',':'))+',' for c in new]
open('index.html','w',encoding='utf-8').write('\n'.join(h));print('cards',len(new))
