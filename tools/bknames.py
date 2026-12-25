# per-language names of translated books and their authors (owner 25-12-2026): every UI language shows the translated books in its own words
import json
L=['bn','fr','rur','ta','id','tr','de','bs']
def t(s): return s.split('|')
N={
'adab':'আল-আদাবুল মুফরাদ|Al-Adab al-Mufrad|Al-Adab ul-Mufrad|அல்-அதபுல் முஃப்ரத்|Al-Adabul Mufrad|El-Edebü’l-Müfred|Al-Adab al-Mufrad|El-Edebu’l-Mufred',
'bukhari':'সহীহ বুখারী|Sahih al-Boukhari|Sahih Bukhari|ஸஹீஹ் புகாரீ|Shahih al-Bukhari|Sahîh-i Buhârî|Sahih al-Buchari|Sahih el-Buhari',
'muslim':'সহীহ মুসলিম (তুর্কি সংস্করণ)|Sahih Mouslim (édition turque)|Sahih Muslim (Turki nuskha)|ஸஹீஹ் முஸ்லிம் (துருக்கிய பதிப்பு)|Shahih Muslim (edisi Turki)|Sahîh-i Müslim (Türkiye baskısı)|Sahih Muslim (türkische Ausgabe)|Sahih Muslim (tursko izdanje)',
'abudawud':'সুনান আবূ দাঊদ|Sunan d’Abou Dawoud|Sunan Abu Dawood|ஸுனன் அபூ தாவூத்|Sunan Abu Dawud|Ebû Dâvûd Sünen’i|Sunan Abu Dawud|Sunen Ebu Davuda',
'tirmidhi':'জামে তিরমিযী|Jami’ at-Tirmidhi|Jami Tirmizi|ஜாமிஉத் திர்மிதீ|Jami’ at-Tirmidzi|Tirmizî Câmi’i|Dschami’ at-Tirmidhi|Džami’ et-Tirmizi',
'shamail':'শামায়েলে তিরমিযী|Ash-Shama’il al-Muhammadiyya|Shamail Tirmizi|ஷமாயில் திர்மிதீ|Asy-Syama’il al-Muhammadiyah|Şemâil-i Muhammediyye|Asch-Schama’il al-Muhammadiyya|Eš-Šamail el-Muhammedijje',
'nasai':'সুনান নাসাঈ|Sunan an-Nasa’i|Sunan Nasai|ஸுனன் நஸாயீ|Sunan an-Nasa’i|Nesâî Sünen’i|Sunan an-Nasa’i|Sunen en-Nesai',
'ibnmajah':'সুনান ইবনু মাজাহ|Sunan Ibn Majah|Sunan Ibn Majah|ஸுனன் இப்னு மாஜா|Sunan Ibnu Majah|İbn Mâce Sünen’i|Sunan Ibn Madscha|Sunen Ibn Madže',
'malik':'মুওয়াত্তা ইমাম মালিক|Al-Muwatta de l’imam Malik|Muwatta Imam Malik|முவத்தா இமாம் மாலிக்|Al-Muwatha’ Imam Malik|Muvatta (İmam Mâlik)|Al-Muwatta’ von Imam Malik|El-Muvetta imama Malika',
'tayalisi':'মুসনাদ আবূ দাঊদ তায়ালিসী|Musnad d’at-Tayalisi|Musnad Abu Dawood Tayalisi|முஸ்னத் அபூ தாவூத் தயாலிசீ|Musnad at-Thayalisi|Tayâlisî Müsned’i|Musnad at-Tayalisi|Musned et-Tajalisija',
'humaydi':'মুসনাদুল হুমাইদী|Musnad al-Humaydi|Musnad al-Humaidi|முஸ்னதுல் ஹுமைதீ|Musnad al-Humaidi|Humeydî Müsned’i|Musnad al-Humaydi|Musned el-Humejdija',
'sh13170':'আল-মুনতাখাব মিন মুসনাদি আব্দ ইবনি হুমাইদ|Al-Muntakhab min Musnad Abd ibn Humayd|Al-Muntakhab min Musnad Abd bin Humaid|அல்-முன்தகப் மின் முஸ்னத் அப்து இப்னு ஹுமைத்|Al-Muntakhab min Musnad Abd bin Humaid|Abd b. Humeyd Müsned’inden Seçmeler|Al-Muntakhab aus dem Musnad von Abd ibn Humaid|El-Muntehab iz Musneda Abda ibn Humejda',
'sh13071':'আল-মুনতাকা (ইবনুল জারূদ)|Al-Muntaqa (Ibn al-Jarud)|Al-Muntaqa (Ibn Jarood)|அல்-முன்தகா (இப்னுல் ஜாரூத்)|Al-Muntaqa (Ibnul Jarud)|El-Müntekâ (İbnü’l-Cârûd)|Al-Muntaqa (Ibn al-Dscharud)|El-Muntekā (Ibn el-Džarud)',
'riyad':'রিয়াদুস সালিহীন|Riyad as-Salihin|Riyaz-us-Saliheen|ரியாளுஸ் ஸாலிஹீன்|Riyadhus Shalihin|Riyâzü’s-Sâlihîn|Riyad as-Salihin|Rijad es-Salihin',
'bulugh':'বুলূগুল মারাম|Bulugh al-Maram|Bulugh al-Maram|புலூகுல் மராம்|Bulughul Maram|Büluğü’l-Merâm|Bulugh al-Maram|Bulugh el-Maram',
'umdatulahkam':'উমদাতুল আহকাম|Umdat al-Ahkam|Umdatul Ahkam|உம்தத்துல் அஹ்காம்|Umdatul Ahkam|Umdetü’l-Ahkâm|Umdat al-Ahkam|Umdetul-ahkam',
'lulumarjan':'আল-লুলু ওয়াল মারজান|Al-Lu’lu’ wal-Marjan|Al-Lulu wal Marjan|அல்-லுஃலுஉ வல் மர்ஜான்|Al-Lu’lu’ wal-Marjan|El-Lü’lü’ ve’l-Mercân|Al-Lu’lu’ wal-Marjan|El-Lu’lu’ ve’l-Mardžan',
'daeefmajmua':'যঈফ হাদীস সংকলন|Recueil des hadiths faibles|Majmua Daeef Ahadees|பலவீனமான ஹதீஸ்கள் தொகுப்பு|Kumpulan Hadis Dha’if|Zayıf Hadisler Mecmuası|Sammlung schwacher Hadithe|Zbirka slabih hadisa',
'musnadibnumar':'মুসনাদ আব্দুল্লাহ ইবনু উমার|Musnad d’Abdullah ibn Umar|Musnad Abdullah bin Umar|முஸ்னத் அப்துல்லாஹ் இப்னு உமர்|Musnad Abdullah bin Umar|Abdullah b. Ömer Müsned’i|Musnad Abdullah ibn Umar|Musned Abdullaha ibn Omera',
'musnadibnmubarak':'মুসনাদ আব্দুল্লাহ ইবনুল মুবারক|Musnad d’Abdullah ibn al-Mubarak|Musnad Abdullah bin Mubarak|முஸ்னத் அப்துல்லாஹ் இப்னுல் முபாரக்|Musnad Abdullah bin al-Mubarak|Abdullah b. Mübârek Müsned’i|Musnad Abdullah ibn al-Mubarak|Musned Abdullaha ibn el-Mubareka',
'musnadabdurrahman':'মুসনাদ আব্দুর রহমান ইবনু আওফ|Musnad d’Abdurrahman ibn Awf|Musnad Abdur Rahman bin Auf|முஸ்னத் அப்துர் ரஹ்மான் இப்னு அவ்ஃப்|Musnad Abdurrahman bin Auf|Abdurrahman b. Avf Müsned’i|Musnad Abdurrahman ibn Auf|Musned Abdurrahmana ibn Avfa',
'musnadumarabdulaziz':'মুসনাদ উমার ইবনু আব্দিল আযীয|Musnad d’Umar ibn Abd al-Aziz|Musnad Umar bin Abdul Aziz|முஸ்னத் உமர் இப்னு அப்துல் அஸீஸ்|Musnad Umar bin Abdul Aziz|Ömer b. Abdülazîz Müsned’i|Musnad Umar ibn Abd al-Aziz|Musned Omera ibn Abdulaziza',
'musnadshihab':'মুসনাদুশ শিহাব|Musnad ash-Shihab|Musnad ash-Shihab|முஸ்னதுஷ் ஷிஹாப்|Musnad asy-Syihab|Müsnedü’ş-Şihâb|Musnad asch-Schihab|Musned eš-Šihab',
'sunanshafii':'সুনানুশ শাফিঈ|Sunan ash-Shafi’i|Sunan Shafi’i|ஸுனனுஷ் ஷாஃபிஈ|Sunan asy-Syafi’i|Şâfiî Sünen’i|Sunan asch-Schafi’i|Sunen eš-Šafije',
'musnadishaq':'মুসনাদ ইসহাক ইবনু রাহাওয়াইহ|Musnad d’Ishaq ibn Rahwayh|Musnad Ishaq bin Rahwayh|முஸ்னத் இஸ்ஹாக் இப்னு ராஹவைஹ்|Musnad Ishaq bin Rahawaih|İshak b. Râhûye Müsned’i|Musnad Ishaq ibn Rahawayh|Musned Ishaka ibn Rahavejha',
'musnadshafiiur':'মুসনাদুশ শাফিঈ (উর্দু অনুবাদ)|Musnad ash-Shafi’i (traduction ourdoue)|Musnad Shafi’i (Urdu tarjuma)|முஸ்னதுஷ் ஷாஃபிஈ (உருது மொழிபெயர்ப்பு)|Musnad asy-Syafi’i (terjemahan Urdu)|Şâfiî Müsned’i (Urduca tercüme)|Musnad asch-Schafi’i (Urdu-Übersetzung)|Musned eš-Šafije (urdu prijevod)',
'sahifahamamur':'সহীফা হাম্মাম ইবনু মুনাব্বিহ (উর্দু অনুবাদ)|Sahifa de Hammam ibn Munabbih (traduction ourdoue)|Sahifa Hammam bin Munabbih (Urdu tarjuma)|ஸஹீஃபா ஹம்மாம் இப்னு முனப்பிஹ் (உருது மொழிபெயர்ப்பு)|Shahifah Hammam bin Munabbih (terjemahan Urdu)|Hemmâm b. Münebbih Sahîfesi (Urduca tercüme)|Sahifa von Hammam ibn Munabbih (Urdu-Übersetzung)|Sahifa Hemama ibn Munebbiha (urdu prijevod)',
'sahihjamiur':'সহীহুল জামিইস সাগীর (উর্দু অনুবাদ)|Sahih al-Jami’ as-Saghir (traduction ourdoue)|Sahih al-Jami as-Saghir (Urdu tarjuma)|ஸஹீஹுல் ஜாமிஇஸ் ஸகீர் (உருது மொழிபெயர்ப்பு)|Shahih al-Jami’ ash-Shaghir (terjemahan Urdu)|Sahîhu’l-Câmi’i’s-Sagîr (Urduca tercüme)|Sahih al-Dschami’ as-Saghir (Urdu-Übersetzung)|Sahih el-Džami’ es-Sagir (urdu prijevod)',
'marasilabudawud':'আল-মারাসীল লি-আবী দাঊদ|Al-Marasil d’Abou Dawoud|Al-Marasil li-Abi Dawood|அல்-மராஸீல் லி-அபீ தாவூத்|Al-Marasil li-Abi Dawud|Ebû Dâvûd’un Merâsîl’i|Al-Marasil von Abu Dawud|El-Merasil Ebu Davuda',
'virtuesgooddeeds':'ফাযায়েলে আমাল|Fadha’il al-A’mal|Fazail-e-Amal|ஃபழாயிலே அஃமால்|Fadhail A’mal|Fezâil-i A’mâl|Fadha’il al-A’mal|Fadail-i amal',
'mishkat':'মিশকাতুল মাসাবীহ|Mishkat al-Masabih|Mishkat ul-Masabeeh|மிஷ்காத்துல் மஸாபீஹ்|Misykatul Mashabih|Mişkâtü’l-Mesâbîh|Mischkat al-Masabih|Miškat el-Mesabih',
'shadharat':'শাযারাতুয যাহাব|Shadharat adh-Dhahab||||||',
'mutafarriq':'নির্বাচিত হাদীস|Hadiths choisis||||||',
'fazail':'সহীহ ফাযায়েলে সাহাবা|||||||',
'seerah':'সহীহ সীরাতুন নবী সাল্লাল্লাহু আলাইহি ওয়া সাল্লাম|||||||',
'fitan':'ফিতনা ও কিয়ামতের আলামত|||||||',
'hifzhadith':'হাদীস মুখস্থকরণ|||||||',
'tanveer':'তানবীরুল আহওয়াযী — জামে তিরমিযীর উর্দু ব্যাখ্যা|||||||',
'adabaali':'আল-আদাবুল আলী (ইসলামী আদব ও আখলাক)|||||||',
'adabaalien':'আল-আদাবুল আলী (ইংরেজি ও বাংলা)|||||||',
'silsila':'সিলসিলা আহাদীসে সহীহা (উর্দু)|||||||',
}
PN={ # person: bn|fr|rur|ta|id|tr|de|bs  (without the Imam prefix)
'bukhari':'বুখারী|al-Boukhari|Bukhari|புகாரீ|al-Bukhari|Buhârî|al-Buchari|el-Buhari',
'muslim':'মুসলিম|Mouslim|Muslim|முஸ்லிம்|Muslim|Müslim|Muslim|Muslim',
'abudawud':'আবূ দাঊদ|Abou Dawoud|Abu Dawood|அபூ தாவூத்|Abu Dawud|Ebû Dâvûd|Abu Dawud|Ebu Davud',
'tirmidhi':'তিরমিযী|at-Tirmidhi|Tirmizi|திர்மிதீ|at-Tirmidzi|Tirmizî|at-Tirmidhi|et-Tirmizi',
'nasai':'নাসাঈ|an-Nasa’i|Nasai|நஸாயீ|an-Nasa’i|Nesâî|an-Nasa’i|en-Nesai',
'ibnmajah':'ইবনু মাজাহ|Ibn Majah|Ibn Majah|இப்னு மாஜா|Ibnu Majah|İbn Mâce|Ibn Madscha|Ibn Madže',
'malik':'মালিক|Malik|Malik|மாலிக்|Malik|Mâlik|Malik|Malik',
'tayalisi':'আবূ দাঊদ তায়ালিসী|at-Tayalisi|Abu Dawood Tayalisi|அபூ தாவூத் தயாலிசீ|at-Thayalisi|Tayâlisî|at-Tayalisi|et-Tajalisi',
'humaydi':'হুমাইদী|al-Humaydi|Humaidi|ஹுமைதீ|al-Humaidi|Humeydî|al-Humaydi|el-Humejdi',
'abdbinhumayd':'আব্দ ইবনু হুমাইদ|Abd ibn Humayd|Abd bin Humaid|அப்து இப்னு ஹுமைத்|Abd bin Humaid|Abd b. Humeyd|Abd ibn Humaid|Abd ibn Humejd',
'ibnjarud':'ইবনুল জারূদ|Ibn al-Jarud|Ibn Jarood|இப்னுல் ஜாரூத்|Ibnul Jarud|İbnü’l-Cârûd|Ibn al-Dscharud|Ibn el-Džarud',
'nawawi':'নববী|an-Nawawi|Nawawi|நவவீ|an-Nawawi|Nevevî|an-Nawawi|en-Nevevi',
'tabrizi':'খতীব তিবরীযী|al-Khatib at-Tabrizi|Khateeb Tibrizi|கதீப் திப்ரீஸீ|al-Khatib at-Tibrizi|Hatîb et-Tebrîzî|al-Chatib at-Tabrizi|el-Hatib et-Tebrizi',
'ibnhajar':'ইবনু হাজার|Ibn Hajar|Ibn Hajar|இப்னு ஹஜர்|Ibnu Hajar|İbn Hacer|Ibn Hadschar|Ibn Hadžer',
'ishaq':'ইসহাক ইবনু রাহাওয়াইহ|Ishaq ibn Rahwayh|Ishaq bin Rahwayh|இஸ்ஹாக் இப்னு ராஹவைஹ்|Ishaq bin Rahawaih|İshak b. Râhûye|Ishaq ibn Rahawayh|Ishak ibn Rahavejh',
'shafii':'শাফিঈ|ash-Shafi’i|Shafi’i|ஷாஃபிஈ|asy-Syafi’i|Şâfiî|asch-Schafi’i|eš-Šafija',
'hammam':'হাম্মাম ইবনু মুনাব্বিহ|Hammam ibn Munabbih|Hammam bin Munabbih|ஹம்மாம் இப்னு முனப்பிஹ்|Hammam bin Munabbih|Hemmâm b. Münebbih|Hammam ibn Munabbih|Hemam ibn Munebbih',
'albani':'আল্লামা আলবানী|al-Albani|Allama Albani|அல்லாமா அல்பானி|al-Albani|el-Elbânî|al-Albani|el-Albani',
'maqdisi':'হাফিয আব্দুল গনী আল-মাকদিসী|||||||',
'aslaf':'শাযারাতুয যাহাব — আমার সালাফের নসীহত|Shadharat adh-Dhahab — Conseils de mes pieux prédécesseurs||||||',
'kandhlawi':'মাওলানা মুহাম্মাদ ইউসুফ কান্ধলভী|Maulana Muhammad Yusuf Kandhlawi|Maulana Muhammad Yusuf Kandhlawi|மௌலானா முஹம்மத் யூசுஃப் காந்த்லவீ|Maulana Muhammad Yusuf Kandhlawi|Mevlâna Muhammed Yusuf Kandhlevî|Maulana Muhammad Yusuf Kandhlawi|Maulana Muhammed Jusuf Kandhlevi',
}
IMAM='ইমাম|Imam|Imam|இமாம்|Imam|İmam|Imam|Imam'.split('|')
IM={'bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik','tayalisi','humaydi','abdbinhumayd','ibnjarud','nawawi','ishaq','shafii'}
out={l:{'n':{},'a':{}} for l in L}
for k,v in N.items():
    p=v.split('|')
    assert len(p)==8,(k,len(p))
    for i,l in enumerate(L):
        if p[i]: out[l]['n'][k]=p[i]
out_alias={'muwattaansar':'malik'}
for a,b in out_alias.items():
    for l in L:
        if b in out[l]['n']: out[l]['n'][a]=out[l]['n'][b]
for k,v in PN.items():
    p=v.split('|');assert len(p)==8,k
    for i,l in enumerate(L):
        if p[i]: out[l]['a'][k]=(IMAM[i]+' '+p[i]) if k in IM else p[i]
json.dump(out,open('tools/bknames.json','w',encoding='utf8'),ensure_ascii=False)
print({l:len(out[l]['n']) for l in L})
