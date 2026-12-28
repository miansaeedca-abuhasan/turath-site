#!/usr/bin/env python3
"""27-12-2026: news cards «نئی کتب: گجراتی ترجمہ» / «پشتو ترجمہ» for Bukhari, Muslim, Shamail, Abu Dawud, Tirmidhi (gu / ps layers). Cards 20261227zj (gu), 20261227zk (ps). Idempotent."""
import json,re
src=open('tools/news_unify.py',encoding='utf8').read();src=src[:src.index("nj=json.load(open('news.json'")]
g={'__file__':'tools/news_unify.py'};exec(src,g)
name,author,cnt,CNT,AU,LG=g['name'],g['author'],g['cnt'],g['CNT'],g['AU'],g['LG']
BOOKS=['bukhari','muslim','shamail','abudawud','tirmidhi','nasai','ibnmajah','muwattaansar','darimi','sh9771']
BL={'hi':['darimi','sh9771'],'rur':['darimi','sh9771']}
NM={'hi':('ہندی','هندية','Hindi','হিন্দি','हिन्दी','હિન્દી','hindi','हिन्दी'),'rur':('رومن اردو','أردو بالحروف اللاتينية','Roman Urdu','রোমান উর্দু','रोमन उर्दू','રોમન ઉર્દૂ','ourdou romanisé','Roman Urdu'),'gu':('گجراتی','غوجاراتية','Gujarati','গুজরাটি','गुजराती','ગુજરાતી','gujarati','ગુજરાતી'),'ps':('پشتو','بشتوية','Pashto','পশতু','पश्तो','પશ્તો','pachto','پښتو')}
OLD={'ur':'آذربائیجانی','ar':'أذربيجانية','en':'Azerbaijani','bn':'আজারবাইজানি','hi':'अज़रबैजानी','gu':'અઝરબૈજાની','fr':'azerbaïdjanaise','*':'Azərbaycanca'}
n=json.loads(open('news.json',encoding='utf8').read());base=[c for c in n if c['id']=='20261227z'][0]
def mk(cid,lg):
    c=json.loads(json.dumps(base));c['id']=cid;nm=dict(zip(['ur','ar','en','bn','hi','gu','fr'],NM[lg][:7]))
    for u,v in c['t'].items():
        o=OLD.get(u,OLD['*']);assert o in v;c['t'][u]=v.replace(o,nm.get(u,NM[lg][7]))
    c['i']={};BK=BL.get(lg,BOOKS);c['l']=['#/s/'+k for k in BK]
    for u in base['i']:
        L=u if u in LG else None;lines=[]
        for k in BK:
            r=g['REG'][k];nu=cnt(k,lg);ns='{:,}'.format(nu);LL=L or 'en'
            line=name(r,LL)+' (%s %s)'%(ns,CNT[LL]);a=author(k,r,LL)
            if a: line+='\n{%s: %s}'%(AU[LL],a)
            lines.append(line)
        FIXN={'hi':('सुनन अद-दारक़ुत्नी','इमाम दारक़ुत्नी'),'gu':('સુનન અદ-દારકુત્ની','ઇમામ દારકુત્ની')}
        if u in FIXN and 'sh9771' in BK:
            j=BK.index('sh9771');t=lines[j].split('\n');t[0]=t[0].replace('Sunan ad-Daraqutni',FIXN[u][0]);t[1]=t[1].replace('Ad-Daraqutni',FIXN[u][1]);lines[j]='\n'.join(t)
        c['i'][u]=lines
    return c
n=[c for c in n if c['id'] not in('20261227zj','20261227zk','20261227zl','20261227zm')];ids={c['id'] for c in n}
new=[mk(i,l) for i,l in (('20261227zm','rur'),('20261227zl','hi'),('20261227zk','ps'),('20261227zj','gu')) if i not in ids]
n=new+n;open('news.json','w',encoding='utf-8').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
h=[l for l in open('index.html',encoding='utf-8').read().split('\n') if not re.match(r'\s*\{"id":"20261227z[jklm]"',l)]
j=[k for k,l in enumerate(h) if l.lstrip().startswith('{"id":"20261227zi"')][0];pre=h[j][:len(h[j])-len(h[j].lstrip())]
h[j:j]=[pre+json.dumps(c,ensure_ascii=False,separators=(',',':'))+',' for c in new]
open('index.html','w',encoding='utf-8').write('\n'.join(h));print('cards',len(new))
for c in new: print(c['id'],c['t']['ur'],c['i']['ur'][2].replace('\n',' | '),'||',c['i']['gu'][3].replace('\n',' | '))
