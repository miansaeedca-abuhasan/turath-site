"""Adds «المستعذب من فرائد الأقوال والحكم» (owner docx 25-12-2026, parsed to entries.json) to the book shadharat as 4 new sections (rows 151+).
Run from repo root: python3 tools/addbook/shadharat_guldasta/build.py  (then tools/rehash.py, bump sw.js)."""
import json,re,sys,glob
sys.path.insert(0,'tools/addbook/newlang');sys.path.insert(0,'tools/pages')
from lib import write_files,jd
E=json.load(open('tools/addbook/shadharat_guldasta/entries.json',encoding='utf8'))
AD=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
HOLD=re.compile('النورسي|سيد قطب|الشاذلي|الكواكبي|رشيد رضا|الغزالي|الماوردي|السبكي|الحليمي|الصوفي|حمدون|الواقدي|محمد عبده|الأفغاني|حسن البنا|المودودي|ابن عربي|الحلاج|نورسی|سید قطب|شاذلی|غزالی|ماوردی|سبکی|واقدی|صوفی')
SP=re.compile(r'^[«"\s]*(?:(?:ف|و)?(?:قال|قالت|سئل|يقول|نقل|روى|روي|ذكر|عن|كتب|قول|أخرج|وصف|يروي|نصح|وقال|فائدة[^:]*للإمام|تأمل قول[^:]*?|ومن كلام|من كلام|وفي كلام)\s+)?(?:(?:الإمام|الحافظ|العلامة|الشيخ|شيخ الإسلام|الأديب|المؤرخ|أبو|الفقيه|المحدث)\s+)*([^:«»{}،,]{2,70}?)\s*(رحمه الله|رحمهما الله|رحمهم الله|رحمها الله|رضي الله عنه|رضي الله عنهما|رضي الله عنها|قدس الله روحه|عليه رحمة الله)')
TAB=['الشعبي','جرير بن حازم','الحسن البصري','الحسن رحمه','الزهري','سعيد بن المسيب','سفيان الثوري','مطر الوراق','سعيد بن جبير','أبي قلابة','نافع رحمه','خالد بن أسلم','مالك رحمه','عاصم الأحول','النخعي','الأوزاعي','أبو حنيفة','سفيان بن عيينة','سفيان رحمه','الوليد بن مسلم','الشافعي','أحمد رحمه','ابن المبارك','يحيى بن معين','بكر المزني','عبد الرحمن الأحول','محمد بن مسعر','أبي الأحوص','عمرو الأنماطي','الربيع رحمه','عقبة بن مسلم','مالك بن أنس','البخاري ومسلم','أبي قلابة','عبد الله بن المبارك']
def sp(ar):
    m=SP.search(ar[:140])
    if m and len(m.group(1).split())<=7 and not re.search(r'\b(قال|عن|قالت)\b',m.group(1)): return m.group(1)+' '+m.group(2)
G=[[],[],[],[]];held=[]
for e in E:
    r=e['rest']
    if len(r)==3: tu,ar,ub=r
    elif e['n']=='۱۶۸': tu,ar,ub='',r[0],r[1]
    elif len(r)==2: tu,ar,ub='',r[0],r[1]
    else: tu,ar,ub='',r[0],''
    if e['n']=='۱۶۸': tu='';ar=ar.strip()
    if HOLD.search(ar[:300]+ub[:200]+tu): held.append(e['n']);continue
    s=sp(ar)
    if s and 'رضي الله عن' in s: g=0
    elif s and any(t in s for t in TAB): g=1
    elif s: g=2
    else: g=3
    m=re.search(r'\{([^{}]*)\}\s*$',ar.strip())
    src=m.group(1).strip() if m else ''
    if m: ar=ar.strip()[:m.start()].strip()
    ub=re.sub(r'“([^”]*)”',r'’’\1‘‘',ub);ub=re.sub(r'[0-9]',lambda c:c.group().translate(AD),ub)
    G[g].append((e['n'],e['ar_title'],tu,ar,src,ub))
print('groups',[len(x) for x in G],'held',len(held),held)
names=[('صحابہ کرام رضی اللہ عنہم کے مزید اقوال','من أقوال الصحابة رضي الله عنهم (من «المستعذب»)',
 {'en':'More sayings of the Companions (may Allah be pleased with them)','bn':'সাহাবায়ে কেরামের আরও বাণী (রাদিয়াল্লাহু আনহুম)','hi':'सहाबा किराम के और अक़वाल (रज़ियल्लाहु अन्हुम)','gu':'સહાબાના વધુ કથનો (રઝિયલ્લાહુ અન્હુમ)','fr':'Autres paroles des Compagnons (r.a.)'}),
 ('تابعین اور سلف صالحین رحمہم اللہ کے مزید اقوال','من أقوال التابعين والسلف رحمهم الله (من «المستعذب»)',
 {'en':'More sayings of the Tabi\'in and the Salaf (may Allah have mercy on them)','bn':'তাবেঈন ও সালাফের আরও বাণী (রাহিমাহুমুল্লাহ)','hi':'ताबिईन और सलफ़ के और अक़वाल (रहिमहुमुल्लाह)','gu':'તાબિઈન અને સલફના વધુ કથનો (રહિમહુમુલ્લાહ)','fr':'Autres paroles des Tabi‘în et des Salaf (r.h.)'}),
 ('بعد کے علماء اور اہل علم کی حکمت بھری باتیں','من حكم العلماء وأهل العلم بعد السلف (من «المستعذب»)',
 {'en':'Words of wisdom from later scholars','bn':'পরবর্তী আলেমদের হিকমতপূর্ণ কথা','hi':'बाद के उलमा की हिकमत भरी बातें','gu':'પછીના ઉલમાની હિકમતભરી વાતો','fr':'Paroles de sagesse des savants postérieurs'}),
 ('متفرق حکمت آموز واقعات اور باتیں','حكم ومواعظ وقصص متفرقة (من «المستعذب»)',
 {'en':'Miscellaneous wise stories and sayings','bn':'বিবিধ শিক্ষণীয় ঘটনা ও কথা','hi':'विविध हिकमत भरे वाक़ेआत और बातें','gu':'વિવિધ બોધદાયક ઘટનાઓ અને વાતો','fr':'Récits et paroles de sagesse divers'})]
def rd(lang):
    fn=glob.glob('coll/shadharat_%s_*'%lang)[0];s=open(fn,encoding='utf8').read()
    return json.loads(s[s.index('",[',s.index(',"')+2)+2:s.rindex(')')])
ar_rows=rd('ar');ur_rows=rd('ur');assert len(ar_rows)==150==len(ur_rows)
i=151;secs=[];kinds=''
for gi,g in enumerate(G):
    a=i
    for n,at,tu,ar,src,ub in g:
        ar_rows.append([i,'§'+at+'\n'+ar,src or 'المستعذب من فرائد الأقوال والحكم']);ur_rows.append([i,('§'+tu+'\n' if tu else '')+ub]);i+=1
    kinds+=('s' if gi==0 else 't')*len(g)
    secs.append([82+gi,names[gi][0],a,i-1,names[gi][1],{k:v for k,v in names[gi][2].items()}])
fa=write_files('shadharat','ar',ar_rows);fu=write_files('shadharat','ur',ur_rows)
s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
B=[x for x in A if x['key']=='shadharat'][0]
B['files']['ar']=[[a,b,n] for a,b,n,_,_ in fa];B['files']['ur']=[[a,b,n] for a,b,n,_,_ in fu]
B['count']=i-1;B['kind']+=kinds
B['sections']=[x for x in B['sections'] if x[0]<82]+[[x[0],x[1],x[2],x[3],x[4],x[5]] for x in secs]
B['heads']=[h for h in B['heads'] if h[0]<82]+[[x[0],x[1],x[4]] for x in secs]
for l in ('ar','en','bn','hi','gu','fr'):
    B['secL'][l]=B['secL'][l][:81]+[(x[4] if l=='ar' else x[5][l]) for x in secs]
    B['headsL'][l]=B['headsL'][l][:2]+[(x[4] if l=='ar' else x[5][l]) for x in secs]
open('coll/index.js','w',encoding='utf-8').write('COLLS('+jd(A)+')')
o=json.load(open('offline.json',encoding='utf-8'))
g=[x for x in o['groups'] if x['id']=='c_shadharat'][0]
g['f']=[f for f in g['f'] if '/shadharat_ar_' not in f[0] and '/shadharat_ur_' not in f[0]]+[['coll/'+n,h,'coll/'+n,sz] for fl in (fa,fu) for a,b,n,sz,h in fl]
g['b']=sum(f[3] for f in g['f']);open('offline.json','w',encoding='utf-8').write(jd(o))
print('rows',i-1)
