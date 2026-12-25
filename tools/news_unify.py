#!/usr/bin/env python3
"""One style for the «اپڈیٹس» cards (owner 25-12-2026):
heading carries the translation language («نئی کتب: انگریزی ترجمہ»); each line = full library name (count احادیث);
second line = {تالیف: author}; no «نئی» / «ترجمہ شامل» tails on lines. Cards of 19-25 Dec are rebuilt from the registry;
older cards only lose the tails and get braces round the author line."""
import json,re,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
s=open('coll/index.js',encoding='utf8').read()
REG={x['key']:x for x in json.loads(s[s.index('(')+1:s.rindex(')')])}
LG=['ur','ar','en','bn','hi','gu','fr']
CNT={'ur':'احادیث','ar':'حديثًا','en':'hadith','bn':'হাদিস','hi':'हदीसें','gu':'હદીસો','fr':'hadiths'}
AU={'ur':'تالیف','ar':'تأليف','en':'Author','bn':'রচনা','hi':'लेखक','gu':'લેખક','fr':'Auteur'}
# authors the registry does not hold (only where the author is certain: owner may extend)
EXTRA={'marasilabudawud':('أبو داود السجستاني','امام ابو داود','Imam Abu Dawud'),
 'lulumarjan':('محمد فؤاد عبد الباقي','محمد فواد عبد الباقی','Muhammad Fu’ad Abd al-Baqi'),
 'musnadshihab':('القضاعي','امام قضاعی','Al-Qudai'),
 'sunanshafii':('الإمام الشافعي','امام شافعی','Imam ash-Shafi‘i'),
 'musnadibnmubarak':('عبد الله بن المبارك','امام عبداللہ بن مبارک','Imam Abdullah ibn al-Mubarak'),
 'hisnmuslim':('سعيد بن علي القحطاني','شیخ سعید بن علی القحطانی','Shaykh Sa‘id ibn Ali al-Qahtani'),
 'bahjatqulub':('عبد الرحمن السعدي','شیخ عبدالرحمن السعدی','Shaykh Abd al-Rahman as-Sa‘di'),
 'sahihadabmufrad':('محمد ناصر الدين الألباني','علامہ البانی','Al-Albani')}
ALIVE=set()
JAMI={'ur':'دکتور محمد عبداللہ اعظمی( المعروف بالضیاء) رحمہ اللہ','ar':'الدكتور محمد عبد الله الأعظمي (المعروف بالضياء) رحمه الله','en':'Dr. Muhammad Abdullah al-Azami (known as ad-Diya’)','hi':'दुक्तूर मुहम्मद अब्दुल्लाह आज़मी (अल-मारूफ़ बिज़्ज़ियाअ) रहिमहुल्लाह','gu':'દુક્તૂર મુહમ્મદ અબ્દુલ્લાહ આઝમી (અલ-મારૂફ બિઝ્ઝિયાઅ) રહિમહુલ્લાહ'}
HEAD={ # translation language of the heading
 '20261225f':'rur','20261225g':'ta','20261225h':'id','20261225i':'tr','20261225j':'de','20261225k':'bs','20261225b':'en','20261225c':'fr','20261225d':'hi','20261225e':'gu','20261224c':'bn','20261223a':'ur','20261220a':'ur','20261219a':'hi'}
HT={'ur':{'en':'انگریزی ترجمہ','fr':'فرانسیسی ترجمہ','hi':'ہندی ترجمہ','gu':'گجراتی ترجمہ','bn':'بنگلہ ترجمہ','ur':'اردو ترجمہ'},
 'ar':{'en':'ترجمة إنجليزية','fr':'ترجمة فرنسية','hi':'ترجمة هندية','gu':'ترجمة غوجاراتية','bn':'ترجمة بنغالية','ur':'ترجمة أردية'},
 'en':{'en':'English translation','fr':'French translation','hi':'Hindi translation','gu':'Gujarati translation','bn':'Bengali translation','ur':'Urdu translation'},
 'bn':{'en':'ইংরেজি অনুবাদ','fr':'ফরাসি অনুবাদ','hi':'হিন্দি অনুবাদ','gu':'গুজরাটি অনুবাদ','bn':'বাংলা অনুবাদ','ur':'উর্দু অনুবাদ'},
 'hi':{'en':'अंग्रेज़ी अनुवाद','fr':'फ़्रांसीसी अनुवाद','hi':'हिन्दी अनुवाद','gu':'गुजराती अनुवाद','bn':'बंगाली अनुवाद','ur':'उर्दू अनुवाद'},
 'gu':{'en':'અંગ્રેજી અનુવાદ','fr':'ફ્રેન્ચ અનુવાદ','hi':'હિન્દી અનુવાદ','gu':'ગુજરાતી અનુવાદ','bn':'બંગાળી અનુવાદ','ur':'ઉર્દૂ અનુવાદ'},
 'fr':{'en':'traduction anglaise','fr':'traduction française','hi':'traduction hindi','gu':'traduction gujarati','bn':'traduction bengali','ur':'traduction ourdoue'}}

for _l,_v in {'rur': ['رومن اردو ترجمہ', 'ترجمة بالأردية اللاتينية', 'Roman Urdu translation', 'রোমান উর্দু অনুবাদ', 'रोमन उर्दू अनुवाद', 'રોમન ઉર્દૂ અનુવાદ', 'traduction en ourdou romanisé'], 'ta': ['تامل ترجمہ', 'ترجمة تاميلية', 'Tamil translation', 'তামিল অনুবাদ', 'तमिल अनुवाद', 'તમિલ અનુવાદ', 'traduction tamoule'], 'id': ['انڈونیشی ترجمہ', 'ترجمة إندونيسية', 'Indonesian translation', 'ইন্দোনেশীয় অনুবাদ', 'इंडोनेशियाई अनुवाद', 'ઇન્ડોનેશિયન અનુવાદ', 'traduction indonésienne'], 'tr': ['ترکی ترجمہ', 'ترجمة تركية', 'Turkish translation', 'তুর্কি অনুবাদ', 'तुर्की अनुवाद', 'તુર્કી અનુવાદ', 'traduction turque'], 'de': ['جرمن ترجمہ', 'ترجمة ألمانية', 'German translation', 'জার্মান অনুবাদ', 'जर्मन अनुवाद', 'જર્મન અનુવાદ', 'traduction allemande'], 'bs': ['بوسنیائی ترجمہ', 'ترجمة بوسنية', 'Bosnian translation', 'বসনীয় অনুবাদ', 'बोस्नियाई अनुवाद', 'બોસ્નિયન અનુવાદ', 'traduction bosniaque']}.items():
    for _L,_x in zip(LG,_v): HT[_L][_l]=_x
BASE={'ur':'نئی کتب','ar':'كتب جديدة','en':'New books','bn':'নতুন বই','hi':'नई किताबें','gu':'નવાં પુસ્તકો','fr':'Nouveaux livres'}
def heading(h):
    t={}
    for L in LG:
        t[L]=BASE[L]+(' : ' if L=='fr' else ': ')+HT[L][h]
    return t
HGN=json.load(open('tools/hgn.json',encoding='utf8'))
import re as _re
def _gu(t):
    t=t.replace('ज\u093c','\u0a9d').replace('\u093c','')
    return ''.join(chr(ord(c)+0x180) if 0x0900<=ord(c)<=0x097f and c!='\u0964' else c for c in t)
def _hg(t,L): return _gu(t) if L=='gu' else t
NMX=json.load(open('tools/bknames.json',encoding='utf8'))
def name(r,L):
    if L in NMX and r.get('key') in NMX[L]['n']: return NMX[L]['n'][r['key']]
    if L in('hi','gu') and r.get('key')=='jami': return {'hi':'तल्ख़ीस अल-जामिउल कामिल','gu':'તલ્ખીસ અલ-જામિઉલ કામિલ'}[L]
    if L in('hi','gu') and r.get('key') in HGN['bn']: return _hg(HGN['bn'][r['key']],L)
    if L=='ur': return re.sub(r'\s*\(اردو ترجمہ\)','',r['ur'])
    if L=='ar': return r['ar']
    return re.sub(r'\s*\(Urdu translation\)','',r['en'])
def author(k,r,L):
    if k=='jami': return JAMI.get(L,JAMI['en'])
    a=r.get('author'); 
    if a and a[0]!='jami' and not str(r.get('key','')).startswith('qench'):
        ar,ur,en,dead=a[1],a[2],a[3],a[4]
    elif k in EXTRA:
        ar,ur,en=EXTRA[k];dead=1
    else: return None
    if L=='ur': return ur+(' رحمہ اللہ' if dead and 'رحمہ' not in ur else '')
    if L=='ar': return ar+(' رحمه الله' if dead else '')
    if L in NMX and a and a[0] in NMX[L]['a']: return NMX[L]['a'][a[0]]
    if L in('hi','gu') and a and a[0] in HGN['au']: return _hg(HGN['au'][a[0]],L)
    return en
def cnt(k,L):
    n=0
    for a,b,f in REG[k]['files'].get(L,[]):
        t=open('coll/'+f,encoding='utf8').read()
        d=json.loads(t[t.index('[['):t.rindex(']')+1])
        n+=sum(1 for x in d if len(x)>1 and any(l.strip() and not l.startswith('§') for l in x[1].split('\n')))   # a row whose first line is a «§» heading still counts when it has text below it (was the 0/1/5 bug of 25-12-2026)
    return n
nj=json.load(open('news.json',encoding='utf8'))
TAIL=[r'\s*—\s*(نئی|جديد|جدید|New|নতুন|नया|नई|નવું|નવાં|Nouveau|nouveau)\s*$',r'\s*—\s*(اردو|ہندی|انگریزی|فرانسیسی|گجراتی|بنگلہ) ترجمہ شامل\s*$']
unknown=[]
for c in nj:
    if c.get('note'): continue
    h=HEAD.get(c['id'])
    ls=c.get('l',[])
    if h:
        c['t']=heading(h)
        for L in LG:
            old=c['i'][L];new=[]
            for j,x in enumerate(old):
                m=re.match(r'#/s/([^/]+)',ls[j]);k=m.group(1) if m else None
                r=REG.get(k)
                if k=='jami' or k is None: k='jami'
                if k!='jami' and not r: new.append(x);unknown.append((c['id'],j));continue
                cm=re.search(r'\((\d[\d,]*)[^)]*\)',x.split('\n')[0].replace(' (اردو ترجمہ)',''))
                n=cm.group(1) if cm else None
                if r and h and k!='jami' and h in r.get('files',{}):
                    n=str(cnt(k,h))   # always recount from the layer (stale counts were wrong)
                if n and ',' not in n: n='{:,}'.format(int(n))
                nm='تلخیص الجامع الکامل' if k=='jami' and L=='ur' else 'تلخيص الجامع الكامل' if k=='jami' and L=='ar' else {'hi':'तल्ख़ीस अल-जामिउल कामिल','gu':'તલ્ખીસ અલ-જામિઉલ કામિલ'}[L] if k=='jami' and L in('hi','gu') else 'Talkhis al-Jami al-Kamil' if k=='jami' else name(r,L)
                line=nm+(' (%s %s)'%(n,CNT[L]) if n else '')
                a=author(k,r or {},L)
                if a: line+='\n{%s: %s}'%(AU[L],a)
                else: unknown.append((c['id'],k,'noauthor'))
                new.append(line)
            c['i'][L]=new
    else:
        for L in LG:
            if L not in c['i']: continue
            new=[]
            for x in c['i'][L]:
                parts=x.split('\n')
                for p in TAIL: parts[0]=re.sub(p,'',parts[0])
                for i in range(1,len(parts)):
                    m=re.match(r'^(تالیف|تأليف|Author|রচনা|लेखक|લેખક|Auteur)\s*:\s*(.*)$',parts[i])
                    if m and not parts[i].startswith('{'): parts[i]='{%s: %s}'%(m.group(1),m.group(2))
                new.append('\n'.join(parts))
            c['i'][L]=new
    # headings with an em dash -> colon
    for L,v in list(c['t'].items()):
        if re.search(r'(کتب|books|Nouveaux livres|كتب جديدة|বই|किताबें|પુસ્તકો)\s*[—-]\s',v) and c['id'] in HEAD: pass
open('news.json','w',encoding='utf8').write(J(nj))
h=open('index.html',encoding='utf8').read()
for c in nj:
    m=re.search(r'\n    \{"id":"'+re.escape(c['id'])+r'".*?\},?\n(?=    \{"id"|\s*\])',h)
    if not m: print('no inline copy for',c['id']);continue
    h=h[:m.start()+1]+'    '+J(c)+',\n'+h[m.end():]
open('index.html','w',encoding='utf8').write(h)
print('unknown/no author:',sorted(set(map(str,unknown))))
