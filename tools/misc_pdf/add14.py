#!/usr/bin/env python3
"""Owner 04-12-2026 (14:28): 14 research theses (archive.org items of uploader mushtaqkhan.iiui etc.) -> «متفرق pdf کتب» ids 48..61 (+ FILES + news lines in card 20261204a). Run once.
Urdu titles = archive.org item titles (checked on the item pages) with honorifics written out; authors are NOT known (first pages not readable from the workspace) except No.14 (item page names him). Arabic/English titles are our own rendering."""
import re,json,os,subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
NA=('','','')
R=[('طبقات ابن سعد میں مجروح رواۃ کا تقابلی مطالعہ','دراسة مقارنة للرواة المجروحين في طبقات ابن سعد','A Comparative Study of the Criticised Narrators in Tabaqat Ibn Sa\'d',NA,'8Watermark'),
('فقہ المعاملات','فقه المعاملات','Fiqh al-Mu\'amalat (Islamic Commercial Jurisprudence)',NA,'20220613_20220613_2145'),
('قرن اول کا اسلوبِ اجتہاد اور عصرِ حاضر','أسلوب الاجتهاد في القرن الأول والعصر الحاضر','The Method of Ijtihad in the First Century and the Present Age',NA,'20220613_20220613_2150'),
('عہد نبوی صلی اللہ علیہ وسلم میں عورتوں کی فقہی تعلیم','التعليم الفقهي للنساء في العهد النبوي','Fiqh Education of Women in the Prophetic Era',NA,'20220613_20220613_2136'),
('سیدنا عمر رضی اللہ عنہ کی فقہی و اجتہادی بصیرت','البصيرة الفقهية والاجتهادية لسيدنا عمر رضي الله عنه','The Juristic and Ijtihadi Insight of Sayyiduna Umar, may Allah be pleased with him',NA,'20220613_20220613_2130'),
('سنت سے استنباطِ مسائل میں فقہاء کے اسالیب: تقابلی و تجزیاتی مطالعہ','أساليب الفقهاء في استنباط المسائل من السنة: دراسة مقارنة تحليلية','Methods of the Jurists in Deriving Rulings from the Sunnah: A Comparative and Analytical Study',NA,'20220613_20220613_2133'),
('معاہدات نبوی کا فقہی مطالعہ','دراسة فقهية للمعاهدات النبوية','A Juristic Study of the Prophetic Treaties',NA,'muahidaat-e-nabwi-ka-fiqhi-mutalia'),
('صحابیات کی معاشرتی سرگرمیاں','الأنشطة الاجتماعية للصحابيات','The Social Activities of the Female Companions',NA,'sahaabiyat-ki-muasharti-sargarmiyan'),
('مواخات و میثاقِ مدینہ کے تناظر میں اصلاحِ معاشرہ: سیرت النبی صلی اللہ علیہ وسلم کے حوالے سے ایک تحقیقی و تجزیاتی مطالعہ','إصلاح المجتمع في ضوء المؤاخاة ووثيقة المدينة من خلال السيرة النبوية: دراسة بحثية تحليلية','Social Reform in Light of the Brotherhood Pact and the Charter of Madinah: A Research and Analytical Study of the Prophet\'s Seerah',NA,'20210411_20210411_1322'),
('عصمتِ انبیاء اور مذاہبِ ثلاثہ','عصمة الأنبياء والأديان الثلاثة','The Infallibility of the Prophets and the Three Religions',NA,'20210301_20210301_2053'),
('فنِ رجال کی منتخب تالیفات کا تحقیقی مطالعہ','دراسة بحثية لمؤلفات مختارة في علم الرجال','A Research Study of Selected Works on the Science of Rijal',NA,'mushtaqkhan_20190527_2354'),
('برصغیر میں سیرت نگاری کے رجحانات','اتجاهات كتابة السيرة في شبه القارة الهندية','Trends of Seerah Writing in the Subcontinent',NA,'mushtaqkhan_20190527'),
('سیرت رسول صلی اللہ علیہ وسلم کے حوالے سے صحابیات کی روایات کا تحقیقی مطالعہ','دراسة بحثية لروايات الصحابيات في السيرة النبوية','A Research Study of the Narrations of the Female Companions on the Seerah of the Messenger, peace be upon him',NA,'mushtaqkhan_20190120'),
('سیدنا امیر معاویہ رضی اللہ عنہ کی دینی و عسکری خدمات کا تحقیقی مطالعہ','دراسة بحثية للخدمات الدينية والعسكرية لسيدنا معاوية رضي الله عنه','A Research Study of the Religious and Military Services of Sayyiduna Mu\'awiyah, may Allah be pleased with him',('آفتاب احمد نور البصر','آفتاب أحمد نور البصر','Aftab Ahmad Noor al-Basar'),'mushtaqkhan_201901')]
q=lambda x:"'"+x.replace("\\","\\\\").replace("'","\\'")+"'"
h=open('index.html',encoding='utf8').read()
m=re.search(r"const MISC_PDF=\[([\s\S]*?)\];\n",h);assert m.group(1).count("\n['")==48
new=''.join(",\n["+",".join(map(q,[r[0],r[1],r[2],*r[3],r[4]]))+"]" for r in R)
h=h[:m.end(1)]+new+h[m.end(1):];open('index.html','w',encoding='utf8').write(h)
f=open('functions/api/pdf.js',encoding='utf8').read()
mm=re.search(r"\n\];",f);assert mm
f=f[:mm.start()]+''.join(",\n  "+q(r[4]) for r in R)+f[mm.start():];open('functions/api/pdf.js','w',encoding='utf8').write(f)
n=json.load(open('news.json',encoding='utf8'))
c=[x for x in n if x['id']=='20261129a'][0]
tl={l:c['i'][l][-1][c['i'][l][-1].rindex(' — ')+3:] for l in c['i']}
I={l:[] for l in tl}
for r in R:
    ln={'ur':(r[0],r[3][0]),'ar':(r[1],r[3][1]),'en':(r[2],r[3][2])}
    for l in tl:
        t,a=ln.get(l,ln['en'])
        I[l].append(t+((' — '+a) if a else '')+' (PDF) — '+tl[l])
json.dump({'id':'20261204a','d':'04-12-2026','keys':[],'i':I,'l':['#/pdf/%d'%(48+k) for k in range(len(R))]},open('/tmp/e14.json','w',encoding='utf8'),ensure_ascii=False)
subprocess.check_call(['python3','tools/news_card.py','/tmp/e14.json'])
print('ok')
