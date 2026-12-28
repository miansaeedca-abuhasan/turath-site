#!/usr/bin/env python3
"""28-12-2026: (1) 6 new Talkhis language cards 20261227zn..zs (ce ko mr te th vi) cloned from card zi; (2) every Talkhis-language card (za..zs) gets the language NAME in each UI language's own script (owner: no foreign script / English inside a language). Idempotent."""
import json,re
UI=['ur','ar','en','bn','hi','gu','fr','ne','rur','ta','id','tr','de','bs','es','pt','ru','fa','sw','ms','uz','ps']
C9=['fil','it','ja','jv','tg','tt','tk','ug','wo'];C6=['ce','ko','mr','te','th','vi']
ID={'fil':'za','it':'zb','ja':'zc','jv':'zd','tg':'ze','tt':'zf','tk':'zg','ug':'zh','wo':'zi','ce':'zn','ko':'zo','mr':'zp','te':'zq','th':'zr','vi':'zs'}
def S(t): return t.split('|')
# names per UI language, order = C9 + C6
NAMES={
'ur':S('فلپینو|اطالوی|جاپانی|جاوی|تاجک|تاتار|ترکمان|اویغور|ولوف|چیچن|کوریائی|مراٹھی|تیلگو|تھائی|ویتنامی'),
'ar':S('الفلبينية|الإيطالية|اليابانية|الجاوية|الطاجيكية|التترية|التركمانية|الأويغورية|الولوف|الشيشانية|الكورية|الماراثية|التيلوغوية|التايلاندية|الفيتنامية'),
'en':S('Filipino|Italian|Japanese|Javanese|Tajik|Tatar|Turkmen|Uyghur|Wolof|Chechen|Korean|Marathi|Telugu|Thai|Vietnamese'),
'bn':S('ফিলিপিনো|ইতালীয়|জাপানি|জাভানিজ|তাজিক|তাতার|তুর্কমেন|উইঘুর|ওলোফ|চেচেন|কোরিয়ান|মারাঠি|তেলুগু|থাই|ভিয়েতনামি'),
'hi':S('फ़िलिपीनो|इतालवी|जापानी|जावानी|ताजिक|तातार|तुर्कमेन|उइगुर|वोलोफ़|चेचन|कोरियाई|मराठी|तेलुगु|थाई|वियतनामी'),
'gu':S('ફિલિપિનો|ઇટાલિયન|જાપાનીઝ|જાવાનીઝ|તાજિક|તતાર|તુર્કમેન|ઉઇગુર|વોલોફ|ચેચન|કોરિયન|મરાઠી|તેલુગુ|થાઈ|વિયેતનામી'),
'fr':S('philippine|italienne|japonaise|javanaise|tadjike|tatare|turkmène|ouïghoure|wolof|tchétchène|coréenne|marathi|télougou|thaïe|vietnamienne'),
'ne':S('फिलिपिनो|इटालियन|जापानी|जाभानिज|ताजिक|तातार|तुर्कमेन|उइघुर|वोलोफ|चेचेन|कोरियाली|मराठी|तेलुगु|थाई|भियतनामी'),
'rur':S('Filipino|Italian|Japani|Javanese|Tajik|Tatar|Turkmen|Uyghur|Wolof|Chechen|Korean|Marathi|Telugu|Thai|Vietnamese'),
'ta':S('பிலிப்பைன்ஸ்|இத்தாலிய|ஜப்பானிய|ஜாவானீஸ்|தாஜிக்|டாடர்|துர்க்மென்|உய்குர்|வோலோஃப்|செச்சென்|கொரிய|மராத்தி|தெலுங்கு|தாய்|வியட்நாமிய'),
'id':S('Filipina|Italia|Jepang|Jawa|Tajik|Tatar|Turkmen|Uighur|Wolof|Chechnya|Korea|Marathi|Telugu|Thailand|Vietnam'),
'tr':S('Filipince|İtalyanca|Japonca|Cava dili|Tacikçe|Tatarca|Türkmence|Uygurca|Volofça|Çeçence|Korece|Marathice|Teluguca|Tayca|Vietnamca'),
'de':S('Filipino|Italienisch|Japanisch|Javanisch|Tadschikisch|Tatarisch|Turkmenisch|Uigurisch|Wolof|Tschetschenisch|Koreanisch|Marathi|Telugu|Thailändisch|Vietnamesisch'),
'bs':S('filipinski|italijanski|japanski|javanski|tadžički|tatarski|turkmenski|ujgurski|volof|čečenski|korejski|marathi|telugu|tajlandski|vijetnamski'),
'es':S('filipino|italiano|japonés|javanés|tayiko|tártaro|turcomano|uigur|wolof|chechenio|coreano|maratí|telugu|tailandés|vietnamita'),
'pt':S('filipino|italiano|japonês|javanês|tadjique|tártaro|turcomeno|uigur|uólofe|tchetcheno|coreano|marata|telugu|tailandês|vietnamita'),
'ru':S('филиппинский|итальянский|японский|яванский|таджикский|татарский|туркменский|уйгурский|волоф|чеченский|корейский|маратхи|телугу|тайский|вьетнамский'),
'fa':S('فیلیپینی|ایتالیایی|ژاپنی|جاوه‌ای|تاجیکی|تاتاری|ترکمنی|اویغوری|ولوف|چچنی|کره‌ای|مراتی|تلوگو|تایلندی|ویتنامی'),
'sw':S('Kifilipino|Kiitaliano|Kijapani|Kijava|Kitajiki|Kitatari|Kiturukimeni|Kiuyghur|Kiwolof|Kichechen|Kikorea|Kimarathi|Kitelugu|Kithai|Kivietinamu'),
'ms':S('Filipina|Itali|Jepun|Jawa|Tajik|Tatar|Turkmen|Uyghur|Wolof|Chechen|Korea|Marathi|Telugu|Thai|Vietnam'),
'uz':S('filippincha|italyancha|yaponcha|yavancha|tojikcha|tatarcha|turkmancha|uyg‘urcha|volofcha|chechencha|koreyscha|marathicha|telugucha|tailandcha|vyetnamcha'),
'ps':S('فلیپیني|ایټالوي|جاپاني|جاوایي|تاجکي|تاتاري|ترکمني|اویغوري|ولوف|چیچني|کوریايي|مراټي|تیلګو|تايلنډي|ویتنامي')}
ALL=C9+C6
OLDTOK={'fil':'Filipino','it':'Italiano','ja':'日本語','jv':'Basa Jawa','tg':'Тоҷикӣ','tt':'Татарча','tk':'Türkmençe','ug':'ئۇيغۇرچە','wo':'Wolof'}
KNOWN={'de':'bekannt als ad-Diya’','bs':'poznat kao ad-Diya’','es':'conocido como ad-Diya’','pt':'conhecido como ad-Diya’','sw':'anayejulikana kama ad-Diya’','ms':'dikenali sebagai ad-Diya’','uz':'ad-Diya’ nomi bilan mashhur','id':'dikenal sebagai ad-Diya’','tr':'ad-Diya’ adıyla bilinir'}
n=json.loads(open('news.json',encoding='utf-8').read());base=[c for c in n if c['id']=='20261227zi'][0]
ids={c['id'] for c in n}
def mk(code):
    c=json.loads(json.dumps(base));c['id']='20261227'+ID[code];return c
new=[mk(k) for k in C6 if '20261227'+ID[k] not in ids]
for c in new: n.insert(0,c)
# order newest first: zs zr ... zn then zm ...
n.sort(key=lambda c:(0 if c['id'].startswith('20261227z') and len(c['id'])==10 and c['id'][-1]>='n' and c['id'][-2]=='z' else 1),reverse=False)
order=[c for c in n if c['id'] in('20261227zs','20261227zr','20261227zq','20261227zp','20261227zo','20261227zn')]
order.sort(key=lambda c:c['id'],reverse=True)
rest=[c for c in n if c not in order]
n=order+rest
def esc(x): return re.escape(x)
for c in n:
    m=re.match(r'20261227z([a-s])$',c['id'])
    if not m or len(c['id'])!=10: continue
    code=[k for k,v in ID.items() if v=='z'+m.group(1)]
    if not code: continue
    code=code[0];i=ALL.index(code)
    for u in UI:
        nm=NAMES[u][i]
        if code in C6:
            old=NAMES[u][ALL.index('wo')]  # clone of zi card: 'wo' name in this UI
            src=c['t'][u]
            # the cloned heading carries the card-zi token: ur ولوف, ar الولوف, en Wolof... derive via zi's own token
            tok={'ur':'ولوف','ar':'الولوف','en':'Wolof','bn':'ওলোফ','hi':'वोलोफ़','gu':'વોલોફ','fr':'wolof'}.get(u,'Wolof')
            c['t'][u]=src.replace(tok,nm) if tok in src else src
        elif u not in('ur','ar','en','bn','hi','gu','fr'):
            tok=OLDTOK[code]
            if tok in c['t'][u]: c['t'][u]=c['t'][u].replace(tok,nm)
            elif nm not in c['t'][u]: raise SystemExit('token not found %s %s %r'%(c['id'],u,c['t'][u]))
    # one line per UI: known-as + Cyrillic translator name
    for u in UI:
        if u in KNOWN: c['i'][u]=[x.replace('known as ad-Diya’',KNOWN[u]) for x in c['i'][u]]
        if u=='ru': c['i'][u]=[x.replace('Turath Khair Al-Quroon','Тураc Хайр аль-Курун') for x in c['i'][u]]
        if u=='rur': c['i'][u]=[x.replace('known as','maroof') for x in c['i'][u]]
open('news.json','w',encoding='utf-8').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
h=open('index.html',encoding='utf-8').read().split('\n')
cards={c['id']:c for c in n}
for k,l in enumerate(h):
    m=re.match(r'(\s*)\{"id":"(20261227z[a-s])"',l)
    if m and m.group(2) in cards: h[k]=m.group(1)+json.dumps(cards[m.group(2)],ensure_ascii=False,separators=(',',':'))+','
# insert new cards before zm if absent
have={re.match(r'\s*\{"id":"([^"]+)"',l).group(1) for l in h if re.match(r'\s*\{"id":"',l)}
j=[k for k,l in enumerate(h) if l.lstrip().startswith('{"id":"20261227zm"')][0];pre=h[j][:len(h[j])-len(h[j].lstrip())]
add=[pre+json.dumps(cards[i],ensure_ascii=False,separators=(',',':'))+',' for i in ('20261227zs','20261227zr','20261227zq','20261227zp','20261227zo','20261227zn') if i not in have]
h[j:j]=add
open('index.html','w',encoding='utf-8').write('\n'.join(h));print('new',len(new),'inserted in html',len(add))
