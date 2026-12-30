import re,json
p='index.html';s=open(p,encoding='utf8').read()
if 'TXTX' in s: raise SystemExit('done')
# order: title,size,content,bg,share,save,close,working,saved,fail
D={
'ne':['पोस्टर बनाउनुहोस्','आकार','पाठ','पृष्ठभूमि','सेयर','तस्बिर सुरक्षित गर्नुहोस्','बन्द गर्नुहोस्','तयार हुँदैछ…','तस्बिर सुरक्षित भयो','तस्बिर बनाउन सकिएन'],
'rur':['Poster banayen','Size','Matn','Background','Share','Tasveer mehfooz karen','Band karen','Tayyar ho raha hai…','Tasveer mehfooz ho gayi','Tasveer nahi ban saki'],
'ta':['போஸ்டர் உருவாக்கு','அளவு','உரை','பின்னணி','பகிர்','படத்தைச் சேமி','மூடு','தயாராகிறது…','படம் சேமிக்கப்பட்டது','படத்தை உருவாக்க முடியவில்லை'],
'id':['Buat poster','Ukuran','Teks','Latar belakang','Bagikan','Simpan gambar','Tutup','Menyiapkan…','Gambar disimpan','Gagal membuat gambar'],
'tr':['Poster oluştur','Boyut','Metin','Arka plan','Paylaş','Resmi kaydet','Kapat','Hazırlanıyor…','Resim kaydedildi','Resim oluşturulamadı'],
'de':['Poster erstellen','Größe','Text','Hintergrund','Teilen','Bild speichern','Schließen','Wird vorbereitet…','Bild gespeichert','Bild konnte nicht erstellt werden'],
'bs':['Napravi poster','Veličina','Tekst','Pozadina','Podijeli','Sačuvaj sliku','Zatvori','Priprema se…','Slika sačuvana','Slika se nije mogla napraviti'],
'es':['Crear póster','Tamaño','Texto','Fondo','Compartir','Guardar imagen','Cerrar','Preparando…','Imagen guardada','No se pudo crear la imagen'],
'pt':['Criar pôster','Tamanho','Texto','Fundo','Compartilhar','Salvar imagem','Fechar','Preparando…','Imagem salva','Não foi possível criar a imagem'],
'ru':['Создать постер','Размер','Текст','Фон','Поделиться','Сохранить изображение','Закрыть','Подготовка…','Изображение сохранено','Не удалось создать изображение'],
'fa':['ساخت پوستر','اندازه','متن','پس‌زمینه','اشتراک‌گذاری','ذخیرهٔ تصویر','بستن','در حال آماده‌سازی…','تصویر ذخیره شد','ساخت تصویر ممکن نشد'],
'sw':['Tengeneza bango','Ukubwa','Maandishi','Mandharinyuma','Shiriki','Hifadhi picha','Funga','Inaandaliwa…','Picha imehifadhiwa','Imeshindwa kutengeneza picha'],
'ms':['Buat poster','Saiz','Teks','Latar belakang','Kongsi','Simpan gambar','Tutup','Sedang disediakan…','Gambar disimpan','Gagal membuat gambar'],
'uz':['Poster yaratish','Hajmi','Matn','Fon','Ulashish','Rasmni saqlash','Yopish','Tayyorlanmoqda…','Rasm saqlandi','Rasm yaratib bo‘lmadi'],
'ps':['پوسټر جوړ کړئ','اندازه','متن','شاليد','شریکول','انځور خوندي کړئ','بندول','چمتو کیږي…','انځور خوندي شو','انځور جوړ نشو'],
'pa':['ਪੋਸਟਰ ਬਣਾਓ','ਆਕਾਰ','ਪਾਠ','ਪਿਛੋਕੜ','ਸਾਂਝਾ ਕਰੋ','ਤਸਵੀਰ ਸੰਭਾਲੋ','ਬੰਦ ਕਰੋ','ਤਿਆਰ ਹੋ ਰਿਹਾ ਹੈ…','ਤਸਵੀਰ ਸੰਭਾਲੀ ਗਈ','ਤਸਵੀਰ ਨਹੀਂ ਬਣ ਸਕੀ'],
'it':['Crea poster','Dimensione','Testo','Sfondo','Condividi','Salva immagine','Chiudi','Preparazione…','Immagine salvata','Impossibile creare l’immagine'],
'nl':['Poster maken','Formaat','Tekst','Achtergrond','Delen','Afbeelding opslaan','Sluiten','Voorbereiden…','Afbeelding opgeslagen','Afbeelding maken mislukt'],
'ja':['ポスターを作る','サイズ','本文','背景','共有','画像を保存','閉じる','準備中…','画像を保存しました','画像を作成できませんでした'],
'zh':['制作海报','尺寸','文本','背景','分享','保存图片','关闭','正在准备…','图片已保存','无法生成图片'],
'ko':['포스터 만들기','크기','본문','배경','공유','이미지 저장','닫기','준비 중…','이미지를 저장했습니다','이미지를 만들 수 없습니다'],
'vi':['Tạo áp phích','Kích thước','Nội dung','Nền','Chia sẻ','Lưu ảnh','Đóng','Đang chuẩn bị…','Đã lưu ảnh','Không thể tạo ảnh'],
'th':['สร้างโปสเตอร์','ขนาด','ข้อความ','พื้นหลัง','แชร์','บันทึกภาพ','ปิด','กำลังเตรียม…','บันทึกภาพแล้ว','สร้างภาพไม่ได้'],
'az':['Poster yarat','Ölçü','Mətn','Fon','Paylaş','Şəkli saxla','Bağla','Hazırlanır…','Şəkil saxlandı','Şəkil yaradıla bilmədi'],
'kk':['Постер жасау','Өлшемі','Мәтін','Фон','Бөлісу','Суретті сақтау','Жабу','Дайындалуда…','Сурет сақталды','Суретті жасау мүмкін болмады'],
'sq':['Krijo poster','Madhësia','Teksti','Sfondi','Ndaj','Ruaj imazhin','Mbyll','Po përgatitet…','Imazhi u ruajt','Imazhi nuk u krijua'],
'fil':['Gumawa ng poster','Laki','Teksto','Background','Ibahagi','I-save ang larawan','Isara','Inihahanda…','Na-save ang larawan','Hindi magawa ang larawan'],
'tg':['Сохтани плакат','Андоза','Матн','Замина','Мубодила','Захираи тасвир','Пӯшидан','Тайёр шуда истодааст…','Тасвир захира шуд','Тасвир сохта нашуд'],
'so':['Samee boostar','Cabbir','Qoraal','Gadaal','La wadaag','Keydi sawirka','Xir','Waa la diyaarinayaa…','Sawirka waa la keydiyay','Sawirka lama samayn karin'],
'jv':['Gawe poster','Ukuran','Teks','Latar','Bagekake','Simpen gambar','Tutup','Disiapake…','Gambar kasimpen','Gambar ora bisa digawe'],
'ha':['Ƙirƙiri fosta','Girma','Rubutu','Bango','Raba','Ajiye hoto','Rufe','Ana shiryawa…','An ajiye hoton','Ba a iya ƙirƙirar hoton ba'],
'tt':['Плакат ясау','Зурлык','Текст','Фон','Бүлешү','Рәсемне саклау','Ябу','Әзерләнә…','Рәсем сакланды','Рәсемне ясап булмады'],
'tk':['Plakat döret','Ölçeg','Tekst','Fon','Paýlaş','Suraty sakla','Ýap','Taýýarlanýar…','Surat saklandy','Surat döredip bolmady'],
'kmr':['Poster çêke','Mezinahî','Nivîs','Paşxane','Parve bike','Wêneyê tomar bike','Bigire','Tê amadekirin…','Wêne hate tomarkirin','Wêne nehat çêkirin'],
'ckb':['پۆستەر دروست بکە','قەبارە','دەق','پاشبنەما','بڵاوکردنەوە','وێنە پاشەکەوت بکە','داخستن','ئامادە دەکرێت…','وێنە پاشەکەوت کرا','وێنە دروست نەکرا'],
'ug':['پوستېر ياساش','چوڭلۇقى','تېكىست','تەگلىك','ھەمبەھىرلەش','رەسىمنى ساقلاش','تاقاش','تەييارلىنىۋاتىدۇ…','رەسىم ساقلاندى','رەسىم ياسىيالمىدى'],
'sd':['پوسٽر ٺاهيو','سائيز','متن','پس منظر','شيئر ڪريو','تصوير محفوظ ڪريو','بند ڪريو','تيار ٿي رهيو آهي…','تصوير محفوظ ٿي وئي','تصوير ٺاهي نه سگهيو'],
'ml':['പോസ്റ്റർ ഉണ്ടാക്കുക','വലിപ്പം','വാചകം','പശ്ചാത്തലം','പങ്കിടുക','ചിത്രം സേവ് ചെയ്യുക','അടയ്ക്കുക','തയ്യാറാക്കുന്നു…','ചിത്രം സേവ് ചെയ്തു','ചിത്രം ഉണ്ടാക്കാൻ കഴിഞ്ഞില്ല'],
'mr':['पोस्टर बनवा','आकार','मजकूर','पार्श्वभूमी','शेअर करा','चित्र जतन करा','बंद करा','तयार होत आहे…','चित्र जतन झाले','चित्र तयार करता आले नाही'],
'te':['పోస్టర్ తయారుచేయండి','పరిమాణం','పాఠ్యం','నేపథ్యం','షేర్ చేయండి','చిత్రాన్ని సేవ్ చేయండి','మూసివేయండి','సిద్ధమవుతోంది…','చిత్రం సేవ్ అయింది','చిత్రాన్ని తయారుచేయలేకపోయాం'],
'kn':['ಪೋಸ್ಟರ್ ಮಾಡಿ','ಗಾತ್ರ','ಪಠ್ಯ','ಹಿನ್ನೆಲೆ','ಹಂಚಿ','ಚಿತ್ರ ಉಳಿಸಿ','ಮುಚ್ಚಿ','ಸಿದ್ಧವಾಗುತ್ತಿದೆ…','ಚಿತ್ರ ಉಳಿಸಲಾಗಿದೆ','ಚಿತ್ರ ರಚಿಸಲಾಗಲಿಲ್ಲ'],
'as':['পোষ্টাৰ বনাওক','আকাৰ','পাঠ','পটভূমি','শ্বেয়াৰ কৰক','ছবি সংৰক্ষণ কৰক','বন্ধ কৰক','সাজু হৈ আছে…','ছবি সংৰক্ষিত হ’ল','ছবি বনাব পৰা নগ’ল'],
'my':['ပိုစတာ ပြုလုပ်ပါ','အရွယ်အစား','စာသား','နောက်ခံ','မျှဝေပါ','ပုံသိမ်းပါ','ပိတ်ပါ','ပြင်ဆင်နေသည်…','ပုံကို သိမ်းပြီးပါပြီ','ပုံ ပြုလုပ်၍မရပါ'],
'si':['පෝස්ටරයක් සාදන්න','ප්‍රමාණය','පෙළ','පසුබිම','බෙදාගන්න','රූපය සුරකින්න','වසන්න','සූදානම් වෙමින්…','රූපය සුරැකිණි','රූපය සෑදිය නොහැකි විය'],
'wo':['Defar poster','Ñaar','Bind','Gannaaw','Joxe','Denc nataal bi','Tëj','Di waajal…','Nataal bi dencu na','Nataal bi manul a defar'],
'ce':['Плакат кхоллар','Йоллу','Йоза','Тӏехьа','Дагардан','Сурт ларъян','Д1аязъян','Кечдеш ду…','Сурт ларйина','Сурт кхоллалур дац'],
}
K=['title','size','content','bg','share','save','close','working','saved','fail']
out=[]
for l,v in D.items():
    assert len(v)==10,l
    out.append("    %s: %s"%(l,json.dumps(dict(zip(K,v)),ensure_ascii=False)))
blk="  const TXTX = {   // poster texts for the other interface languages (own translations, not native-reviewed); missing keys fall back to English\n"+",\n".join(out)+"\n  };\n  for (const l in TXTX) TXT[l] = Object.assign({}, TXT.en, TXTX[l], {ar: TXT.en.ar, pre: ''});\n"
a="  const SZX = {   // size names"
assert s.count(a)==1
s=s.replace(a,blk+a)
open(p,'w',encoding='utf8').write(s)
