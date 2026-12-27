#!/usr/bin/env python3
"""Third batch of interface languages (27-12-2026): sw Swahili, ms Malay, uz Uzbek, ps Pashto.
Run ONCE on committed index.html (refuses if /*NEWUI3*/ present). Texts: tools/ui_new/txt/<code>.txt (314 lines, order of tr.S)."""
import sys,json,re
sys.path.insert(0,'tools/ui_new')
import tr
KEYS=list(tr.S)
NEW=['sw','ms','uz','ps']
ALL4=['ur','ar','en','bn','hi','gu','fr','ne','pa','rur','ta','id','tr','de','bs','es','pt','ru','fa','sw','ms','uz','ps']
TJL={'sw':['Hamzat al-wasl','Lam ya jua','Herufi isiyosomwa','Madd ya asili (2)','Madd ‘arid / lin (2, 4, 6)','Madd muttasil (4, 5)','Madd munfasil (4, 5)','Madd lazim (6)','Ghunna','Ikhfa','Ikhfa ya midomo','Idgham na ghunna','Idgham bila ghunna','Idgham ya midomo','Idgham mutajanisayn','Idgham mutaqaribayn','Iqlab','Qalqala'],
'ms':['Hamzat al-wasl','Lam syamsiah','Huruf tidak dibaca','Mad asli (2)','Mad ‘arid / lin (2, 4, 6)','Mad muttasil (4, 5)','Mad munfasil (4, 5)','Mad lazim (6)','Ghunnah','Ikhfa’','Ikhfa’ syafawi','Idgham dengan ghunnah','Idgham tanpa ghunnah','Idgham syafawi','Idgham mutajanisain','Idgham mutaqaribain','Iqlab','Qalqalah'],
'uz':['Hamzat al-vasl','Quyosh lomi','Oʻqilmaydigan harf','Tabiiy madd (2)','Madd ʻorid / lin (2, 4, 6)','Madd muttasil (4, 5)','Madd munfasil (4, 5)','Madd lozim (6)','Ghunna','Ixfo','Lab ixfosi','Ghunna bilan idgʻom','Ghunnasiz idgʻom','Lab idgʻomi','Idgʻom mutajonisayn','Idgʻom mutaqoribayn','Iqlob','Qalqala'],
'ps':['همزة الوصل','شمسي لام','نالوستل شوی توری','طبیعي مد (۲)','مد عارض / لین (۲، ۴، ۶)','مد متصل (۴، ۵)','مد منفصل (۴، ۵)','مد لازم (۶)','غنه','اخفاء','شفوي اخفاء','له غنې سره ادغام','بې غنې ادغام','شفوي ادغام','ادغام متجانسین','ادغام متقاربین','اقلاب','قلقله']}
G={'sw':({'agreed':'Wameafikiana','s':'Sahih','h':'Hasan','d':'Dhaifu'},{'translation':'Tafsiri','intro_kitab':'Utangulizi wa kitabu','intro_majmu':'Utangulizi wa mkusanyo','intro':'Utangulizi wa sura','sharh':'Ufafanuzi','alfaz':'Maana za maneno','buhuth':'Majadiliano ya hadithi','duroos':'Mafunzo','extra':'Maelezo ya ziada'},{'matn':'Matini','sanad':'Isnadi','chapter':'Sura','takhrij':'Takhrij','translation':'Tafsiri','sharh':'Ufafanuzi','alfaz':'Maneno','buhuth':'Majadiliano','duroos':'Mafunzo','extra':'Maelezo','number':'Namba','semantic':'Maana','ref':'Chanzo','intro':'Utangulizi','intro_kitab':'Utangulizi','intro_majmu':'Utangulizi'}),
'ms':({'agreed':'Muttafaq ‘alaih','s':'Sahih','h':'Hasan','d':'Daif'},{'translation':'Terjemahan','intro_kitab':'Pengenalan kitab','intro_majmu':'Pengenalan koleksi','intro':'Pengenalan bab','sharh':'Syarah','alfaz':'Penjelasan kata','buhuth':'Perbincangan hadis','duroos':'Pengajaran','extra':'Catatan tambahan'},{'matn':'Matan','sanad':'Sanad','chapter':'Bab','takhrij':'Takhrij','translation':'Terjemahan','sharh':'Syarah','alfaz':'Kata','buhuth':'Perbincangan','duroos':'Pengajaran','extra':'Catatan','number':'Nombor','semantic':'Makna','ref':'Sumber','intro':'Pengenalan','intro_kitab':'Pengenalan','intro_majmu':'Pengenalan'}),
'uz':({'agreed':'Kelishilgan','s':'Sahih','h':'Hasan','d':'Zaif'},{'translation':'Tarjima','intro_kitab':'Kitob muqaddimasi','intro_majmu':'Toʻplam muqaddimasi','intro':'Bob muqaddimasi','sharh':'Sharh','alfaz':'Soʻzlar izohi','buhuth':'Hadis muhokamasi','duroos':'Saboqlar','extra':'Qoʻshimcha izohlar'},{'matn':'Matn','sanad':'Isnod','chapter':'Bob','takhrij':'Takhrij','translation':'Tarjima','sharh':'Sharh','alfaz':'Soʻzlar','buhuth':'Muhokama','duroos':'Saboqlar','extra':'Izohlar','number':'Raqam','semantic':'Maʼno','ref':'Manba','intro':'Muqaddima','intro_kitab':'Muqaddima','intro_majmu':'Muqaddima'}),
'ps':({'agreed':'متفق علیه','s':'صحیح','h':'حسن','d':'ضعیف'},{'translation':'ژباړه','intro_kitab':'د کتاب سریزه','intro_majmu':'د ټولګې سریزه','intro':'د باب سریزه','sharh':'شرح','alfaz':'د کلمو تشریح','buhuth':'د حدیث بحث','duroos':'درسونه','extra':'نور یادښتونه'},{'matn':'متن','sanad':'سند','chapter':'باب','takhrij':'تخریج','translation':'ژباړه','sharh':'شرح','alfaz':'کلمې','buhuth':'بحث','duroos':'درسونه','extra':'یادښتونه','number':'شمېره','semantic':'مفهوم','ref':'سرچینه','intro':'سریزه','intro_kitab':'سریزه','intro_majmu':'سریزه'})}
NAMES={'sw':dict(zip(ALL4,['Kiurdu','Kiarabu','Kiingereza','Kibengali','Kihindi','Kigujarati','Kifaransa','Kinepali','Kipunjabi','Kiurdu cha Kirumi','Kitamil','Kiindonesia','Kituruki','Kijerumani','Kibosnia','Kihispania','Kireno','Kirusi','Kifarsi','Kiswahili','Kimalei','Kiuzbeki','Kipashto'])),
'ms':dict(zip(ALL4,['Urdu','Arab','Inggeris','Bengali','Hindi','Gujarat','Perancis','Nepal','Punjabi','Urdu Rumi','Tamil','Indonesia','Turki','Jerman','Bosnia','Sepanyol','Portugis','Rusia','Parsi','Swahili','Bahasa Melayu','Uzbek','Pashto'])),
'uz':dict(zip(ALL4,['Urdu','Arabcha','Inglizcha','Bengalcha','Hindcha','Gujarotcha','Fransuzcha','Nepalcha','Panjobcha','Lotin urdu','Tamilcha','Indoneziyacha','Turkcha','Nemischa','Bosniyacha','Ispancha','Portugalcha','Ruscha','Forscha','Suaxilicha','Malaycha','Oʻzbekcha','Pashtocha'])),
'ps':dict(zip(ALL4,['اردو','عربي','انګلیسي','بنګالي','هندي','ګجراتي','فرانسوي','نیپالي','پنجابي','رومي اردو','تامل','اندونیزي','ترکي','آلماني','بوسنیایي','هسپانوي','پرتګالي','روسي','فارسي','سواحلي','مالیزیایي','ازبکي','پښتو']))}
NN=['sw','ms','uz','ps']
def nn(*v): return dict(zip(NN,v))
NEWN={'ur':nn('سواحلی','ملائی','ازبک','پشتو'),'ar':nn('السواحلية','الملايوية','الأوزبكية','البشتوية'),'en':nn('Swahili','Malay','Uzbek','Pashto'),'bn':nn('সোয়াহিলি','মালয়','উজবেক','পশতু'),'hi':nn('स्वाहिली','मलय','उज़्बेक','पश्तो'),'gu':nn('સ્વાહિલી','મલય','ઉઝબેક','પશ્તો'),'fr':nn('Swahili','Malais','Ouzbek','Pachto'),'ne':nn('स्वाहिली','मलय','उज्बेक','पस्तो'),
'rur':nn('Swahili','Malay','Uzbek','Pashto'),'ta':nn('சுவாஹிலி','மலாய்','உஸ்பெக்','பஷ்தோ'),'id':nn('Swahili','Melayu','Uzbek','Pashto'),'tr':nn('Svahili','Malayca','Özbekçe','Peştuca'),'de':nn('Suaheli','Malaiisch','Usbekisch','Paschtu'),'bs':nn('Svahili','Malajski','Uzbečki','Paštu'),
'es':nn('Suajili','Malayo','Uzbeko','Pastún'),'pt':nn('Suaíli','Malaio','Usbeque','Pachto'),'ru':nn('Суахили','Малайский','Узбекский','Пушту'),'fa':nn('سواحیلی','مالایی','ازبکی','پشتو')}
NATIVE=[('sw','Kiswahili'),('ms','Bahasa Melayu'),('uz','Oʻzbekcha'),('ps','پښتو')]
LGE={'sw':'Swahili','ms':'Malay','uz':'Uzbek','ps':'Pashto'}
NXN=dict(sw=['Sira','Dua'],ms=['Sirah','Doa'],uz=['Siyrat','Duolar'],ps=['سیره','دعاګانې'])
W={'sw':dict(h='hadithi',hno='Hadithi namba',bk='vitabu',tot='Jumla ya hadithi',vs='aya',juz='Juzuu',ruku='Rukuu',sura='Sura',taf='Tafsiri ya aya',more='matokeo zaidi — ongeza maneno kupunguza utafutaji',eve='Adhkar za jioni',mor='Adhkar za asubuhi',adv='Nasaha',par='Aya ya maandishi',pars='Aya za maandishi',prn='namba ya chapa',sim='inafanana',cho='zilizochaguliwa',rep='marudio',rnd='mzunguko',va='Sauti ya Kiarabu',vu='Sauti ya Kiurdu',ve='Sauti ya Kiingereza',nov='Hakuna sauti kwenye simu/kivinjari hiki:',first='za kwanza',shown='zimeonyeshwa — ongeza maneno kupunguza utafutaji',d='alifariki',ah='H',ib='katika',ob='vitabu vingine',wd='maneno au namba ya hadithi',ahd='Hadithi',ab='Kiarabu',ub='Kiurdu',eb='Kiingereza',ch='Hadithi zilizochaguliwa',all='nasaha zote za Salaf',nowh='Hadithi',inb='katika vitabu {b}',noay='Sura hii haina aya namba'),
'ms':dict(h='hadis',hno='Hadis No.',bk='buku',tot='Jumlah hadis',vs='ayat',juz='Juzuk',ruku='Rukuk',sura='Surah',taf='Tafsir ayat',more='keputusan lagi — tambah kata untuk mengecilkan carian',eve='Zikir petang',mor='Zikir pagi',adv='Nasihat',par='Perenggan',pars='Perenggan',prn='no. cetakan',sim='serupa',cho='dipilih',rep='ulangan',rnd='pusingan',va='Suara Arab',vu='Suara Urdu',ve='Suara Inggeris',nov='Tiada suara ditemui pada telefon/pelayar ini:',first='pertama',shown='dipaparkan — tambah kata untuk mengecilkan carian',d='w.',ah='H',ib='dalam',ob='buku lain',wd='kata atau nombor hadis',ahd='Hadis',ab='Arab',ub='Urdu',eb='Inggeris',ch='Hadis pilihan',all='semua nasihat Salaf',nowh='Hadis',inb='dalam {b} buku',noay='Surah ini tiada ayat nombor'),
'uz':dict(h='hadis',hno='Hadis raqami',bk='kitob',tot='Jami hadislar',vs='oyat',juz='Juz',ruku='Ruku',sura='Sura',taf='Oyat tafsiri',more='natija yana — qidiruvni toraytirish uchun soʻz qoʻshing',eve='Kechki azkorlar',mor='Ertalabki azkorlar',adv='Nasihat',par='Abzats',pars='Abzatslar',prn='bosma raqam',sim='oʻxshash',cho='tanlangan',rep='takror',rnd='davra',va='Arabcha ovoz',vu='Urduча ovoz',ve='Inglizcha ovoz',nov='Bu telefon/brauzerda ovoz topilmadi:',first='dastlabki',shown='koʻrsatildi — qidiruvni toraytirish uchun soʻz qoʻshing',d='v.',ah='h.',ib='',ob='boshqa kitobda',wd='soʻzlar yoki hadis raqami',ahd='Hadislar',ab='Arabcha',ub='Urdu',eb='Inglizcha',ch='Tanlangan hadislar',all='salaflarning barcha nasihatlari',nowh='Hadis',inb='{b} ta kitobda',noay='Bu surada quyidagi raqamli oyat yoʻq:'),
'ps':dict(h='حدیث',hno='د حدیث شمېره',bk='کتابونه',tot='ټول حدیثونه',vs='آیتونه',juz='پاره',ruku='رکوع',sura='سورت',taf='د آیت تفسیر',more='نورې پایلې — د لټون د لنډولو لپاره کلمې زیاتې کړئ',eve='د ماښام اذکار',mor='د سهار اذکار',adv='نصیحت',par='پراګراف',pars='پراګرافونه',prn='چاپي شمېره',sim='ورته',cho='ټاکل شوي',rep='تکرار',rnd='دوره',va='عربي غږ',vu='اردو غږ',ve='انګلیسي غږ',nov='په دې ټیلیفون/براوزر کې غږ ونه موندل شو:',first='لومړي',shown='ښودل شوي — د لټون د لنډولو لپاره کلمې زیاتې کړئ',d='وفات',ah='ه.ق',ib='په',ob='نور کتابونه',wd='کلمې یا د حدیث شمېره',ahd='حدیثونه',ab='عربي',ub='اردو',eb='انګلیسي',ch='ټاکل شوي حدیثونه',all='د سلفو ټول نصیحتونه',nowh='حدیث',inb='په {b} کتابونو کې',noay='دې سورت کې دا شمېره آیت نشته:')}
W['uz']['vu']='Urdu ovozi'
FT={'sw':["Matini ya hadithi","Hadithi na isnadi kamili","Matini kamili ya hadithi hii pamoja na isnadi haikupatikana katika vitabu vyetu.","Maneno ya al-Jami ni ya kawaida; sehemu iliyobaki ya hadithi na isnadi yake ni hafifu"],
'ms':["Matan hadis","Hadis dengan sanad penuh","Teks penuh hadis ini beserta sanadnya tidak ditemui dalam kitab kami.","Teks al-Jami ditulis biasa; selebihnya hadis dan sanadnya lebih pudar"],
'uz':["Hadis matni","Toʻliq isnodli hadis","Bu hadisning isnodli toʻliq matni kitoblarimizda topilmadi.","Al-Jomiʼ matni oddiy yozuvda; hadisning qolgan qismi va isnodi xiraroq"],
'ps':["د حدیث متن","له بشپړ سند سره حدیث","د دې حدیث له سند سره بشپړ متن زموږ په کتابونو کې ونه موندل شو.","د الجامع متن عادي لیک دی؛ د حدیث پاتې برخه او سند یې رڼا دی"]}
AL={'sw':dict(hd="Sauti ya Kiingereza",ch="Sikiliza sura nzima (Kiingereza)",stop="Simamisha",nx="Inayofuata",pv="Iliyotangulia",title="Kichwa cha sura",had="Hadithi",min="dk"),
'ms':dict(hd="Audio Inggeris",ch="Dengar seluruh bab (Inggeris)",stop="Henti",nx="Seterusnya",pv="Sebelumnya",title="Tajuk bab",had="Hadis",min="min"),
'uz':dict(hd="Inglizcha audio",ch="Butun bobni tinglash (inglizcha)",stop="Toʻxtatish",nx="Keyingi",pv="Oldingi",title="Bob sarlavhasi",had="Hadis",min="daq"),
'ps':dict(hd="انګلیسي آډیو",ch="ټول باب واورئ (انګلیسي)",stop="ودرول",nx="راتلونکی",pv="تېر",title="د باب سرلیک",had="حدیث",min="دقیقه")}
LANGNM={'sw':'Kiswahili','ms':'Bahasa Melayu','uz':'Oʻzbekcha','ps':'پښتو'}
js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
s=open('index.html',encoding='utf-8').read()
assert '/*NEWUI3*/' not in s
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:90],s.count(a))
    s=s.replace(a,b)
m=re.search(r"/\*NEWUI\*/const NLC=\[(.*?)\];/\*NEWUI2\*/const NLN=(\{.*?\}\}),OLN=(\{.*?\}\});\n",s,re.S)
assert m
OLDNLC=[x.strip("'") for x in m.group(1).split(',')]
NLN=json.loads(m.group(2));OLN=json.loads(m.group(3))
for u,d in NLN.items(): d.update(NEWN[u])
for u in NEW:
    NLN[u]={k:NAMES[u][k] for k in OLDNLC+NEW}
    OLN[u]={k:NAMES[u][k] for k in ['ur','ar','en','bn','hi','gu','fr','ne','pa']}
newl=OLDNLC+NEW
s=s[:m.start()]+"/*NEWUI*/const NLC=[%s];/*NEWUI2*/const NLN=%s,OLN=%s;/*NEWUI3*/\n"%(','.join("'%s'"%x for x in newl),js(NLN),js(OLN))+s[m.end():]
lines=s.split('\n');ix=max(i for i,l in enumerate(lines) if l.startswith('I.fa=I.fa||{};'))
blk=[]
for u in NEW:
    vals=open('tools/ui_new/txt/%s.txt'%u,encoding='utf-8').read().split('\n')
    if vals and vals[-1]=='':vals.pop()
    assert len(vals)==len(KEYS),(u,len(vals))
    d=dict(zip(KEYS,vals));gr,ki,fi=G[u]
    d['grade']=gr;d['kind']=ki;d['field']=fi;d['tjNames']=TJL[u];d['langs']=dict(NAMES[u])
    blk.append("I.%s=I.%s||{};Object.assign(I.%s,%s);"%(u,u,u,js(d)))
lines[ix+1:ix+1]=blk
s='\n'.join(lines)
# word tables + funcs: extend NFW
mm=re.search(r"const NFW=(\{.*?\});const NFJ=",s,re.S);assert mm
nfw=json.loads(mm.group(1));nfw.update(W)
s=s[:mm.start(1)]+js(nfw)+s[mm.end(1):]
# FT
ft_add=''.join(",\n %s:%s"%(k,js(v)) for k,v in FT.items())
i=s.index('\n ne:["हदीसको मतन"')
# find end of the ne entry: first '\n' after i+1 following closing ]
k=s.index("]",i+5)
while s[k+1] not in ',;\n}' : k=s.index("]",k+1)
s=s[:k+1]+(','+ft_add[1:] if False else ft_add)+s[k+1:]
# language lists
NAT=''.join(",['%s','%s','%s']"%(k,n,k) for k,n in NATIVE)
rep("['ru','Русский','ru'],['fa','فارسی','fa']];","['ru','Русский','ru'],['fa','فارسی','fa']"+NAT+"];")
rep("['ru','Русский'],['fa','فارسی']];","['ru','Русский'],['fa','فارسی']"+''.join(",['%s','%s']"%(k,n) for k,n in NATIVE)+"];",2)
rep("fa:'Persian'};","fa:'Persian'"+''.join(",%s:'%s'"%(k,v) for k,v in LGE.items())+"};")
rep('fa:["سیره","دعاها"]}','fa:["سیره","دعاها"]'+''.join(',%s:%s'%(k,js(v)) for k,v in NXN.items())+'}')
rep("'ru', 'fa'];\n","'ru', 'fa', 'sw', 'ms', 'uz', 'ps'];\n",1) if False else None
rep("'bs', 'es', 'pt', 'ru', 'fa'];","'bs', 'es', 'pt', 'ru', 'fa', 'sw', 'ms', 'uz', 'ps'];",1)
rep("'es', 'pt', 'ru'].sort","'es', 'pt', 'ru', 'sw', 'ms', 'uz', 'ps'].sort",3)
rep("'bs', 'es', 'pt', 'ru', 'fa'].forEach(lg =>","'bs', 'es', 'pt', 'ru', 'fa', 'sw', 'ms', 'uz', 'ps'].forEach(lg =>")
rep("'bs', 'es', 'pt', 'ru', 'fa']) {","'bs', 'es', 'pt', 'ru', 'fa', 'sw', 'ms', 'uz', 'ps']) {")
rep("'bs', 'es', 'pt', 'ru', 'fa'].forEach(l =>","'bs', 'es', 'pt', 'ru', 'fa', 'sw', 'ms', 'uz', 'ps'].forEach(l =>")
rep("es:'es',pt:'pt',ru:'ru',fa:'fa'}[ui]","es:'es',pt:'pt',ru:'ru',fa:'fa',sw:'sw',ms:'ms',uz:'uz',ps:'ps'}[ui]")
rep("const TLY=['bn','hi','gu','fr','ne','rur','ta','id','tr','de','bs','es','pt','ru','fa'];","const TLY=['bn','hi','gu','fr','ne','rur','ta','id','tr','de','bs','es','pt','ru','fa','sw','ms','uz','ps'];")
rep("h.dir=(LTR()&&ui!=='fa')?'ltr':'rtl';","h.dir=(LTR()&&ui!=='fa'&&ui!=='ps')?'ltr':'rtl';")
# LANGN in index.html
rep("fa: ['تلخیص الجامع الکامل — فارسی', 'Talkhis Al-Jame Al-Kamil — فارسی']","fa: ['تلخیص الجامع الکامل — فارسی', 'Talkhis Al-Jame Al-Kamil — فارسی']"+''.join(",%s: ['تلخیص الجامع الکامل — %s', 'Talkhis Al-Jame Al-Kamil — %s']"%(k,v,v) for k,v in LANGNM.items())) if "fa: ['تلخیص الجامع الکامل — فارسی', 'Talkhis Al-Jame Al-Kamil — فارسی']" in s else None
open('index.html','w',encoding='utf-8').write(s)
# audio-en.js
a=open('audio-en.js',encoding='utf-8').read()
mk=a.index('    ne: {hd:');e=a.index('}',mk)
add=''.join(',\n    %s: {%s}'%(k,', '.join('%s: %s'%(x,json.dumps(y,ensure_ascii=False)) for x,y in v.items())) for k,v in AL.items())
a=a[:e+1]+add+a[e+1:]
open('audio-en.js','w',encoding='utf-8').write(a)
# mkmeta + d1
t=open('tools/mkmeta.js',encoding='utf-8').read()
old="fa:['تلخیص الجامع الکامل — فارسی','Talkhis Al-Jame Al-Kamil — فارسی']"
assert old in t
t=t.replace(old,old+''.join(",%s:['تلخیص الجامع الکامل — %s','Talkhis Al-Jame Al-Kamil — %s']"%(k,v,v) for k,v in LANGNM.items()))
open('tools/mkmeta.js','w',encoding='utf-8').write(t)
d=open('data/d1.js',encoding='utf-8').read()
assert '"ru","fa"],"mkrow"' in d
d=d.replace('"ru","fa"],"mkrow"','"ru","fa","sw","ms","uz","ps"],"mkrow"',1)
open('data/d1.js','w',encoding='utf-8').write(d)
print('wired3')
