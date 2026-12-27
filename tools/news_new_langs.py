#!/usr/bin/env python3
"""Adds the new interface languages to the 26 Talkhis news cards 20261227a..z (heading + line) in news.json and the inline copy of index.html. Idempotent."""
import json,re
NAT={'Azerbaijani':'Azərbaycanca','Uzbek':'Oʻzbekcha','Turkish':'Türkçe','Tamil':'தமிழ்','Swahili':'Kiswahili','Spanish':'Español','Somali':'Soomaali','Russian':'Русский','Roman Urdu':'Roman Urdu','Portuguese':'Português','Persian':'فارسی','Pashto':'پښتو','Nepali':'नेपाली','Malayalam':'മലയാളം','Malay':'Bahasa Melayu','Kurdish (Sorani)':'کوردی (سۆرانی)','Kurdish (Kurmanji)':'Kurdî (Kurmancî)','Kazakh':'Қазақша','Indonesian':'Bahasa Indonesia','Hausa':'Hausa','German':'Deutsch','French':'Français','Dutch':'Nederlands','Chinese':'中文','Bosnian':'Bosanski','Albanian':'Shqip'}
LAT='Dr. Muhammad Abdullah al-Azami (known as ad-Diya’)'
# code: (heading with {L}, book name, "(16,552 hadith)" noun, translation-by, author label, author)
T={
'ne':('नयाँ किताब: {L} अनुवाद','तल्ख़ीस अल-जामिउल कामिल','हदीस','अनुवाद: तुरास ख़ैरुल क़ुरून','लेखक','डा. मुहम्मद अब्दुल्लाह अल-आज़मी (अज़-ज़िया नामले परिचित)'),
'rur':('Nayi kutub: {L} tarjuma','Talkhis al-Jami al-Kamil','ahadees','tarjuma: Turath Khair Al-Quroon','Tasneef','Dr. Muhammad Abdullah al-Azami (al-maroof ad-Diya)'),
'ta':('புதிய நூல்கள்: {L} மொழிபெயர்ப்பு','தல்கீஸ் அல்-ஜாமிஉல் காமில்','ஹதீஸ்கள்','மொழிபெயர்ப்பு: துராஸ் கைருல் குரூன்','ஆசிரியர்','டாக்டர் முஹம்மது அப்துல்லாஹ் அல்-அஃழமீ (அள்-ளியா என அறியப்படுபவர்)'),
'id':('Buku baru: terjemahan {L}','Talkhis al-Jami al-Kamil','hadis','terjemahan oleh Turath Khair Al-Quroon','Penulis',LAT),
'tr':('Yeni kitaplar: {L} çeviri','Telhîs el-Câmiü’l-Kâmil','hadis','çeviri: Turath Khair Al-Quroon','Yazar',LAT),
'de':('Neue Bücher: Übersetzung auf {L}','Talkhis al-Jami al-Kamil','Hadithe','Übersetzung von Turath Khair Al-Quroon','Autor',LAT),
'bs':('Nove knjige: prijevod na {L}','Talkhis al-Jami al-Kamil','hadisa','prijevod: Turath Khair Al-Quroon','Autor',LAT),
'es':('Libros nuevos: traducción al {L}','Talkhis al-Yami al-Kamil','hadices','traducción de Turath Khair Al-Quroon','Autor',LAT),
'pt':('Livros novos: tradução para {L}','Talkhis al-Jami al-Kamil','hadiths','tradução de Turath Khair Al-Quroon','Autor',LAT),
'ru':('Новые книги: перевод — {L}','Талхис аль-Джами аль-Камиль','хадисов','перевод: Turath Khair Al-Quroon','Автор','Д-р Мухаммад Абдуллах аль-Азами (известный как ад-Дийа’)'),
'fa':('کتاب‌های تازه: ترجمه {L}','تلخیص الجامع الکامل','حدیث','ترجمه از تراث خیر القرون','مؤلف','دکتر محمد عبدالله اعظمی (معروف به الضیاء)'),
'sw':('Vitabu vipya: tafsiri ya {L}','Talkhis al-Jami al-Kamil','hadithi','tafsiri na Turath Khair Al-Quroon','Mwandishi',LAT),
'ms':('Buku baharu: terjemahan {L}','Talkhis al-Jami al-Kamil','hadis','terjemahan oleh Turath Khair Al-Quroon','Pengarang',LAT),
'uz':('Yangi kitoblar: {L} tarjima','Talxis al-Jomiʼ al-Komil','hadis','tarjima: Turath Khair Al-Quroon','Muallif',LAT),
'ps':('نوي کتابونه: {L} ژباړه','تلخیص الجامع الکامل','حدیثونه','ژباړه د تراث خیر القرون لخوا','لیکوال','ډاکټر محمد عبدالله اعظمي (چې الضیاء ورته وايي)')}
def one(card):
    en=card['t']['en'].split(': ',1)[1].replace(' translation','')
    L=NAT[en]
    for u,(h,b,hd,tb,al,au) in T.items():
        card['t'][u]=h.replace('{L}',L)
        card['i'][u]=['%s (16,552 %s) %s\n{%s: %s}'%(b,hd,tb,al,au)]
s=open('news.json',encoding='utf-8').read();n=json.loads(s)
for c in n:
    if c['id'].startswith('20261227'): one(c)
open('news.json','w',encoding='utf-8').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
# inline copy: one card per line
h=open('index.html',encoding='utf-8').read().split('\n');k=0
for j,l in enumerate(h):
    m=re.match(r'^(\s*)(\{"id":"20261227[a-z]".*\})(,?)\s*$',l)
    if m:
        c=json.loads(m.group(2));one(c);h[j]=m.group(1)+json.dumps(c,ensure_ascii=False,separators=(',',':'))+m.group(3);k+=1
open('index.html','w',encoding='utf-8').write('\n'.join(h));print('cards',k)
