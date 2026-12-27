#!/usr/bin/env python3
"""Second batch of interface languages (27-12-2026): es Spanish, pt Portuguese, ru Russian, fa Persian.
Run ONCE on committed index.html (refuses if /*NEWUI2*/ present). Texts: /tmp/ui/<code>.txt (314 lines, order of tr.S) -> tools/ui_new/<code>_s.txt"""
import sys,json,re,os
sys.path.insert(0,'tools/ui_new')
import tr
KEYS=list(tr.S)
NEW=['es','pt','ru','fa']
G={'es':({'agreed':'Acordado','s':'Sahih','h':'Hasan','d':'Débil'},{'translation':'Traducción','intro_kitab':'Introducción del libro','intro_majmu':'Introducción de la colección','intro':'Introducción del capítulo','sharh':'Comentario','alfaz':'Explicación de palabras','buhuth':'Discusión del hadiz','duroos':'Lecciones','extra':'Notas adicionales'},{'matn':'Texto','sanad':'Isnad','chapter':'Capítulo','takhrij':'Tajrich','translation':'Traducción','sharh':'Comentario','alfaz':'Palabras','buhuth':'Discusión','duroos':'Lecciones','extra':'Notas','number':'Número','semantic':'Significado','ref':'Fuente','intro':'Introducción','intro_kitab':'Introducción','intro_majmu':'Introducción'},['Hamzat al-wasl','Lam solar','Letra muda','Madd natural (2)','Madd de ‘arid / lin (2, 4, 6)','Madd muttasil (4, 5)','Madd munfasil (4, 5)','Madd lazim (6)','Ghunna','Ijfa','Ijfa labial','Idgham con ghunna','Idgham sin ghunna','Idgham labial','Idgham mutayanisayn','Idgham mutaqaribayn','Iqlab','Qalqala']),
'pt':({'agreed':'Consensual','s':'Sahih','h':'Hasan','d':'Fraco'},{'translation':'Tradução','intro_kitab':'Introdução do livro','intro_majmu':'Introdução da coletânea','intro':'Introdução do capítulo','sharh':'Comentário','alfaz':'Explicação de palavras','buhuth':'Discussão do hadith','duroos':'Lições','extra':'Notas adicionais'},{'matn':'Texto','sanad':'Isnad','chapter':'Capítulo','takhrij':'Takhrij','translation':'Tradução','sharh':'Comentário','alfaz':'Palavras','buhuth':'Discussão','duroos':'Lições','extra':'Notas','number':'Número','semantic':'Significado','ref':'Fonte','intro':'Introdução','intro_kitab':'Introdução','intro_majmu':'Introdução'},['Hamzat al-wasl','Lam solar','Letra muda','Madd natural (2)','Madd ‘arid / lin (2, 4, 6)','Madd muttasil (4, 5)','Madd munfasil (4, 5)','Madd lazim (6)','Ghunna','Ikhfa','Ikhfa labial','Idgham com ghunna','Idgham sem ghunna','Idgham labial','Idgham mutajanisayn','Idgham mutaqaribayn','Iqlab','Qalqala']),
'ru':({'agreed':'Согласованный','s':'Сахих','h':'Хасан','d':'Слабый'},{'translation':'Перевод','intro_kitab':'Введение к книге','intro_majmu':'Введение к своду','intro':'Введение к главе','sharh':'Комментарий','alfaz':'Пояснение слов','buhuth':'Обсуждение хадиса','duroos':'Уроки','extra':'Дополнительные заметки'},{'matn':'Текст','sanad':'Иснад','chapter':'Глава','takhrij':'Тахридж','translation':'Перевод','sharh':'Комментарий','alfaz':'Слова','buhuth':'Обсуждение','duroos':'Уроки','extra':'Заметки','number':'Номер','semantic':'Смысл','ref':'Источник','intro':'Введение','intro_kitab':'Введение','intro_majmu':'Введение'},['Хамзат аль-васль','Солнечный лям','Непроизносимая буква','Естественный мадд (2)','Мадд арид / лин (2, 4, 6)','Мадд муттасыль (4, 5)','Мадд мунфасыль (4, 5)','Мадд лязим (6)','Гунна','Ихфа','Ихфа губное','Идгам с гунной','Идгам без гунны','Идгам губной','Идгам мутаджанисайн','Идгам мутакарибайн','Икляб','Калькаля']),
'fa':({'agreed':'متفق‌علیه','s':'صحیح','h':'حسن','d':'ضعیف'},{'translation':'ترجمه','intro_kitab':'مقدمه کتاب','intro_majmu':'مقدمه مجموعه','intro':'مقدمه باب','sharh':'شرح','alfaz':'شرح واژه‌ها','buhuth':'بحث حدیث','duroos':'درس‌ها','extra':'یادداشت‌های بیشتر'},{'matn':'متن','sanad':'سند','chapter':'باب','takhrij':'تخریج','translation':'ترجمه','sharh':'شرح','alfaz':'واژه‌ها','buhuth':'بحث','duroos':'درس‌ها','extra':'یادداشت‌ها','number':'شماره','semantic':'معنا','ref':'منبع','intro':'مقدمه','intro_kitab':'مقدمه','intro_majmu':'مقدمه'},['همزه وصل','لام شمسی','حرف ناخوانده','مد طبیعی (۲)','مد عارض / لین (۲، ۴، ۶)','مد متصل (۴، ۵)','مد منفصل (۴، ۵)','مد لازم (۶)','غنه','اخفاء','اخفاء شفوی','ادغام با غنه','ادغام بدون غنه','ادغام شفوی','ادغام متجانسین','ادغام متقاربین','اقلاب','قلقله'])}
# names of the (old+new) languages inside each NEW interface language
NAMES={'es':dict(ur='Urdu',ar='Árabe',en='Inglés',bn='Bengalí',hi='Hindi',gu='Guyaratí',fr='Francés',ne='Nepalí',pa='Panyabí',rur='Urdu romanizado',ta='Tamil',id='Indonesio',tr='Turco',de='Alemán',bs='Bosnio',es='Español',pt='Portugués',ru='Ruso',fa='Persa'),
'pt':dict(ur='Urdu',ar='Árabe',en='Inglês',bn='Bengali',hi='Hindi',gu='Guzerate',fr='Francês',ne='Nepalês',pa='Panjabi',rur='Urdu romanizado',ta='Tâmil',id='Indonésio',tr='Turco',de='Alemão',bs='Bósnio',es='Espanhol',pt='Português',ru='Russo',fa='Persa'),
'ru':dict(ur='Урду',ar='Арабский',en='Английский',bn='Бенгальский',hi='Хинди',gu='Гуджарати',fr='Французский',ne='Непальский',pa='Пенджаби',rur='Урду латиницей',ta='Тамильский',id='Индонезийский',tr='Турецкий',de='Немецкий',bs='Боснийский',es='Испанский',pt='Португальский',ru='Русский',fa='Персидский'),
'fa':dict(ur='اردو',ar='عربی',en='انگلیسی',bn='بنگالی',hi='هندی',gu='گجراتی',fr='فرانسوی',ne='نپالی',pa='پنجابی',rur='اردوی لاتین',ta='تامیل',id='اندونزیایی',tr='ترکی',de='آلمانی',bs='بوسنیایی',es='اسپانیایی',pt='پرتغالی',ru='روسی',fa='فارسی')}
# names of the 4 new languages in the existing interfaces
NEWN={'ur':dict(es='ہسپانوی',pt='پرتگالی',ru='روسی',fa='فارسی'),'ar':dict(es='الإسبانية',pt='البرتغالية',ru='الروسية',fa='الفارسية'),'en':dict(es='Spanish',pt='Portuguese',ru='Russian',fa='Persian'),'bn':dict(es='স্প্যানিশ',pt='পর্তুগিজ',ru='রুশ',fa='ফার্সি'),'hi':dict(es='स्पेनिश',pt='पुर्तगाली',ru='रूसी',fa='फ़ारसी'),'gu':dict(es='સ્પેનિશ',pt='પોર્ટુગીઝ',ru='રશિયન',fa='ફારસી'),'fr':dict(es='Espagnol',pt='Portugais',ru='Russe',fa='Persan'),'ne':dict(es='स्पेनिश',pt='पोर्तुगाली',ru='रुसी',fa='फारसी'),
'rur':dict(es='Spanish',pt='Portuguese',ru='Russian',fa='Persian'),'ta':dict(es='ஸ்பானிஷ்',pt='போர்த்துகீசியம்',ru='ரஷ்யன்',fa='பாரசீகம்'),'id':dict(es='Spanyol',pt='Portugis',ru='Rusia',fa='Persia'),'tr':dict(es='İspanyolca',pt='Portekizce',ru='Rusça',fa='Farsça'),'de':dict(es='Spanisch',pt='Portugiesisch',ru='Russisch',fa='Persisch'),'bs':dict(es='Španski',pt='Portugalski',ru='Ruski',fa='Perzijski')}
NATIVE=[('es','Español'),('pt','Português'),('ru','Русский'),('fa','فارسی')]
NXN=dict(es=['Sirah','Súplicas'],pt=['Sirah','Súplicas'],ru=['Сира','Дуа'],fa=['سیره','دعاها'])
LOC=dict(es='es',pt='pt',ru='ru',fa='fa')
js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
s=open('index.html',encoding='utf-8').read()
assert '/*NEWUI2*/' not in s
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:80],s.count(a))
    s=s.replace(a,b)
# 1 NLC + names
m=re.search(r"/\*NEWUI\*/const NLC=\['rur','ta','id','tr','de','bs'\];const NLN=(\{.*?\}\}),OLN=(\{.*?\}\});\n",s,re.S)
assert m
NLN=json.loads(m.group(1));OLN=json.loads(m.group(2))
for u,d in NLN.items():
    d.update(NEWN[u])
for u in NEW:
    NLN[u]={k:NAMES[u][k] for k in ['rur','ta','id','tr','de','bs','es','pt','ru','fa']}
    OLN[u]={k:NAMES[u][k] for k in ['ur','ar','en','bn','hi','gu','fr','ne','pa']}
    NLN[u][u]=dict(NATIVE)[u]
for u in ['rur','ta','id','tr','de','bs']:
    pass
s=s[:m.start()]+"/*NEWUI*/const NLC=['rur','ta','id','tr','de','bs','es','pt','ru','fa'];/*NEWUI2*/const NLN=%s,OLN=%s;\n"%(js(NLN),js(OLN))+s[m.end():]
# 2 dictionaries
lines=s.split('\n');ix=[i for i,l in enumerate(lines) if l.startswith('I.bs=I.bs||{};')][0]
blk=[]
for u in NEW:
    vals=open('/tmp/ui/%s.txt'%u,encoding='utf-8').read().split('\n')
    if vals and vals[-1]=='':vals.pop()
    assert len(vals)==len(KEYS),(u,len(vals))
    d=dict(zip(KEYS,vals));gr,ki,fi,tj=G[u]
    d['grade']=gr;d['kind']=ki;d['field']=fi;d['tjNames']=tj
    d['langs']=dict(NAMES[u]);
    blk.append("I.%s=I.%s||{};Object.assign(I.%s,%s);"%(u,u,u,js(d)))
lines[ix+1:ix+1]=blk
s='\n'.join(lines)
rep("['fr','Français','fr'],['ne','नेपाली','ne'],['rur','Roman Urdu','rur']","['fr','Français','fr'],['ne','नेपाली','ne'],['rur','Roman Urdu','rur']") if False else None
def addlist(old_tail,new_tail,cnt=1): rep(old_tail,new_tail,cnt)
# language pickers
rep("['bs','Bosanski','bs']];","['bs','Bosanski','bs']"+''.join(",['%s','%s','%s']"%(k,n,k) for k,n in NATIVE)+"];")
rep("['bs','Bosanski']];","['bs','Bosanski']"+''.join(",['%s','%s']"%(k,n) for k,n in NATIVE)+"];",2)
rep("bs:'Bosnian'};","bs:'Bosnian',es:'Spanish',pt:'Portuguese',ru:'Russian',fa:'Persian'};")
rep('bs:["Sira","Dove"]}','bs:["Sira","Dove"],es:["Sirah","Súplicas"],pt:["Sirah","Súplicas"],ru:["Сира","Дуа"],fa:["سیره","دعاها"]}')
rep("html[lang=ta] body{","html[lang=fa] body{font:16px/1.9 var(--urdu,var(--sans))}html[lang=ta] body{")
rep("(['tr','de','bs','id','rur'].includes(ui) ? ui : 'en')","(['tr','de','bs','id','rur'].includes(ui) ? ui : 'en')")
rep("const UIS = ['ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne', 'rur', 'ta', 'id', 'tr', 'de', 'bs'];","const UIS = ['ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne', 'rur', 'ta', 'id', 'tr', 'de', 'bs', 'es', 'pt', 'ru', 'fa'];")
rep("'fa', 'tr', 'rur', 'ta', 'id', 'de', 'bs'].sort","'fa', 'tr', 'rur', 'ta', 'id', 'de', 'bs', 'es', 'pt', 'ru'].sort",3)
rep("['bn', 'hi', 'gu', 'ne', 'fr', 'pa', 'rur', 'ta', 'id', 'tr', 'de', 'bs'].forEach(lg =>","['bn', 'hi', 'gu', 'ne', 'fr', 'pa', 'rur', 'ta', 'id', 'tr', 'de', 'bs', 'es', 'pt', 'ru', 'fa'].forEach(lg =>")
rep("for (const l of ['ar', 'ur', 'en', 'bn', 'hi', 'gu', 'fr', 'pa', 'ne', 'rur', 'ta', 'id', 'tr', 'de', 'bs']) {","for (const l of ['ar', 'ur', 'en', 'bn', 'hi', 'gu', 'fr', 'pa', 'ne', 'rur', 'ta', 'id', 'tr', 'de', 'bs', 'es', 'pt', 'ru', 'fa']) {")
rep("['ur', 'en', 'bn', 'hi', 'gu', 'fr', 'pa', 'rur', 'ta', 'id', 'tr', 'de', 'bs'].forEach(l => { const r = row(b, l, n);","['ur', 'en', 'bn', 'hi', 'gu', 'fr', 'pa', 'rur', 'ta', 'id', 'tr', 'de', 'bs', 'es', 'pt', 'ru', 'fa'].forEach(l => { const r = row(b, l, n);")
rep("de:'de',bs:'bs'}[ui]||'en-GB'","de:'de',bs:'bs',es:'es',pt:'pt',ru:'ru',fa:'fa'}[ui]||'en-GB'")
rep("const TLY=['bn','hi','gu','fr','ne','rur','ta','id','tr','de','bs'];","const TLY=['bn','hi','gu','fr','ne','rur','ta','id','tr','de','bs','es','pt','ru','fa'];")
rep("const DIR=l=>(l==='ur'||l==='ar'||l==='ps'||l==='ckb')?'rtl':'ltr';","const DIR=l=>(l==='ur'||l==='ar'||l==='ps'||l==='ckb'||l==='fa')?'rtl':'ltr';")
open('index.html','w',encoding='utf-8').write(s)
print('wired2')
