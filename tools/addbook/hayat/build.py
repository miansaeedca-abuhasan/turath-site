#!/usr/bin/env python3
"""Hayat as-Sahaba (Maulana Muhammad Yusuf Kandhlawi) Urdu `hayatussahabaur` + English `hayatussahabaen` (owner 28-12-2026).
Input: owner's 6 JSON (Hayat_Us_Sahaba_{Urdu,English}_Vol{1,2,3}_*.json: book/author/translator/publisher/volume/front_matter{key:{text,footnotes}}/chapters[{title,sections[{heading,text,footnotes[{number,text}]}]}]).
usage: python3 tools/addbook/hayat/build.py <folder with the 6 JSON>   then tools/rehash.py, bump sw.js, tests/hayat_sahaba_full.js
Row = one JSON section («§heading» + paragraphs, notes in ext.fn). Sections = front matter + every chapter; registry `vols` = 3 volume tabs.
Urdu: glyph marks ➀… → (n) (sequential when mark count = note count, else by the glyph's own value; unmatched marks dropped, unmatched notes unnumbered), ” “ → ’’ ‘‘, «حضرت» before a clear Companion → سیدنا/سیدہ."""
import json,re,sys,os,glob,hashlib
D=sys.argv[1]
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
def cls(): return ''.join(chr(a)+'-'+chr(b) for a,b in [(0x2776,0x277f),(0x2780,0x2789),(0x2460,0x2473),(0x3251,0x325f),(0x32b1,0x32bf)])
MK=re.compile(r'[ ]?(['+cls()+r']|[۰-۹0-9]+⃝)')
def val(m):
    if m.endswith('⃝'): return int(m[:-1].translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')))
    o=ord(m)
    if 0x2776<=o<=0x277f: return o-0x2776+1
    if 0x2780<=o<=0x2789: return o-0x2780+1
    if 0x2460<=o<=0x2473: return o-0x2460+1
    if 0x3251<=o<=0x325f: return o-0x3251+21
    if 0x32b1<=o<=0x32bf: return o-0x32b1+36
NAME=r'(?:[^\s۔،؛:؟!”“\'’‘()\[\]]+\s){0,4}?'
def sayyidna(t):
    t=re.sub(r'حضرت (?=('+NAME+r')رضی اللہ (?:تعالیٰ )?عنہا)',r'سیدہ ',t)
    t=re.sub(r'حضرت (?=('+NAME+r')رضی اللہ (?:تعالیٰ )?عنہ[مٰما]*(?![ا-ی]))',r'سیدنا ',t)
    return t
def quotes(t):
    t=t.replace('”','’’').replace('“','‘‘')
    out=[];o=True
    for ch in t:
        if ch=='"': out.append('‘‘' if not o else '’’');o=not o    # placeholder, fixed below
        else: out.append(ch)
    return ''.join(out)
def urq(t):
    # straight quotes alternate per paragraph: first opens
    res=[]
    for line in t.split('\n'):
        n=[0]
        def f(m):
            n[0]+=1; return '’’' if n[0]%2==1 else '‘‘'
        res.append(re.sub('"',f,line.replace('”','’’').replace('“','‘‘')))
    return '\n'.join(res)
def urclean(t): return sayyidna(urq(t))
DIG=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
rep=[]
OVR=json.load(open(os.path.join('tools','addbook','hayat','notes_fix.json'),encoding='utf-8'))
def pair(markers,notes):
    # greedy: note n pairs with the next printed marker value; notes without a mark stay unnumbered
    res=[];i=0
    for f in notes:
        if i<len(markers) and f['n']==markers[i]: res.append(True);i+=1
        else: res.append(False)
    return res if i==len(markers) else None
def build(lang):
    fs=[sorted(glob.glob(D+'/*Hayat_Us_Sahaba_%s_Vol%d_*.json'%(lang,v)))[-1] for v in (1,2,3)]
    rows=[];secs=[];vols=[]
    def fnbox(nn,marks_in=None):
        out=[]
        for f in nn:
            tx=re.sub(r'\s+',' ',f['text']).strip()
            if lang=='Urdu': tx=urclean(tx)
            out.append(('(%d) %s'%(f['number'],tx)) if f.get('number') is not None else tx)
        return '\n'.join(out)
    def addrow(head,text,nn,where):
        text=re.sub(r'\n\s*\n+','\n',text.strip())
        if lang=='English' and where=='v2 c1 s2' and not re.search(r'\(1\)',text): text+='(1)'
        ov=OVR.get(where) if lang=='Urdu' else None
        if ov:
            found=list(MK.finditer(text))
            if ov['drop_first']: found=found[1:]; text=text[:0]+MK.sub('',text,count=1)
            pr=([i not in ov['unmarked'] for i in range(len(ov['notes']))] if 'unmarked' in ov else pair(ov['markers'],ov['notes']))
            if pr is not None and sum(pr)!=len(ov['markers']): pr=None
            if pr is not None and len(MK.findall(text))==len(ov['markers']):
                k=0;nn=[]
                for f,ok in zip(ov['notes'],pr):
                    if ok: k+=1; nn.append({'number':k,'text':f['text']})
                    else: nn.append({'number':None,'text':f['text']})
                it=iter(range(1,k+1)); text=MK.sub(lambda m:' (%d)'%next(it),text)
                text=urclean(text); head=urclean(head)
                t=('§'+head.strip()+'\n' if head.strip() else '')+text
                r=[len(rows)+1,t]; b=fnbox(nn)
                if b: r.append(b)
                rows.append(r); rep.append('%s: corrected notes applied (%d marks, %d notes)'%(where,k,len(nn))); return
            rep.append('%s: override NOT applied'%where)
        if lang=='Urdu':
            ms=[val(m.group(1)) for m in MK.finditer(text)]
            nums=[f['number'] for f in nn]
            if len(ms)==len(nn):
                it=iter(nums); text=MK.sub(lambda m:' (%d)'%next(it),text)
            else:
                rep.append('%s: marks %d notes %d'%(where,len(ms),len(nn)))
                have=set(nums)
                text=MK.sub(lambda m:(' (%d)'%val(m.group(1))) if val(m.group(1)) in have else '',text)
            text=urclean(text); head=urclean(head)
        t=('§'+head.strip()+'\n' if head.strip() else '')+text
        r=[len(rows)+1,t]; b=fnbox(nn)
        if b: r.append(b)
        rows.append(r)
    for vi,f in enumerate(fs):
        d=json.load(open(f,encoding='utf-8'))
        if vi==0:
            first=len(rows)+1
            FM={'Urdu':{'arz_e_mutarjim':'عرض مترجم','muqaddima_e_kitab':'مقدمہ کتاب','pesh_lafz':'پیش لفظ'},
                'English':{'foreword_to_original_arabic_edition':'Foreword to Original Arabic Edition','foreword_to_the_urdu_edition':'Foreword to the Urdu Edition','foreword_by_the_urdu_translator':'Foreword by the Urdu Translator','foreword_to_english_translation':'Foreword to English Translation','brief_history':'Brief History','his_thoughts':'His Thoughts'}}[lang]
            for k,v in d['front_matter'].items():
                title=FM[k]; lines=v['text'].split('\n')
                norm=lambda s:re.sub(r'\W','',s).lower()
                lines=[l for l in lines if norm(l)!=norm(title)]
                addrow(title,'\n'.join(lines),v.get('footnotes',[]),'front '+k)
            secs.append([1,'ابتدائی صفحات' if lang=='Urdu' else 'Forewords',first,len(rows)])
        vols.append([('جلد %d'%(vi+1)) if lang=='Urdu' else 'Volume %d'%(vi+1),len(secs)+1])
        for ci,c in enumerate(d['chapters']):
            first=len(rows)+1
            for si,s in enumerate(c['sections']):
                addrow(s['heading'],s['text'],s['footnotes'],'v%d c%d s%d'%(vi+1,ci+1,si+1))
            ti=c['title'].strip()
            if lang=='Urdu': ti=urclean(ti)
            secs.append([len(secs)+1,ti,first,len(rows)])
    return rows,secs,vols
def jd(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
for lang,key,l in (('Urdu','hayatussahabaur','ur'),('English','hayatussahabaen','en')):
    rows,secs,vols=build(lang)
    for f in glob.glob('coll/%s_*'%key): os.remove(f)
    files=[];cur=[];size=0
    def fl():
        global cur,size
        if not cur: return
        body='COLLDATA("%s","%s",%s)'%(key,l,jd([[r[0],r[1],'',{'fn':r[2]}] if len(r)>2 else [r[0],r[1]] for r in cur]))
        h=hashlib.md5(body.encode()).hexdigest()
        name='%s_%s_%d_%s.js'%(key,l,len(files)+1,h[:6]);open('coll/'+name,'w',encoding='utf-8').write(body)
        files.append([cur[0][0],cur[-1][0],name,len(body.encode()),h[:10]]);cur=[];size=0
    for r in rows:
        cur.append(r);size+=len(r[1])+(len(r[2]) if len(r)>2 else 0)
        if size>180000: fl()
    fl()
    ur=l=='ur'
    entry={"key":key,"ar":"حياة الصحابة","ur":"حیاۃ الصحابہ رضی اللہ عنہم" if ur else "حیاۃ الصحابہ (انگریزی ترجمہ)","en":"Hayatus Sahabah: The Lives of the Sahabah",
     "sub":{"ur":"مولانا محمد یوسف کاندھلوی؛ اردو ترجمہ: مولانا محمد احسان الحق؛ دار الاشاعت، کراچی" if ur else "مولانا محمد یوسف کاندھلوی؛ انگریزی ترجمہ: مفتی افضل حسین الیاس",
            "ar":"الشيخ محمد يوسف الكاندهلوي","en":"Maulana Muhammad Yusuf Kandhlawi; "+("Urdu translation: Maulana Muhammad Ihsanul Haq" if ur else "English translation: Mufti Afzal Hoosen Elias")},
     "sections":secs,"prose":True,"langs":[l],"files":{l:[[a,b,n] for a,b,n,_,_ in files]},"count":len(rows),"vols":vols,
     "author":["kandhlawi","محمد يوسف الكاندهلوي","مولانا محمد یوسف کاندھلوی","Maulana Muhammad Yusuf Kandhlawi",1384],
     "pub":{"ur":"دار الاشاعت، کراچی","ar":"دار الإشاعت، كراتشي","en":"Darul Ishaat, Karachi"} if ur else {"ur":"زم زم پبلشرز / اسلامک بک سروس","ar":"زم زم ناشرون","en":"Zam Zam Publishers / Islamic Book Service"}}
    s=open('coll/index.js',encoding='utf-8').read();A=json.loads(s[s.index('COLLS(')+6:s.rindex(')')])
    A=[e for e in A if e['key']!=key];A.append(entry)
    open('coll/index.js','w',encoding='utf-8').write('COLLS('+json.dumps(A,ensure_ascii=False,separators=(',',':'))+')')
    o=json.load(open('offline.json',encoding='utf-8'));o['groups']=[g for g in o['groups'] if g['id']!='c_'+key]
    o['groups'].append({"id":"c_"+key,"k":"books","n":{"ur":entry['ur'],"en":entry['en'],"ar":entry['ar']},"f":[['coll/'+n,h,'coll/'+n,sz] for a,b,n,sz,h in files],"b":sum(f[3] for f in files)})
    json.dump(o,open('offline.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    print(key,len(rows),'rows',len(secs),'secs',len(files),'files')
open('/tmp/hayat_report.txt','w').write('\n'.join(rep));print('report',len(rep))
