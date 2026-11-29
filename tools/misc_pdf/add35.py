#!/usr/bin/env python3
"""Owner 29-11-2026: adds 35 books to «متفرق pdf کتب» (MISC_PDF in index.html + FILES in functions/api/pdf.js + one news line each in card 20261129a).
4 books named in chat + the 31 books of Muhammad Iqbal Kilani (tools/misc_pdf/iqbal_kilani_links.txt). Arabic/English titles are our own rendering."""
import re,json,os,subprocess,urllib.parse
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
J=lambda o:json.dumps(o,ensure_ascii=False)
AK=('محمد اقبال کیلانی','محمد إقبال كيلاني','Muhammad Iqbal Kilani')
B4=[('محدثات، علم حدیث کے ارتقاء میں خواتین کی خدمات','المحدثات: إسهام النساء في تطور علم الحديث','Women Hadith Scholars: Their Contribution to the Development of Hadith Sciences',
     'محمد اکرم ندوی','محمد أكرم الندوي','Muhammad Akram Nadwi','20260811_20260811_0920'),
    ('حدیث اور اصول ضوابط','الحديث وأصوله وضوابطه','Hadith and Its Principles and Rules','عبدالخالق ندوی','عبد الخالق الندوي','Abdul Khaliq Nadwi','20260811_20260811_0501'),
    ('شرح اصول ثلاثہ','شرح الأصول الثلاثة','Explanation of the Three Fundamental Principles','شیخ محمد بن صالح العثیمین؛ ترجمہ: عبدالکبیر عبدالقوی','الشيخ محمد بن صالح العثيمين؛ ترجمة: عبد الكبير عبد القوي','Shaykh Muhammad bin Salih al-Uthaymeen; translated by Abdul Kabeer Abdul Qawi','20260630_20260630_0942'),
    ('اسلام میں سنت کا مقام','مكانة السنة في الإسلام','The Place of the Sunnah in Islam','ڈاکٹر محمد لقمان السلفی','د. محمد لقمان السلفي','Dr. Muhammad Luqman as-Salafi','20260629_20260629_1153')]
AR=['أحكام الستر والحجاب','معجم القرآن الميسّر','الولاء والبراء','المعيار الإسلامي للصداقة والعداوة','أحكام الدعاء','أحكام الصلاة على النبي صلى الله عليه وسلم','فضائل الصحابة','فضائل رحمة للعالمين','أحكام الحج والعمرة','حقوق رحمة للعالمين','وصف جهنم','وصف الجنة','كتاب الأمر بالمعروف والنهي عن المنكر','كتاب الكبائر والصغائر','كتاب اللباس','كتاب المساجد','كتاب الشفاء','كتاب النكاح','كتاب الزكاة','كتاب أحوال القبر','كتاب أحوال الساعة','كتاب أشراط الساعة','كتاب اتباع السنة','كتاب تعليمات القرآن المجيد','أحكام الصلاة','أحكام الصيام','أحكام الطهارة','أحكام الطلاق','مسائل التوحيد','فضائل القرآن المجيد','أحكام الجنائز']
EN=['Rulings on Covering and Hijab','Easy Dictionary of the Quran','Friendship and Enmity (Al-Wala wal-Bara)','The Islamic Standard of Friendship and Enmity','Rulings on Supplication','Rulings on Sending Blessings upon the Prophet','Virtues of the Companions','Virtues of the Mercy to the Worlds','Rulings on Hajj and Umrah','Rights Taught by the Mercy to the Worlds','Description of Hell','Description of Paradise','The Book of Enjoining Good and Forbidding Evil','The Book of Major and Minor Sins','The Book of Clothing','The Book of Mosques','The Book of Healing','The Book of Marriage','The Book of Zakat','The Book of the Conditions of the Grave','The Book of the Conditions of the Hour','The Book of the Signs of the Hour','The Book of Following the Sunnah','The Book of the Teachings of the Noble Quran','Rulings on Prayer','Rulings on Fasting','Rulings on Purification','Rulings on Divorce','Questions of Tawheed','Virtues of the Noble Quran','Rulings on Funerals']
L=[x.strip() for x in open('tools/misc_pdf/iqbal_kilani_links.txt',encoding='utf8').read().split('\n')]
K=[]
for i in range(0,len(L),4):
    if not L[i].startswith('http'): continue
    path=urllib.parse.unquote(L[i].split('/details/')[1]);K.append((L[i+1],path))
assert len(K)==31==len(AR)==len(EN),(len(K),len(AR),len(EN))
rows=list(B4)+[(u,AR[i],EN[i],AK[0],AK[1],AK[2],p) for i,(u,p) in enumerate(K)]
h=open('index.html',encoding='utf8').read()
m=re.search(r"const MISC_PDF=\[([\s\S]*?)\];\n",h);body=m.group(1)
have=body.count("\n['");assert have==8,have
new=''.join(",\n["+",".join(J(x).replace("'","\\'") if False else "'"+x.replace("\\","\\\\").replace("'","\\'")+"'" for x in r)+"]" for r in rows)
h=h[:m.end(1)]+new+h[m.end(1):]
open('index.html','w',encoding='utf8').write(h)
f=open('functions/api/pdf.js',encoding='utf8').read()
add=''.join(",\n  "+"'"+r[6].replace("'","\\'")+"'" for r in rows)
f=f.replace("Taqleed-Aaema-arbaa-ki-Nazr-Mein.pdf'   // full https URL: only this exact allow-listed address is fetched","Taqleed-Aaema-arbaa-ki-Nazr-Mein.pdf'"+add,1)
open('functions/api/pdf.js','w',encoding='utf8').write(f)
tail={'ur':'اب «متفرق pdf کتب» میں شامل ہو چکی ہے','ar':'أُضيف الآن إلى قسم «كتب PDF متفرقة»','en':'now added to «Miscellaneous PDF books»'}
n=json.load(open('news.json',encoding='utf8'))[0]['i']
tl={l:n[l][0][n[l][0].rindex(' — ')+3:] for l in n}
I={l:[] for l in tl};LK=[]
for k,r in enumerate(rows):
    ln={'ur':(r[0],r[3]),'ar':(r[1],r[4]),'en':(r[2],r[5])}
    for l in tl:
        t,a=ln.get(l,ln['en']);I[l].append(t+' — '+a+' (PDF) — '+tl[l])
    LK.append('#/pdf/%d'%(8+k))
json.dump({'id':'20261129a','d':'29-11-2026','keys':[],'i':I,'l':LK},open('/tmp/e35.json','w',encoding='utf8'),ensure_ascii=False)
subprocess.check_call(['python3','tools/news_card.py','/tmp/e35.json'])
print(len(rows),'books added')
