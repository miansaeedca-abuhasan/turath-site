#!/usr/bin/env python3
"""Install prompts / update bar for the new interface languages (27-12-2026). Run ONCE (marker /*NEWINST*/)."""
import json,re
T={ # GP, IP, DP, DH(3), PM, M
'ne':None,
'rur':(['App install karen','Hasil karen'],['Home Screen mein shamil karen','iPhone'],['Computer par install karen','Desktop'],
 ['Chrome ya Edge mein: address bar ke daayen taraf install ka nishan dabayen, phir «Install» chunen.','Safari (Mac) mein: File menu se «Add to Dock» chunen.','Firefox ye sahulat nahin deta; site ko Chrome ya Edge mein kholen.'],
 ['App ki tarah istemal karen: jaldi khulti hai aur aasani rehti hai.','Baad mein'],['Update aa gayi hai: nai kutub aur behtariyan dekhne ke liye refresh karen','Refresh karen']),
'ta':(['செயலியை நிறுவுங்கள்','கிடைக்கிறது'],['முகப்புத் திரையில் சேர்க்கவும்','ஐபோன்'],['கணினியில் நிறுவுங்கள்','டெஸ்க்டாப்'],
 ['குரோம் அல்லது எட்ஜில்: முகவரிப் பட்டையின் வலப்புறம் உள்ள நிறுவல் குறியைத் தட்டி «Install» என்பதைத் தேர்ந்தெடுங்கள்.','சஃபாரியில் (மேக்): File மெனுவில் «Add to Dock» என்பதைத் தேர்ந்தெடுங்கள்.','பயர்பாக்ஸ் இதை ஆதரிக்காது; தளத்தை குரோம் அல்லது எட்ஜில் திறக்கவும்.'],
 ['செயலியாகப் பயன்படுத்துங்கள்: விரைவாகத் திறக்கும், எளிதாக இருக்கும்.','பிறகு'],['புதுப்பிப்பு உள்ளது: புதிய நூல்களையும் மேம்பாடுகளையும் பெற மீண்டும் ஏற்றுங்கள்','மீண்டும் ஏற்று']),
'id':(['Pasang aplikasi','Tersedia di'],['Tambahkan ke Layar Utama','iPhone'],['Pasang di komputer','Desktop'],
 ['Di Chrome atau Edge: klik ikon pasang di sisi kanan bilah alamat, lalu pilih «Pasang».','Di Safari (Mac): pilih «Tambahkan ke Dock» dari menu File.','Firefox tidak mendukung ini; buka situs di Chrome atau Edge.'],
 ['Gunakan sebagai aplikasi: lebih cepat terbuka dan lebih mudah dipakai.','Nanti'],['Pembaruan tersedia: muat ulang untuk mendapatkan buku dan perbaikan baru','Muat ulang']),
'tr':(['Uygulamayı yükle','Şuradan edinin:'],['Ana Ekrana ekle','iPhone'],['Bilgisayara yükle','Masaüstü'],
 ['Chrome veya Edge’de: adres çubuğunun sağındaki yükle simgesine tıklayın, sonra «Yükle»yi seçin.','Safari’de (Mac): Dosya menüsünden «Dock’a Ekle»yi seçin.','Firefox bunu desteklemez; siteyi Chrome veya Edge’de açın.'],
 ['Uygulama gibi kullanın: daha hızlı açılır ve kullanımı kolaydır.','Şimdi değil'],['Güncelleme var: yeni kitapları ve iyileştirmeleri almak için yenileyin','Yenile']),
'de':(['App installieren','Erhältlich bei'],['Zum Home-Bildschirm hinzufügen','iPhone'],['Auf dem Computer installieren','Desktop'],
 ['In Chrome oder Edge: auf das Installieren-Symbol rechts in der Adressleiste klicken und «Installieren» wählen.','In Safari (Mac): im Menü «Ablage» «Zum Dock hinzufügen» wählen.','Firefox unterstützt das nicht; öffnen Sie die Seite in Chrome oder Edge.'],
 ['Als App nutzen: öffnet schneller und ist einfacher zu bedienen.','Nicht jetzt'],['Update verfügbar: Seite neu laden, um neue Bücher und Verbesserungen zu erhalten','Neu laden']),
'bs':(['Instaliraj aplikaciju','Dostupno na'],['Dodaj na početni ekran','iPhone'],['Instaliraj na računar','Desktop'],
 ['U Chromeu ili Edgeu: kliknite ikonu za instalaciju desno od adresne trake, pa odaberite «Instaliraj».','U Safariju (Mac): iz menija File odaberite «Add to Dock».','Firefox to ne podržava; otvorite stranicu u Chromeu ili Edgeu.'],
 ['Koristite kao aplikaciju: brže se otvara i lakše je za upotrebu.','Ne sada'],['Dostupno je ažuriranje: osvježite stranicu za nove knjige i poboljšanja','Osvježi']),
'es':(['Instalar la app','Disponible en'],['Añadir a la pantalla de inicio','iPhone'],['Instalar en el ordenador','Escritorio'],
 ['En Chrome o Edge: pulse el icono de instalación a la derecha de la barra de direcciones y elija «Instalar».','En Safari (Mac): elija «Añadir al Dock» en el menú Archivo.','Firefox no lo admite; abra el sitio en Chrome o Edge.'],
 ['Úsela como app: se abre más rápido y es más fácil de usar.','Ahora no'],['Hay una actualización: recargue para obtener los nuevos libros y mejoras','Recargar']),
'pt':(['Instalar o app','Disponível no'],['Adicionar ao ecrã inicial','iPhone'],['Instalar no computador','Desktop'],
 ['No Chrome ou Edge: clique no ícone de instalação à direita da barra de endereço e escolha «Instalar».','No Safari (Mac): escolha «Adicionar ao Dock» no menu Arquivo.','O Firefox não suporta isto; abra o site no Chrome ou Edge.'],
 ['Use como app: abre mais rápido e é mais fácil de usar.','Agora não'],['Há uma atualização: recarregue para obter os novos livros e melhorias','Recarregar']),
'ru':(['Установить приложение','Доступно в'],['Добавить на экран «Домой»','iPhone'],['Установить на компьютер','Компьютер'],
 ['В Chrome или Edge: нажмите значок установки справа в адресной строке и выберите «Установить».','В Safari (Mac): в меню «Файл» выберите «Добавить в Dock».','Firefox это не поддерживает; откройте сайт в Chrome или Edge.'],
 ['Пользуйтесь как приложением: открывается быстрее и удобнее.','Не сейчас'],['Доступно обновление: обновите страницу, чтобы получить новые книги и улучшения','Обновить']),
'fa':(['نصب برنامه','موجود در'],['افزودن به صفحه اصلی','آیفون'],['نصب روی رایانه','رایانه'],
 ['در کروم یا اج: روی نماد نصب در سمت راست نوار نشانی بزنید و «نصب» را برگزینید.','در سافاری (مک): از منوی فایل «افزودن به داک» را برگزینید.','فایرفاکس این را پشتیبانی نمی‌کند؛ سایت را در کروم یا اج باز کنید.'],
 ['مانند یک برنامه استفاده کنید: سریع‌تر باز می‌شود و استفاده‌اش آسان‌تر است.','بعداً'],['به‌روزرسانی موجود است: برای دریافت کتاب‌ها و بهبودهای تازه صفحه را بازآوری کنید','بازآوری']),
'sw':(['Sakinisha programu','Pata kwenye'],['Ongeza kwenye Skrini ya Nyumbani','iPhone'],['Sakinisha kwenye kompyuta','Eneo-kazi'],
 ['Kwenye Chrome au Edge: bonyeza alama ya kusakinisha upande wa kulia wa upau wa anwani, kisha chagua «Install».','Kwenye Safari (Mac): chagua «Add to Dock» kwenye menyu ya File.','Firefox haitumii hili; fungua tovuti kwenye Chrome au Edge.'],
 ['Itumie kama programu: inafunguka haraka na ni rahisi kutumia.','Baadaye'],['Sasisho linapatikana: pakia upya ili kupata vitabu na maboresho mapya','Pakia upya']),
'ms':(['Pasang aplikasi','Dapatkan di'],['Tambah ke Skrin Utama','iPhone'],['Pasang pada komputer','Desktop'],
 ['Dalam Chrome atau Edge: klik ikon pasang di sebelah kanan bar alamat, kemudian pilih «Pasang».','Dalam Safari (Mac): pilih «Add to Dock» daripada menu File.','Firefox tidak menyokongnya; buka laman web dalam Chrome atau Edge.'],
 ['Gunakan sebagai aplikasi: lebih cepat dibuka dan lebih mudah digunakan.','Bukan sekarang'],['Kemas kini tersedia: muat semula untuk mendapatkan buku dan penambahbaikan baharu','Muat semula']),
'uz':(['Ilovani oʻrnatish','Mana bu yerda:'],['Bosh ekranga qoʻshish','iPhone'],['Kompyuterga oʻrnatish','Desktop'],
 ['Chrome yoki Edge’da: manzil satrining oʻng tomonidagi oʻrnatish belgisini bosing va «Install»ni tanlang.','Safari’da (Mac): File menyusidan «Add to Dock»ni tanlang.','Firefox buni qoʻllamaydi; saytni Chrome yoki Edge’da oching.'],
 ['Ilova sifatida foydalaning: tezroq ochiladi va qulayroq.','Hozir emas'],['Yangilanish bor: yangi kitoblar va yaxshilanishlarni olish uchun sahifani yangilang','Yangilash']),
'ps':(['اپ نصب کړئ','شتون لري په'],['کور سکرین ته اضافه کړئ','آیفون'],['په کمپیوټر نصب کړئ','ډیسټاپ'],
 ['په کروم یا اېج کې: د پتې بار ښي لوري ته د نصبولو نښه ټک کړئ، بیا «Install» وټاکئ.','په سفاري (مک) کې: له فایل مېنو څخه «Add to Dock» وټاکئ.','فایرفاکس دا نه ملاتړ کوي؛ سایټ په کروم یا اېج کې پرانیزئ.'],
 ['د اپ په توګه یې وکاروئ: ژر پرانیستل کېږي او کارول یې اسانه دي.','وروسته'],['تازه کول شته: نوي کتابونه او ښه والی ترلاسه کولو لپاره بیا بار کړئ','بیا بار کړئ'])}
T['ne']=(['एप इन्स्टल गर्नुहोस्','उपलब्ध छ'],['होम स्क्रिनमा थप्नुहोस्','आईफोन'],None,
 ['क्रोम वा एजमा: ठेगाना पट्टीको दायाँ इन्स्टल आइकन थिचेर «Install» छान्नुहोस्।','सफारी (म्याक) मा: फाइल मेनुबाट «Add to Dock» छान्नुहोस्।','फायरफक्सले यो समर्थन गर्दैन; साइट क्रोम वा एजमा खोल्नुहोस्।'],None,['अपडेट उपलब्ध छ: नयाँ किताब र सुधार पाउन रिफ्रेस गर्नुहोस्','रिफ्रेस गर्नुहोस्'])
s=open('index.html',encoding='utf-8').read()
assert '/*NEWINST*/' not in s
def addto(name,idx):
    global s
    m=re.search(r"(const %s=\{.*?)(\};\n)"%name,s,re.S);assert m,name
    body=m.group(1)
    for u,t in T.items():
        if t[idx] is None: continue
        v=t[idx]
        body+=",%s:%s"%(u,json.dumps(v,ensure_ascii=False,separators=(',',':')))
    s=s[:m.start()]+body+m.group(2)+s[m.end():]
for n,i in [('GP',0),('IP',1),('DP',2),('DH',3),('PM',4)]: addto(n,i)
# update bar
k="fr:['Une mise à jour est disponible : actualisez pour obtenir les nouveaux livres et améliorations','Actualiser']}[ui]"
assert s.count(k)==1
add=''.join(",%s:%s"%(u,json.dumps(t[5],ensure_ascii=False,separators=(',',':'))) for u,t in T.items())
s=s.replace(k,k.replace("]}[ui]","]"+add+"}[ui]")+"/*NEWINST*/")
open('index.html','w',encoding='utf-8').write(s);print('ok')
