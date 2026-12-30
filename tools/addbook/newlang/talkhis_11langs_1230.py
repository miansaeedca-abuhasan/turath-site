#!/usr/bin/env python3
"""30-12-2026: Talkhis layers bal el he ks ky no pl ro skr sv uk: index.html lists, report notes, 11 news cards 20261230b..l cloned from card 20261228e. Idempotent."""
import json,re
L=['bal','el','he','ks','ky','no','pl','ro','skr','sv','uk']
CID=dict(zip(L,['20261230b','20261230c','20261230d','20261230e','20261230f','20261230g','20261230h','20261230i','20261230j','20261230k','20261230l']))
LEN={'bal':'Balochi','el':'Greek','he':'Hebrew','ks':'Kashmiri','ky':'Kyrgyz','no':'Norwegian','pl':'Polish','ro':'Romanian','skr':'Saraiki','sv':'Swedish','uk':'Ukrainian'}
XLN={'bal':'بلوچی','el':'Ελληνικά','he':'עברית','ks':'کٲشُر','ky':'Кыргызча','no':'Norsk','pl':'Polski','ro':'Română','skr':'سرائیکی','sv':'Svenska','uk':'Українська'}
UR='بلوچی|یونانی|عبرانی|کشمیری|قرغیزی|نارویجن|پولش|رومانوی|سرائیکی|سویڈش|یوکرینی'.split('|')
AR='البلوشية|اليونانية|العبرية|الكشميرية|القيرغيزية|النرويجية|البولندية|الرومانية|السرائيكية|السويدية|الأوكرانية'.split('|')
EN=[LEN[l] for l in L]
RN={'bal':['اگاں شما ای ترجمہ ءِ تہا کوئی غلطی گندیت، مہربانی کنت آئی ءِ نشان دیگ ءَ مارا آگاہ کنت تان ما آئی ءَ درست کنیں۔ جزاکم اللہ خیرا۔','رپورٹ کن','بند کن'],
'el':['Αν δείτε οποιοδήποτε λάθος σε αυτή τη μετάφραση, παρακαλούμε υποδείξτε το και ενημερώστε μας, ώστε να το διορθώσουμε. Τζαζακουμουλλάχου χαϊράν.','Αναφορά','Κλείσιμο'],
'he':['אם מצאתם טעות כלשהי בתרגום זה, אנא ציינו אותה והודיעו לנו כדי שנוכל לתקן אותה. ג׳זאכם אללה ח׳יראן.','דיווח','סגירה'],
'ks':['اگر توہہ چھوو یمس ترجمس منز کانہہ غلطی نظرِ گژھان، مہربانی کرِتھ تتھ نشاندہی کرِو تہٕ اسہِ سٲنِتھ تاکہ اسۍ تتھ ٹھیک کرو۔ جزاکم اللہ خیرا۔','رپورٹ','بند'],
'ky':['Бул котормодо кандайдыр бир ката байкасаңыз, көрсөтүп, бизге билдириңиз, биз аны оңдойбуз. Жазакумуллаху хайран.','Билдирүү','Жабуу'],
'no':['Hvis du ser noen feil i denne oversettelsen, vennligst påpek den og gi oss beskjed, så vi kan rette den. Jazakumullahu khayran.','Rapporter','Lukk'],
'pl':['Jeśli zauważysz jakikolwiek błąd w tym tłumaczeniu, wskaż go i daj nam znać, abyśmy mogli go poprawić. Dżazakumullahu chajran.','Zgłoś','Zamknij'],
'ro':['Dacă observați vreo greșeală în această traducere, vă rugăm să o semnalați și să ne anunțați, pentru a o corecta. Jazakumullahu khayran.','Raportează','Închide'],
'skr':['جے تہاکوں ایں ترجمے وچ کوئی غلطی نظر آوے تاں مہربانی کر کے اوندی نشاندہی کر کے اساکوں دسو تاں جو اساں اوکوں ٹھیک کروں۔ جزاکم اللہ خیرا۔','رپورٹ کرو','بند کرو'],
'sv':['Om du ser något fel i den här översättningen, påpeka det och meddela oss så att vi kan rätta det. Jazakumullahu khayran.','Rapportera','Stäng'],
'uk':['Якщо ви помітите будь-яку помилку в цьому перекладі, будь ласка, вкажіть на неї та повідомте нам, щоб ми могли її виправити. Джазакуммуллаху хайран.','Повідомити','Закрити']}
# language names in the 22 interface languages of the news headings
def S(t): return t.split('|')
NAMES={'ur':UR,'ar':AR,'en':EN,
'bn':S('বালুচি|গ্রিক|হিব্রু|কাশ্মীরি|কিরগিজ|নরওয়েজিয়ান|পোলিশ|রোমানিয়ান|সরাইকি|সুইডিশ|ইউক্রেনীয়'),
'hi':S('बलोची|यूनानी|इब्रानी|कश्मीरी|किर्गिज़|नॉर्वेजियन|पोलिश|रोमानियाई|सरायकी|स्वीडिश|यूक्रेनी'),
'gu':S('બલોચી|ગ્રીક|હીબ્રુ|કાશ્મીરી|કિર્ગીઝ|નોર્વેજિયન|પોલિશ|રોમાનિયન|સરાઇકી|સ્વીડિશ|યુક્રેનિયન'),
'fr':S('baloutche|grecque|hébraïque|cachemiri|kirghize|norvégienne|polonaise|roumaine|saraiki|suédoise|ukrainienne'),
'ne':S('बलोची|ग्रीक|हिब्रु|कश्मिरी|किर्गिज|नर्वेजियन|पोलिस|रोमानियाली|सरायकी|स्विडिस|युक्रेनी'),
'rur':EN,
'ta':S('பலூச்சி|கிரேக்க|எபிரேய|காஷ்மீரி|கிர்கிஸ்|நார்வே|போலிஷ்|ருமேனிய|சரைகி|ஸ்வீடிஷ்|உக்ரைனிய'),
'id':S('Baluchi|Yunani|Ibrani|Kashmir|Kirgiz|Norwegia|Polandia|Rumania|Saraiki|Swedia|Ukraina'),
'tr':S('Beluccaca|Yunanca|İbranice|Keşmirce|Kırgızca|Norveççe|Lehçe|Rumence|Seraykice|İsveççe|Ukraynaca'),
'de':S('Belutschisch|Griechisch|Hebräisch|Kaschmirisch|Kirgisisch|Norwegisch|Polnisch|Rumänisch|Saraiki|Schwedisch|Ukrainisch'),
'bs':S('belučki|grčki|hebrejski|kašmirski|kirgiski|norveški|poljski|rumunski|sarajki|švedski|ukrajinski'),
'es':S('baluchi|griego|hebreo|cachemir|kirguís|noruego|polaco|rumano|saraiki|sueco|ucraniano'),
'pt':S('balúchi|grego|hebraico|caxemira|quirguiz|norueguês|polonês|romeno|saraiki|sueco|ucraniano'),
'ru':S('белуджский|греческий|иврит|кашмирский|киргизский|норвежский|польский|румынский|сараики|шведский|украинский'),
'fa':S('بلوچی|یونانی|عبری|کشمیری|قرقیزی|نروژی|لهستانی|رومانیایی|سرایکی|سوئدی|اوکراینی'),
'sw':S('Kibalochi|Kigiriki|Kiebrania|Kikashmiri|Kikirigizi|Kinorwe|Kipolandi|Kiromania|Kisaraiki|Kiswidi|Kiukraine'),
'ms':S('Baluchi|Yunani|Ibrani|Kashmir|Kirghiz|Norway|Poland|Romania|Saraiki|Sweden|Ukraine'),
'uz':S('baluchcha|yunoncha|ivritcha|kashmircha|qirgʻizcha|norvegcha|polyakcha|ruminча|saroykicha|shvedcha|ukraincha'),
'ps':S('بلوڅي|یوناني|عبراني|کشمیري|قرغیزي|ناروېيي|پولنډي|رومانیایي|سرایکي|سویډني|اوکراین')}
NAMES['uz']=S('baluchcha|yunoncha|ivritcha|kashmircha|qirgʻizcha|norvegcha|polyakcha|rumincha|saroykicha|shvedcha|ukraincha')
SI={'ur':'سنہالا','ar':'السنهالية','en':'Sinhala','bn':'সিংহলি','hi':'सिंहली','gu':'સિંહાલી','fr':'cingalaise','ne':'सिंहली','rur':'Sinhala','ta':'சிங்கள','id':'Sinhala','tr':'Sinhalaca','de':'Singhalesisch','bs':'sinhalski','es':'cingalés','pt':'cingalês','ru':'сингальский','fa':'سینهالی','sw':'Kisinhala','ms':'Sinhala','uz':'singalcha','ps':'سنهالي'}
h=open('index.html',encoding='utf-8').read()
def sub1(pat,fn):
    global h
    m=re.search(pat,h,re.S);assert m,pat;h=h[:m.start()]+fn(m)+h[m.end():]
sub1(r"const TKL=\[[^\]]*\]",lambda m:m.group(0)[:-1]+''.join(",'%s'"%l for l in L if "'%s'"%l not in m.group(0))+']')
def geo(m):
    s=m.group(0)
    add={'GR':['el'],'CY':['el'],'IL':['he','ar'],'NO':['no'],'PL':['pl'],'RO':['ro'],'SE':['sv'],'UA':['uk','ru']}
    for cc,ls in add.items():
        if re.search(r"\b%s:\["%cc,s): continue
        s=s.replace('GB:[]',"%s:[%s],GB:[]"%(cc,','.join("'%s'"%x for x in ls)),1)
    s=s.replace("KG:['ru','uz']","KG:['ky','ru','uz']") if "'ky'" not in s else s
    s=re.sub(r"PK:\[[^\]]*\]",lambda k:k.group(0) if "'skr'" in k.group(0) else k.group(0)[:-1]+",'skr','bal','ks']",s)
    s=re.sub(r"IN:\[[^\]]*\]",lambda k:k.group(0) if "'ks'" in k.group(0) else k.group(0)[:-1]+",'ks']",s)
    return s
sub1(r"const TKGEO=\{.*?\};",geo)
sub1(r"const LEN=\{[^}]*\}",lambda m:m.group(0) if "bal:'Balochi'" in m.group(0) else m.group(0)[:-1]+''.join(",%s:'%s'"%(l,LEN[l]) for l in L)+'}')
sub1(r"const LANG_EN=\{[^}]*\}",lambda m:m.group(0) if "bal:'Balochi'" in m.group(0) else m.group(0)[:-1]+''.join(",%s:'%s'"%(l,LEN[l]) for l in L)+'}')
sub1(r"const XLN0=\{[^}]*\}",lambda m:m.group(0) if "bal:'" in m.group(0) else m.group(0)[:-1]+''.join(",%s:'%s'"%(l,XLN[l]) for l in L)+'}')
# XLN (ur, ar, en maps)
for u,names in (('ur',UR),('ar',AR),('en',EN)):
    def f(m,u=u,names=names):
        s=m.group(0)
        return s if 'bal:' in s else s[:-1]+''.join(",%s:'%s'"%(l,n) for l,n in zip(L,names))+'}'
    sub1(r"(?<=[{,])%s:\{ce:[^}]*\}"%u,f)
# RTL scripts
h=h.replace("(['ur','ar','fa','ps','ckb','ug','sd'].includes(l)?'تراث خیر القرون'","(['ur','ar','fa','ps','ckb','ug','sd','bal','ks','skr'].includes(l)?'تراث خیر القرون'")
h=h.replace("l==='ug'||l==='sd')?'rtl':'ltr'","l==='ug'||l==='sd'||l==='he'||l==='bal'||l==='ks'||l==='skr')?'rtl':'ltr'")
h=h.replace("p.dir=['ur','ar','fa','ps','ckb','ug','sd'].includes(lang)","p.dir=['ur','ar','fa','ps','ckb','ug','sd','he','bal','ks','skr'].includes(lang)")
if "\nbal:['" not in h:
    anchor="\nwo:['Su ngeen gisee";assert anchor in h
    h=h.replace(anchor,''.join("\n%s:%s,"%(l,json.dumps(RN[l],ensure_ascii=False,separators=(',',':'))) for l in L)+anchor,1)
n=json.load(open('news.json',encoding='utf-8'));base=[c for c in n if c['id']=='20261228e'][0];ids={c['id'] for c in n}
new=[]
for i,l in enumerate(L):
    if CID[l] in ids: continue
    c=json.loads(json.dumps(base));c['id']=CID[l];c['d']='30-12-2026'
    for u,v in c['t'].items():
        assert SI[u] in v,(u,v);c['t'][u]=v.replace(SI[u],NAMES[u][i])
    new.append(c)
n=new[::-1]+n
open('news.json','w',encoding='utf-8').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
lines=h.split('\n');j=[k for k,x in enumerate(lines) if x.lstrip().startswith('{"id":"20261230a"')][0];pre=lines[j][:len(lines[j])-len(lines[j].lstrip())]
lines[j:j]=[pre+json.dumps(c,ensure_ascii=False,separators=(',',':'))+',' for c in new[::-1]]
open('index.html','w',encoding='utf-8').write('\n'.join(lines));print('cards',len(new))
