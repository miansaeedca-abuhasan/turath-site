import json
p='index.html';s=open(p,encoding='utf8').read()
if 'SZY' in s: raise SystemExit('done')
# Square, Portrait, Story, Wide, Madinah, Kaaba, Sunset mosque, Night mosque, Snow, Rain, Desert, Meadow, Lake, Sea, Stars
D={
'ne':'वर्ग|ठाडो|स्टोरी|फराकिलो|मदीना|बैतुल्लाह|सूर्यास्तको मस्जिद|रातको मस्जिद|हिमपात|वर्षा|मरुभूमि|हरियो मैदान|ताल|समुद्र|ताराहरू',
'rur':'Muraba|Amoodi|Story|Afqi|Madina|Baitullah|Ghuroob ki masjid|Raat ki masjid|Barfbari|Barish|Registan|Sabza zaar|Jheel|Samandar|Sitare',
'ta':'சதுரம்|நிற்கை|ஸ்டோரி|அகலம்|மதீனா|கஅபா|மாலை மஸ்ஜித்|இரவு மஸ்ஜித்|பனிப்பொழிவு|மழை|பாலைவனம்|புல்வெளி|ஏரி|கடல்|நட்சத்திரங்கள்',
'id':'Persegi|Potret|Story|Lebar|Madinah|Kakbah|Masjid saat senja|Masjid di malam hari|Salju turun|Hujan|Gurun|Padang rumput|Danau|Laut|Bintang',
'tr':'Kare|Dikey|Hikâye|Yatay|Medine|Kâbe|Gün batımında cami|Geceleyin cami|Kar yağışı|Yağmur|Çöl|Çayır|Göl|Deniz|Yıldızlar',
'de':'Quadrat|Hochformat|Story|Querformat|Medina|Kaaba|Moschee bei Sonnenuntergang|Moschee bei Nacht|Schneefall|Regen|Wüste|Wiese|See|Meer|Sterne',
'bs':'Kvadrat|Uspravno|Story|Široko|Medina|Kaba|Džamija u sumrak|Džamija noću|Snijeg|Kiša|Pustinja|Livada|Jezero|More|Zvijezde',
'es':'Cuadrado|Vertical|Historia|Horizontal|Medina|La Kaaba|Mezquita al atardecer|Mezquita de noche|Nevada|Lluvia|Desierto|Prado|Lago|Mar|Estrellas',
'pt':'Quadrado|Retrato|Story|Paisagem|Medina|Caaba|Mesquita ao pôr do sol|Mesquita à noite|Nevasca|Chuva|Deserto|Prado|Lago|Mar|Estrelas',
'ru':'Квадрат|Вертикальный|История|Горизонтальный|Медина|Кааба|Мечеть на закате|Мечеть ночью|Снегопад|Дождь|Пустыня|Луг|Озеро|Море|Звёзды',
'fa':'مربع|عمودی|استوری|افقی|مدینه|کعبه|مسجد در غروب|مسجد در شب|بارش برف|باران|بیابان|چمنزار|دریاچه|دریا|ستارگان',
'sw':'Mraba|Wima|Hadithi|Mlalo|Madina|Al-Kaaba|Msikiti wakati wa machweo|Msikiti usiku|Theluji|Mvua|Jangwa|Malisho|Ziwa|Bahari|Nyota',
'ms':'Segi empat sama|Potret|Cerita|Lebar|Madinah|Kaabah|Masjid ketika matahari terbenam|Masjid pada waktu malam|Salji turun|Hujan|Padang pasir|Padang rumput|Tasik|Laut|Bintang',
'uz':'Kvadrat|Tik|Hikoya|Keng|Madina|Ka’ba|Quyosh botganda masjid|Tunda masjid|Qor yog‘ishi|Yomg‘ir|Sahro|Yaylov|Ko‘l|Dengiz|Yulduzlar',
'ps':'مربع|عمودي|کیسه|افقي|مدینه|کعبه|د لمر لوېدو جومات|د شپې جومات|واوره|باران|صحرا|شنه میدان|جهيل|سمندر|ستورې',
'pa':'ਵਰਗ|ਖੜ੍ਹਵਾਂ|ਸਟੋਰੀ|ਚੌੜਾ|ਮਦੀਨਾ|ਕਾਬਾ|ਸੂਰਜ ਛਿਪਣ ਵੇਲੇ ਮਸਜਿਦ|ਰਾਤ ਦੀ ਮਸਜਿਦ|ਬਰਫ਼ਬਾਰੀ|ਮੀਂਹ|ਮਾਰੂਥਲ|ਹਰਾ ਮੈਦਾਨ|ਝੀਲ|ਸਮੁੰਦਰ|ਤਾਰੇ',
'it':'Quadrato|Verticale|Storia|Orizzontale|Medina|Kaaba|Moschea al tramonto|Moschea di notte|Nevicata|Pioggia|Deserto|Prato|Lago|Mare|Stelle',
'nl':'Vierkant|Staand|Story|Breed|Medina|Kaaba|Moskee bij zonsondergang|Moskee bij nacht|Sneeuwval|Regen|Woestijn|Weide|Meer|Zee|Sterren',
'ja':'正方形|縦長|ストーリー|横長|メディナ|カーバ神殿|夕暮れのモスク|夜のモスク|降雪|雨|砂漠|草原|湖|海|星空',
'zh':'方形|竖版|快拍|横版|麦地那|天房|日落时的清真寺|夜晚的清真寺|降雪|下雨|沙漠|草地|湖泊|大海|星空',
'ko':'정사각형|세로형|스토리|가로형|메디나|카바|해질녘의 모스크|밤의 모스크|눈 내리는 풍경|비|사막|초원|호수|바다|별',
'vi':'Vuông|Dọc|Tin|Ngang|Madinah|Kaaba|Nhà thờ Hồi giáo lúc hoàng hôn|Nhà thờ Hồi giáo ban đêm|Tuyết rơi|Mưa|Sa mạc|Đồng cỏ|Hồ|Biển|Sao',
'th':'จัตุรัส|แนวตั้ง|สตอรี่|แนวนอน|มะดีนะฮ์|กะอ์บะฮ์|มัสยิดยามอาทิตย์ตก|มัสยิดยามค่ำคืน|หิมะตก|ฝนตก|ทะเลทราย|ทุ่งหญ้า|ทะเลสาบ|ทะเล|ดวงดาว',
'az':'Kvadrat|Şaquli|Hekayə|Üfüqi|Mədinə|Kəbə|Gün batanda məscid|Gecə məscid|Qar yağışı|Yağış|Səhra|Çəmən|Göl|Dəniz|Ulduzlar',
'kk':'Шаршы|Тік|Стори|Көлденең|Мәдина|Қағба|Күн батқандағы мешіт|Түнгі мешіт|Қар жауу|Жаңбыр|Шөл|Шалғын|Көл|Теңіз|Жұлдыздар',
'sq':'Katror|Vertikal|Story|Horizontal|Medina|Qabeja|Xhamia në perëndim të diellit|Xhamia natën|Reshje bore|Shi|Shkretëtirë|Livadh|Liqen|Det|Yjet',
'fil':'Parisukat|Patayo|Story|Pahalang|Madinah|Kaaba|Moske sa paglubog ng araw|Moske sa gabi|Pagbagsak ng niyebe|Ulan|Disyerto|Parang|Lawa|Dagat|Mga bituin',
'tg':'Мураббаъ|Амудӣ|Ҳикоя|Уфуқӣ|Мадина|Каъба|Масҷид дар ғуруб|Масҷид дар шаб|Барфборӣ|Борон|Биёбон|Марғзор|Кӯл|Баҳр|Ситораҳо',
'so':'Isku-wada-siman|Taagan|Sheeko|Balaaran|Madiina|Kacbada|Masjid qorrax-dhac|Masjid habeenimo|Baraf da’aya|Roob|Lamadegaan|Daaq|Haro|Bad|Xiddigo',
'jv':'Persegi|Jejeg|Crita|Jembar|Madinah|Kabah|Masjid wektu sandyakala|Masjid ing wengi|Salju tiba|Udan|Pasir|Pategalan|Tlaga|Segara|Lintang',
'ha':'Murabba’i|Tsaye|Labari|Faɗi|Madina|Ka’aba|Masallaci lokacin faɗuwar rana|Masallaci da dare|Faɗuwar ƙanƙara|Ruwan sama|Hamada|Makiyaya|Tafki|Teku|Taurari',
'tt':'Квадрат|Вертикаль|Хикәя|Горизонталь|Мәдинә|Кәгъбә|Кояш баегандагы мәчет|Төнге мәчет|Кар яву|Яңгыр|Чүл|Болын|Күл|Диңгез|Йолдызлар',
'tk':'Inedördül|Dik|Hekaýa|Giň|Medine|Käbe|Güni ýaşanda metjit|Gije metjit|Gar ýagyşy|Ýagyş|Çöl|Çemenlik|Köl|Deňiz|Ýyldyzlar',
'kmr':'Çargoşe|Rast|Çîrok|Berfireh|Medîne|Kebe|Mizgeft di roavabûnê de|Mizgeft bi şev|Barîna berfê|Baran|Çol|Mêrg|Gol|Derya|Stêrk',
'ckb':'چوارگۆشە|ستوونی|ستۆری|ئاسۆیی|مەدینە|کەعبە|مزگەوت لە ئاوابوونی خۆر|مزگەوت لە شەودا|بارینی بەفر|باران|بیابان|لەوەڕگە|دەریاچە|دەریا|ئەستێرەکان',
'ug':'كۋادرات|تىك|ھېكايە|توغرىسىغا|مەدىنە|كەبە|كۈن پېتىشتىكى مەسچىت|كەچتىكى مەسچىت|قار ياغقان|يامغۇر|چۆل|ئوتلاق|كۆل|دېڭىز|يۇلتۇزلار',
'sd':'چورس|عمودي|ڪهاڻي|افقي|مدينو|ڪعبو|سج لهڻ مهل مسجد|رات جي مسجد|برفباري|برسات|ريگستان|چراگاهه|ڍنڍ|سمنڊ|تارا',
'ml':'സമചതുരം|ലംബം|സ്റ്റോറി|തിരശ്ചീനം|മദീന|കഅ്ബ|അസ്തമയത്തിലെ പള്ളി|രാത്രിയിലെ പള്ളി|മഞ്ഞുവീഴ്ച|മഴ|മരുഭൂമി|പുൽമേട്|തടാകം|കടൽ|നക്ഷത്രങ്ങൾ',
'mr':'चौरस|उभा|स्टोरी|आडवा|मदीना|काबा|सूर्यास्ताच्या वेळची मशीद|रात्रीची मशीद|हिमवर्षाव|पाऊस|वाळवंट|हिरवळ|तलाव|समुद्र|तारे',
'te':'చతురస్రం|నిలువు|స్టోరీ|అడ్డం|మదీనా|కాబా|సూర్యాస్తమయ మసీదు|రాత్రి మసీదు|మంచు కురవడం|వర్షం|ఎడారి|పచ్చిక|సరస్సు|సముద్రం|నక్షత్రాలు',
'kn':'ಚೌಕ|ಲಂಬ|ಸ್ಟೋರಿ|ಅಡ್ಡ|ಮದೀನಾ|ಕಅಬಾ|ಸೂರ್ಯಾಸ್ತದ ಮಸೀದಿ|ರಾತ್ರಿಯ ಮಸೀದಿ|ಹಿಮಪಾತ|ಮಳೆ|ಮರುಭೂಮಿ|ಹುಲ್ಲುಗಾವಲು|ಸರೋವರ|ಸಮುದ್ರ|ನಕ್ಷತ್ರಗಳು',
'as':'বৰ্গ|ওলোমা|ষ্ট’ৰি|বহল|মদীনা|কাবা|সন্ধিয়াৰ মছজিদ|ৰাতিৰ মছজিদ|বৰফ পৰা|বৰষুণ|মৰুভূমি|তৃণভূমি|হ্ৰদ|সাগৰ|তৰা',
'my':'စတုရန်း|ဒေါင်လိုက်|ဇာတ်လမ်း|ကျယ်|မဒီနာ|ကအ်ဗာ|နေဝင်ချိန် ဗလီ|ညဘက် ဗလီ|ဆီးနှင်းကျခြင်း|မိုး|သဲကန္တာရ|မြက်ခင်းပြင်|ကန်|ပင်လယ်|ကြယ်များ',
'si':'සමචතුරස්‍ර|සිරස්|කතාව|පළල|මදීනා|කඅබා|හිරු බැස යන වේලාවේ පල්ලිය|රාත්‍රියේ පල්ලිය|හිම වැටීම|වැස්ස|කාන්තාරය|තණ බිම|වැව|මුහුද|තාරකා',
'wo':'Kare|Jàpp|Léeb|Yaatu|Madiina|Kaaba|Jàmbuur ci jant bu so|Jàmbuur ci guddi|Niir bu weex|Taw|Gox bu ëmb ndox|Ñaxu|Gaal|Géej|Biddiiw',
'ce':'Квадрат|Хьалха|Дувцар|Шуьйра|Мадина|Кяъба|Малх чубузуш маьждиг|Буса маьждиг|Ло йогӀу|Догӏа|Аренаш|Хаш|Хӏорд|Хӏорд|Седарш',
}
K=['sq','pt','st','ls']; SC=['madinah','kaaba','sunset','night','snow','rain','desert','meadow','lake','sea','stars']
SZ={};SCN={k:{} for k in SC}
for l,v in D.items():
    a=v.split('|'); assert len(a)==15,(l,len(a))
    SZ[l]=dict(zip(K,a[:4])); 
    for k,x in zip(SC,a[4:]): SCN[k][l]=x
a="  const LNX = {"
assert s.count(a)==1
blk="  const SZY = "+json.dumps(SZ,ensure_ascii=False)+";   // size names for the other interface languages (own translations)\n  for (const l in SZY) if (!SZX[l]) SZX[l] = Object.fromEntries(SIZES.map(z => [z.k, [SZY[l][z.k], z.hint.en]]));\n"
s=s.replace(a,blk+a)
# scenes: merge into SCN after its definition
b="  const SCN = {   // picture names"
assert s.count(b)==1
i=s.index(b); j=s.index("\n  };",i)
merge="\n  const SCY = "+json.dumps(SCN,ensure_ascii=False)+";\n  for (const k in SCY) Object.assign(SCN[k], SCY[k]);"
s=s[:j+5]+merge+s[j+5:]
open(p,'w',encoding='utf8').write(s)
