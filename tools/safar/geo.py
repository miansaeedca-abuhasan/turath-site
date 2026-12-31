# adds modern_country (from Natural Earth 50m polygons, via /tmp/geo/countries.json) and historical_region (rule table below, UNVERIFIED) to every stop
import json,sys
C=json.load(open('/tmp/geo/countries.json'))
CN={ # en: (ar, ur)
'Afghanistan':('أفغانستان','افغانستان'),'Albania':('ألبانيا','البانیہ'),'Algeria':('الجزائر','الجزائر'),'Bahrain':('البحرين','بحرین'),'Egypt':('مصر','مصر'),'Georgia':('جورجيا','جارجیا'),'Germany':('ألمانيا','جرمنی'),'India':('الهند','بھارت'),'Iran':('إيران','ایران'),'Iraq':('العراق','عراق'),'Palestine':('فلسطين','فلسطین'),'Jordan':('الأردن','اردن'),'Kazakhstan':('كازاخستان','قازقستان'),'Kuwait':('الكويت','کویت'),'Lebanon':('لبنان','لبنان'),'Mali':('مالي','مالی'),'Morocco':('المغرب','مراکش'),'Pakistan':('باكستان','پاکستان'),'Portugal':('البرتغال','پرتگال'),'Russia':('روسيا','روس'),'Saudi Arabia':('السعودية','سعودی عرب'),'Somalia':('الصومال','صومالیہ'),'Spain':('إسبانيا','ہسپانیہ'),'Sudan':('السودان','سوڈان'),'Syria':('سوريا','شام'),'Tunisia':('تونس','تیونس'),'Turkey':('تركيا','ترکی'),'Turkmenistan':('تركمانستان','ترکمانستان'),'United Kingdom':('المملكة المتحدة','برطانیہ'),'Uzbekistan':('أوزبكستان','ازبکستان'),'Yemen':('اليمن','یمن'),
'Libya':('ليبيا','لیبیا'),'Oman':('عُمان','عمان'),'United Arab Emirates':('الإمارات','متحدہ عرب امارات'),'Qatar':('قطر','قطر'),'Tajikistan':('طاجيكستان','تاجکستان'),'Kyrgyzstan':('قرغيزستان','کرغزستان'),'Azerbaijan':('أذربيجان','آذربائیجان'),'Armenia':('أرمينيا','آرمینیا'),'Bangladesh':('بنغلاديش','بنگلہ دیش'),'Mauritania':('موريتانيا','موریتانیا'),'Senegal':('السنغال','سینیگال'),'Ethiopia':('إثيوبيا','ایتھوپیا'),'Eritrea':('إريتريا','اریٹیریا'),'Djibouti':('جيبوتي','جبوتی'),'Italy':('إيطاليا','اٹلی'),'France':('فرنسا','فرانس'),'Greece':('اليونان','یونان'),'Cyprus':('قبرص','قبرص'),'Nigeria':('نيجيريا','نائجیریا'),'Niger':('النيجر','نائیجر'),'Chad':('تشاد','چاڈ'),'China':('الصين','چین'),'Nepal':('نيبال','نیپال'),'Sri Lanka':('سريلانكا','سری لنکا'),'Ukraine':('أوكرانيا','یوکرین'),'Bulgaria':('بلغاريا','بلغاریہ'),'Austria':('النمسا','آسٹریا'),'Indonesia':('إندونيسيا','انڈونیشیا'),'Malaysia':('ماليزيا','ملائشیا'),'Gibraltar':('جبل طارق','جبل طارق'),'Malta':('مالطا','مالٹا'),'Bosnia and Herz.':('البوسنة','بوسنیا'),'Kosovo':('كوسوفو','کوسووو'),'Serbia':('صربيا','سربیا'),'Switzerland':('سويسرا','سوئٹزرلینڈ'),'Netherlands':('هولندا','ہالینڈ'),'Belgium':('بلجيكا','بیلجیم'),'Croatia':('كرواتيا','کروشیا'),'Romania':('رومانيا','رومانیہ'),'Hungary':('المجر','ہنگری'),'Ireland':('أيرلندا','آئرلینڈ'),'Kenya':('كينيا','کینیا'),'Tanzania':('تنزانيا','تنزانیہ'),'Gambia':('غامبيا','گیمبیا'),'Ghana':('غانا','گھانا'),'Burkina Faso':('بوركينا فاسو','برکینا فاسو'),'Guinea':('غينيا','گنی'),'South Africa':('جنوب أفريقيا','جنوبی افریقہ'),'Canada':('كندا','کینیڈا'),'United States of America':('الولايات المتحدة','امریکا'),
}
def R(ar,ur,en): return {'ar':ar,'ur':ur,'en':en}
RG={'hijaz':R('الحجاز','حجاز','Hijaz'),'najd':R('نجد','نجد','Najd'),'ahsa':R('البحرين والأحساء','بحرین و احساء','Bahrain and al-Ahsa'),'asir':R('تهامة وعسير','تہامہ و عسیر','Tihama and Asir'),'yemen':R('اليمن','یمن','Yemen'),'oman':R('عُمان','عمان','Oman'),'iraq':R('العراق','عراق','Iraq'),'jazira':R('الجزيرة الفراتية','الجزیرہ (بلاد الجزیرہ)','al-Jazira (Upper Mesopotamia)'),'sham':R('الشام','شام','al-Sham'),'egypt':R('مصر','مصر','Egypt'),'nubia':R('النوبة والسودان','نوبہ و سوڈان','Nubia and Sudan'),'barqa':R('برقة','برقہ','Barqa'),'trip':R('طرابلس الغرب','طرابلس','Tripolitania'),'ifriqiya':R('إفريقية','افریقیہ','Ifriqiya'),'maghrib_awsat':R('المغرب الأوسط','مغرب اوسط','Central Maghrib'),'maghrib_aqsa':R('المغرب الأقصى','مغرب اقصیٰ','Far Maghrib'),'shinqit':R('شنقيط','شنقیط','Shinqit'),'andalus':R('الأندلس','اندلس','al-Andalus'),'sicily':R('صقلية','صقلیہ','Sicily'),'sudan_w':R('بلاد السودان','بلاد السودان (مغربی افریقہ)','Bilad al-Sudan (West Africa)'),'habasha':R('الحبشة والقرن الأفريقي','حبشہ و قرنِ افریقہ','Abyssinia and the Horn of Africa'),
'khurasan':R('خراسان','خراسان','Khurasan'),'jibal':R('الجبال (عراق العجم)','جبال (عراقِ عجم)','al-Jibal (Persian Iraq)'),'fars':R('فارس وكرمان','فارس و کرمان','Fars and Kirman'),'ahwaz':R('الأهواز (خوزستان)','اہواز (خوزستان)','al-Ahwaz (Khuzestan)'),'tabaristan':R('طبرستان وجرجان','طبرستان و جرجان','Tabaristan and Jurjan'),'azerbaijan':R('أذربيجان','آذربائیجان','Azerbaijan'),'armenia':R('أرمينية والقوقاز','ارمینیہ و قفقاز','Armenia and the Caucasus'),'zabulistan':R('زابلستان وغزنة','زابلستان و غزنہ','Zabulistan and Ghazna'),'khwarazm':R('خوارزم','خوارزم','Khwarazm'),'transoxiana':R('ما وراء النهر','ماوراء النہر','Transoxiana'),'sind':R('السند','سندھ','Sind'),'hind':R('الهند','ہند','Hind (India)'),'rum':R('بلاد الروم (الأناضول)','بلادِ روم (اناطولیہ)','Bilad al-Rum (Anatolia)'),'sijistan':R('سجستان','سجستان','Sijistan'),'gulf':R('الخليج العربي','خلیجِ عرب','Arabian Gulf coast')}
def region(c,lat,lng):
    g=None
    if c=='Saudi Arabia':
        g='asir' if lat<19.5 and lng<44 else 'hijaz' if lng<42.8 and lat<29.5 else 'ahsa' if lng>=48 else 'najd'
    elif c=='Yemen':g='yemen'
    elif c=='Oman':g='oman'
    elif c in('Bahrain','Kuwait','Qatar','United Arab Emirates'):g='gulf'
    elif c=='Iraq':g='jazira' if lat>=35.5 else 'iraq'
    elif c in('Palestine','Jordan','Lebanon'):g='sham'
    elif c=='Syria':g='jazira' if lng>=39 and lat<37 else 'sham'
    elif c=='Turkey':g='jazira' if lat<38.5 and lng>=38.7 else ('sham' if lat<37.3 and lng<37.5 else 'rum')
    elif c=='Egypt':g='egypt'
    elif c=='Sudan':g='nubia'
    elif c=='Libya':g='barqa' if lng>=19 else 'trip'
    elif c=='Tunisia':g='ifriqiya'
    elif c=='Algeria':g='maghrib_awsat'
    elif c=='Morocco':g='maghrib_aqsa'
    elif c=='Mauritania':g='shinqit'
    elif c in('Spain','Portugal'):g='andalus'
    elif c=='Italy' and lat<39 and 12<lng<16:g='sicily'
    elif c in('Mali','Senegal','Niger','Nigeria','Chad','Gambia','Ghana','Burkina Faso','Guinea'):g='sudan_w'
    elif c in('Somalia','Djibouti','Eritrea','Ethiopia'):g='habasha'
    elif c=='Iran':
        if lat>=37 and lng<48.5:g='azerbaijan'
        elif lng<49.8 and lat<33.5:g='ahwaz'
        elif lat>=36.3 and 48<=lng<56:g='tabaristan'
        elif lng>=54.5 and lat>=33:g='khurasan'
        elif lat<31.5 and lng>=49:g='fars'
        else:g='jibal'
    elif c=='Afghanistan':g='sijistan' if lat<32.5 and lng<65.5 else ('zabulistan' if lat<35 and lng>=66 else 'khurasan')
    elif c=='Turkmenistan':g='khwarazm' if lat>=40 else 'khurasan'
    elif c=='Uzbekistan':g='khwarazm' if lat>=41 and lng<62 else 'transoxiana'
    elif c in('Kazakhstan','Tajikistan','Kyrgyzstan'):g='transoxiana'
    elif c=='Pakistan':g='sind' if lat<29 else 'hind'
    elif c in('India','Bangladesh','Nepal'):g='hind'
    elif c in('Georgia','Armenia','Azerbaijan'):g='armenia'
    return RG[g] if g else None
def main():
    d=json.load(open('data/imams_journeys.json',encoding='utf-8'));miss=set()
    for im in d['imams']:
        for s in im['stops']:
            c=C[f"{s['lat']},{s['lng']}"][0]
            if c in('Israel','Palestine'):c='Palestine'
            if c=='Somaliland':c='Somalia'
            if c not in CN: miss.add(c);continue
            s['modern_country']=R(CN[c][0],CN[c][1],c)
            r=region(c,s['lat'],s['lng'])
            if r:s['historical_region']=r
            else: s.pop('historical_region',None)
    print('missing names',miss)
    json.dump(d,open('data/imams_journeys.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    print(sum(1 for i in d['imams'] for s in i['stops'] if 'modern_country' in s),sum(1 for i in d['imams'] for s in i['stops'] if 'historical_region' in s),sum(len(i['stops']) for i in d['imams']))
main()
