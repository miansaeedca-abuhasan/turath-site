#!/usr/bin/env python3
"""Register the six new interface languages (rur Roman Urdu, ta Tamil, id Indonesian, tr Turkish, de German, bs Bosnian) in index.html (25-12-2026).
Run ONCE on the committed index.html (it refuses when /*NEWUI*/ is already there). Dictionaries: tools/ui_new/<code>.py (S, GRADE, KIND, FIELD, TJ)."""
import sys,json,importlib,re
sys.path.insert(0,'tools/ui_new')
NEW=['rur','ta','id','tr','de','bs']
# names of the six new languages in every interface language
NLN={
'ur':dict(rur='رومن اردو',ta='تامل',id='انڈونیشی',tr='ترکی',de='جرمن',bs='بوسنیائی'),
'ar':dict(rur='الأردية اللاتينية',ta='التاميلية',id='الإندونيسية',tr='التركية',de='الألمانية',bs='البوسنية'),
'en':dict(rur='Roman Urdu',ta='Tamil',id='Indonesian',tr='Turkish',de='German',bs='Bosnian'),
'bn':dict(rur='রোমান উর্দু',ta='তামিল',id='ইন্দোনেশীয়',tr='তুর্কি',de='জার্মান',bs='বসনীয়'),
'hi':dict(rur='रोमन उर्दू',ta='तमिल',id='इंडोनेशियाई',tr='तुर्की',de='जर्मन',bs='बोस्नियाई'),
'gu':dict(rur='રોમન ઉર્દૂ',ta='તમિલ',id='ઇન્ડોનેશિયન',tr='તુર્કી',de='જર્મન',bs='બોસ્નિયન'),
'fr':dict(rur='Ourdou romanisé',ta='Tamoul',id='Indonésien',tr='Turc',de='Allemand',bs='Bosniaque'),
'ne':dict(rur='रोमन उर्दू',ta='तमिल',id='इन्डोनेसियाली',tr='टर्की',de='जर्मन',bs='बोस्नियाली'),
'rur':dict(rur='Roman Urdu',ta='Tamil',id='Indonesian',tr='Turki',de='Jarman',bs='Bosnian'),
'ta':dict(rur='ரோமன் உருது',ta='தமிழ்',id='இந்தோனேசியம்',tr='துருக்கியம்',de='ஜெர்மன்',bs='போஸ்னியன்'),
'id':dict(rur='Urdu Romawi',ta='Tamil',id='Indonesia',tr='Turki',de='Jerman',bs='Bosnia'),
'tr':dict(rur='Romanize Urduca',ta='Tamilce',id='Endonezce',tr='Türkçe',de='Almanca',bs='Boşnakça'),
'de':dict(rur='Romanisiertes Urdu',ta='Tamil',id='Indonesisch',tr='Türkisch',de='Deutsch',bs='Bosnisch'),
'bs':dict(rur='Romanizirani urdu',ta='Tamilski',id='Indonezijski',tr='Turski',de='Njemački',bs='Bosanski')}
# names of the older languages inside each new interface language
OLN={
'rur':dict(ur='Urdu',ar='Arabi',en='Angrezi',bn='Bangla',hi='Hindi',gu='Gujarati',fr='Faransisi',ne='Nepali',pa='Punjabi'),
'ta':dict(ur='உருது',ar='அரபு',en='ஆங்கிலம்',bn='வங்காளம்',hi='இந்தி',gu='குஜராத்தி',fr='பிரெஞ்சு',ne='நேபாளி',pa='பஞ்சாபி'),
'id':dict(ur='Urdu',ar='Arab',en='Inggris',bn='Bengali',hi='Hindi',gu='Gujarati',fr='Prancis',ne='Nepal',pa='Punjabi'),
'tr':dict(ur='Urduca',ar='Arapça',en='İngilizce',bn='Bengalce',hi='Hintçe',gu='Gucaratça',fr='Fransızca',ne='Nepalce',pa='Pencapça'),
'de':dict(ur='Urdu',ar='Arabisch',en='Englisch',bn='Bengalisch',hi='Hindi',gu='Gujarati',fr='Französisch',ne='Nepalesisch',pa='Pandschabi'),
'bs':dict(ur='Urdu',ar='Arapski',en='Engleski',bn='Bengalski',hi='Hindi',gu='Gudžaratski',fr='Francuski',ne='Nepalski',pa='Pandžapski')}
NATIVE=[('rur','Roman Urdu'),('ta','தமிழ்'),('id','Bahasa Indonesia'),('tr','Türkçe'),('de','Deutsch'),('bs','Bosanski')]
NXN=dict(rur=['Seerat','Dua o Azkaar'],ta=['ஸீரா','துஆக்கள்'],id=['Sirah','Doa'],tr=['Siyer','Dualar'],de=['Sira','Bittgebete'],bs=['Sira','Dove'])
LOC=dict(rur='en-GB',ta='ta',id='id',tr='tr',de='de',bs='bs')
FNT={'ta':'"Noto Sans Tamil","Latha","Nirmala UI"'}
js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
s=open('index.html',encoding='utf-8').read()
assert '/*NEWUI*/' not in s,'already wired'
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:70],s.count(a))
    s=s.replace(a,b)
# 1 allowed UI list + helper block + T()
rep("if(!['ur','en','ar','bn','hi','gu','fr','ne'].includes(ui))ui='en';",
    "/*NEWUI*/const NLC=['rur','ta','id','tr','de','bs'];const NLN=%s,OLN=%s;\nconst NLX=t=>{Object.keys(t).forEach(u=>{if(NLN[u])NLC.forEach(l=>{if(t[u][l]===undefined)t[u][l]=NLN[u][l];});});NLC.forEach(u=>{if(!t[u])t[u]=Object.assign({},OLN[u],NLN[u]);});return t;};   // owner 25-12-2026: Roman Urdu, Tamil, Indonesian, Turkish, German, Bosnian\nif(!['ur','en','ar','bn','hi','gu','fr','ne'].concat(NLC).includes(ui))ui='en';"%(js(NLN),js(OLN)))
rep("return k==='langs'&&v&&!v.ne?Object.assign({},v,{ne:NEN[ui]||'Nepali'}):v;};",
    "return k==='langs'&&v?Object.assign({},NLN[ui]||NLN.en,v.ne?{}:{ne:NEN[ui]||'Nepali'},v):v;};")
# 2 dictionaries after the Nepali one
lines=s.split('\n');ix=[i for i,l in enumerate(lines) if l.startswith('I.ne=I.ne||{};')][0]
blk=[]
for u in NEW:
    m=importlib.import_module(u);d=dict(m.S)
    d['grade']=m.GRADE;d['kind']=m.KIND;d['field']=m.FIELD;d['tjNames']=m.TJ
    d['langs']=dict(Object_=None) if False else dict(OLN[u],**{l:NLN[u][l] for l in NEW},ar=OLN[u]['ar'])
    d['langs'][u]=NLN[u][u]
    # the language's own name in its interface for the interface itself
    blk.append("I.%s=I.%s||{};Object.assign(I.%s,%s);"%(u,u,u,js(d)))
lines[ix+1:ix+1]=blk
s='\n'.join(lines)
# 3 name tables
def after(line_start,call,anchor_end=None):
    global s
    L=s.split('\n');i=[k for k,l in enumerate(L) if l.startswith(line_start)];assert len(i)==1,(line_start,len(i));L.insert(i[0]+1,call);s='\n'.join(L)
after("const LGN={","NLX(LGN);")
rep("['fr','Français','fr'],['ne','नेपाली','ne']];","['fr','Français','fr'],['ne','नेपाली','ne']"+''.join(",['%s','%s','%s']"%(k,n,k) for k,n in NATIVE)+"];")
rep("const LANG_EN={ur:'Urdu',ar:'Arabic',en:'English',bn:'Bangla',hi:'Hindi',gu:'Gujarati',fr:'French',ne:'Nepali'};",
    "const LANG_EN={ur:'Urdu',ar:'Arabic',en:'English',bn:'Bangla',hi:'Hindi',gu:'Gujarati',fr:'French',ne:'Nepali',rur:'Roman Urdu',ta:'Tamil',id:'Indonesian',tr:'Turkish',de:'German',bs:'Bosnian'};")
rep("['fr','Français'],['ne','नेपाली']];\n","['fr','Français'],['ne','नेपाली']"+''.join(",['%s','%s']"%(k,n) for k,n in NATIVE)+"];\n")
rep("ne:['सीरा','दुआ']}[ui]||['Seerah','Duas'];","ne:['सीरा','दुआ'],"+','.join("%s:%s"%(k,js(v)) for k,v in NXN.items())+"}[ui]||['Seerah','Duas'];")
rep("fr:'fr',ne:'ne'}[ui]||'en-GB';","fr:'fr',ne:'ne',"+','.join("%s:'%s'"%(k,v) for k,v in LOC.items())+"}[ui]||'en-GB';")
rep("const UIS = ['ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne'];","const UIS = ['ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne', 'rur', 'ta', 'id', 'tr', 'de', 'bs'];")
rep("['ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne', 'fa', 'tr'].sort","['ur', 'ar', 'en', 'bn', 'hi', 'gu', 'fr', 'ne', 'fa', 'tr', 'rur', 'ta', 'id', 'de', 'bs'].sort",3)
rep("['bn', 'hi', 'gu', 'ne', 'fr', 'pa'].forEach(lg =>","['bn', 'hi', 'gu', 'ne', 'fr', 'pa', 'rur', 'ta', 'id', 'tr', 'de', 'bs'].forEach(lg =>")
rep("for (const l of ['ar', 'ur', 'en', 'bn', 'hi', 'gu', 'fr', 'pa', 'ne']) {","for (const l of ['ar', 'ur', 'en', 'bn', 'hi', 'gu', 'fr', 'pa', 'ne', 'rur', 'ta', 'id', 'tr', 'de', 'bs']) {")
rep("['ur', 'en', 'bn', 'hi', 'gu', 'fr', 'pa'].forEach(l => { const r = row(b, l, n);","['ur', 'en', 'bn', 'hi', 'gu', 'fr', 'pa', 'rur', 'ta', 'id', 'tr', 'de', 'bs'].forEach(l => { const r = row(b, l, n);")
rep("['bn', 'fr', 'hi'].includes(ui) && b.langs.includes(ui))) return [ui];","['bn', 'fr', 'hi'].concat(NLC).includes(ui) && b.langs.includes(ui))) return [ui];")
rep("(b.trnx && ['bn', 'fr', 'hi'].includes(ui))) && lang) {","(b.trnx && ['bn', 'fr', 'hi'].concat(NLC).includes(ui))) && lang) {")
rep("    fr: {ur: 'Ourdou', en: 'Anglais', bn: 'Bengali', hi: 'Hindi', gu: 'Gujarati', fr: 'Français', ne: 'Népalais'}};\n","    fr: {ur: 'Ourdou', en: 'Anglais', bn: 'Bengali', hi: 'Hindi', gu: 'Gujarati', fr: 'Français', ne: 'Népalais'}};\n  NLX(LNAMES);\n")
rep("const LANGS = [['ur', 'اردو'], ['en', 'English'], ['ar', 'العربية'], ['bn', 'বাংলা'], ['hi', 'हिन्दी'], ['gu', 'ગુજરાતી'], ['fr', 'Français'], ['ne', 'नेपाली']];","const LANGS = [['ur', 'اردو'], ['en', 'English'], ['ar', 'العربية'], ['bn', 'বাংলা'], ['hi', 'हिन्दी'], ['gu', 'ગુજરાતી'], ['fr', 'Français'], ['ne', 'नेपाली']"+''.join(",['%s','%s']"%(k,n) for k,n in NATIVE)+"];")
rep("langs.replaceChildren(...['ur','ar','en','bn','hi','gu','fr','ne'].filter(","langs.replaceChildren(...['ur','ar','en','bn','hi','gu','fr','ne'].concat(NLC).filter(")
# quiz questions: English for the new interface languages (no questions translated yet)
rep("const ql = ui === 'ne' ? 'hi' : ui,","const ql = ui === 'ne' ? 'hi' : NLC.includes(ui) ? 'en' : ui,")
rep("(ui === 'hi' || ui === 'ne') ? '\"Noto Serif Devanagari\", serif'","(ui === 'hi' || ui === 'ne') ? '\"Noto Serif Devanagari\", serif' : ui === 'ta' ? '\"Noto Sans Tamil\", \"Latha\", serif'")
# CSS font for Tamil
rep("html[lang=hi] body,html[lang=ne] body{","html[lang=ta] body{font:16px/1.8 \"Noto Sans Tamil\",\"Latha\",\"Nirmala UI\",var(--sans)}html[lang=hi] body,html[lang=ne] body{")
open('index.html','w',encoding='utf-8').write(s)
print('wired')
