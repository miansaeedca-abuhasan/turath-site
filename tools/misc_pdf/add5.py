#!/usr/bin/env python3
"""Owner 29-11-2026 (17:52): 5 encyclopedias by Dr. Zulfiqar Kazim -> «متفرق pdf کتب» ids 43..47 (+ FILES + news lines in card 20261129a). Run once. Arabic/English titles are our own rendering."""
import re,json,os,subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
A=('ڈاکٹر ذوالفقار کاظم','د. ذو الفقار كاظم','Dr. Zulfiqar Kazim')
R=[('محمد عربی صلی اللہ علیہ وسلم انسائیکلوپیڈیا','موسوعة محمد العربي صلى الله عليه وسلم','Encyclopedia of Muhammad the Arab, peace be upon him','Besturdubooks217/MUHAMMAD-E-ARABI-ENCYCLOPEDIA.pdf'),
('قرآن حکیم انسائیکلوپیڈیا','موسوعة القرآن الحكيم','Encyclopedia of the Wise Quran','QuranEHakeemEncyclopedia/Quran E Hakeem Encyclopedia By Dr. Zulfiqar Kazim.pdf'),
('انبیاء کرام انسائیکلوپیڈیا','موسوعة الأنبياء الكرام','Encyclopedia of the Noble Prophets','Besturdubooks317/ANBIYA-KIRAM-ENCYCLOPEDIA.pdf'),
('صحابہ کرام انسائیکلوپیڈیا','موسوعة الصحابة الكرام','Encyclopedia of the Noble Companions','Besturdubooks217/SAHABA-KIRAAM-ENCYCLOPEDIA.pdf'),
('ازواج مطہرات و صحابیات انسائیکلوپیڈیا','موسوعة أزواج النبي الطاهرات والصحابيات','Encyclopedia of the Pure Wives of the Prophet and the Female Companions','Besturdubooks317/AZWAJ-E-MUTAHHARAT-O-SAHABIYAAT-ENCYCLOPEDIA.pdf')]
q=lambda x:"'"+x.replace("\\","\\\\").replace("'","\\'")+"'"
h=open('index.html',encoding='utf8').read()
m=re.search(r"const MISC_PDF=\[([\s\S]*?)\];\n",h);assert m.group(1).count("\n['")==43
new=''.join(",\n["+",".join(map(q,[r[0],r[1],r[2],A[0],A[1],A[2],r[3]]))+"]" for r in R)
h=h[:m.end(1)]+new+h[m.end(1):];open('index.html','w',encoding='utf8').write(h)
f=open('functions/api/pdf.js',encoding='utf8').read()
old="  'FadhayluRahmatIlilAalameen/janaze_ke_masayel.pdf'\n];"
assert old in f
f=f.replace(old,"  'FadhayluRahmatIlilAalameen/janaze_ke_masayel.pdf'"+''.join(",\n  "+q(r[3]) for r in R)+"\n];",1);open('functions/api/pdf.js','w',encoding='utf8').write(f)
n=json.load(open('news.json',encoding='utf8'))[0]['i']
tl={l:n[l][0][n[l][0].rindex(' — ')+3:] for l in n}
I={l:[] for l in tl}
for r in R:
    ln={'ur':(r[0],A[0]),'ar':(r[1],A[1]),'en':(r[2],A[2])}
    for l in tl:
        t,a=ln.get(l,ln['en']);I[l].append(t+' — '+a+' (PDF) — '+tl[l])
json.dump({'id':'20261129a','d':'29-11-2026','keys':[],'i':I,'l':['#/pdf/%d'%(43+k) for k in range(5)]},open('/tmp/e5.json','w',encoding='utf8'),ensure_ascii=False)
subprocess.check_call(['python3','tools/news_card.py','/tmp/e5.json'])
