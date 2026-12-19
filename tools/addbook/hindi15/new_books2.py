#!/usr/bin/env python3
"""Two NEW small books from the Hindi 15-book zip (owner 19-12-2026): Al-Marasil li-Abi Dawud (543) and the Forty Hadith Qudsi (40), Arabic + Hindi. Also Hindi tab for ibnrajab50 (first 42 = an-Nawawi's forty-two)."""
import json,re,hashlib,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
sys.path.insert(0,'tools/addbook/hindi15')
ZIP='/tmp/hi2/'
CH=150000
s=open('coll/index.js',encoding='utf8').read();a=s.index('(')+1;b=s.rindex(')');head,tail=s[:a],s[b:]
reg=json.loads(s[a:b]);R={x['key']:x for x in reg}
def cl(t):
    t=t.replace('"n"n','\n').replace('"n','\n').replace('\\n','\n').replace('\\','')
    t=re.sub(r'\(\s*ﷺ\s*\)','(सल्लल्लाहु अलैहि व सल्लम)',t).replace('ﷺ','सल्लल्लाहु अलैहि व सल्लम')
    t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\s*\n\s*','\n',t);return t.strip()
def clar(t):
    t=re.sub(r'^\s*\[\d+/\d+\]\s*','',t);t=re.sub(r'^\s*\d+\s*-\s*','',t)
    t=re.sub(r'\bnn\b','\n',t);t=re.sub(r'ﷺ','صلى الله عليه وسلم',t)
    t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\s*\n\s*','\n',t);return t.strip()
def write(key,lang,rows):
    out=[];cur=[];size=0
    for r in rows:
        cur.append(r);size+=len(r[1])*3
        if size>CH:out.append(cur);cur=[];size=0
    if cur:out.append(cur)
    files=[]
    for i,ch in enumerate(out,1):
        body='COLLDATA(%s,%s,%s);'%(json.dumps(key),json.dumps(lang),json.dumps(ch,ensure_ascii=False,separators=(',',':')))
        fn='%s_%s_%d_%s.js'%(key,lang,i,hashlib.md5(body.encode()).hexdigest()[:6]);open('coll/'+fn,'w',encoding='utf8').write(body)
        files.append([ch[0][0],(out[i][0][0]-1) if i<len(out) else len(rows),fn])
    files[0][0]=1
    return files
NEW=[('lulumarjan','Al-Lulu-wal-Marjan','اللؤلؤ والمرجان','Al-Lulu wal-Marjan'),('bahjatqulub','Bahjat-Qulub-al-Abrar','بهجة قلوب الأبرار','Bahjat Qulub al-Abrar'),('fathrabbani','Fath-al-Rabbani','الفتح الرباني','Fath al-Rabbani'),('hisnmuslim','Hisn-al-Muslim','حصن المسلم','Hisn al-Muslim'),('daeefmajmua','Majmu-a-Da-eef-Ahadith','مجموعة الأحاديث الضعيفة','Majmu\'a Da\'eef Ahadith'),('musnadibnumar','Musnad-Abdullah-ibn-Umar','مسند عبد الله بن عمر','Musnad Abdullah ibn Umar'),('musnadibnmubarak','Musnad-Abdullah-ibn-al-Mubarak','مسند عبد الله بن المبارك','Musnad Abdullah ibn al-Mubarak'),('musnadabdurrahman','Musnad-Abdur-Rahman-ibn-Awf','مسند عبد الرحمن بن عوف','Musnad Abdur Rahman ibn Awf'),('musnadumarabdulaziz','Musnad-Umar-ibn-Abd-al-Aziz','مسند عمر بن عبد العزيز','Musnad Umar ibn Abd al-Aziz'),('musnadshihab','Musnad-al-Shihab','مسند الشهاب','Musnad al-Shihab'),('sahifahhammam','Sahifah-Hammam-ibn-Munabbih','صحيفة همام بن منبه','Sahifah Hammam ibn Munabbih'),('sahihadabmufrad','Sahih-al-Adab-al-Mufrad','صحيح الأدب المفرد','Sahih al-Adab al-Mufrad'),('sunanshafii','Sunan-al-Shafi-i','سنن الشافعي','Sunan al-Shafi\'i'),('virtuesgooddeeds','Virtues-of-Good-Deeds','فضائل الأعمال','Virtues of Good Deeds')]
for key,f,arn,en in NEW:
    d=json.load(open(ZIP+f+'-Hindi.json'))['hadiths']
    ar=[[i+1,clar(h['arabic'])] for i,h in enumerate(d)];hi=[[i+1,cl(h['hindi'])] for i,h in enumerate(d)]
    secs=[]
    for i,h in enumerate(d,1):
        k=(h['kitab_arabic'] or h['kitab'] or '',h['kitab'] or h['kitab_arabic'] or '',h['kitab_hindi'] or h['kitab'] or '')
        if not secs or secs[-1][0]!=k:secs.append([k,i,i])
        else:secs[-1][2]=i
    sections=[[n+1,e[0][1],e[1],e[2],e[0][0]] for n,e in enumerate(secs)]
    e={'key':key,'ar':arn,'ur':arn,'en':en,'sections':sections,'langs':['ar','hi'],'files':{'ar':write(key,'ar',ar),'hi':write(key,'hi',hi)},'count':len(d),'grp':'ar','secL':{'hi':[e[0][2] for e in secs]}}
    reg=[x for x in reg if x['key']!=key]+[e]
    print(key,len(d),len(sections))
open('coll/index.js','w',encoding='utf8').write(head+json.dumps(reg,ensure_ascii=False,separators=(',',':'))+tail)
