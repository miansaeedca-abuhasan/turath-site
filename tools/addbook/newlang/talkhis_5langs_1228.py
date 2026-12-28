#!/usr/bin/env python3
"""28-12-2026: Talkhis layers as my kn sd si (Assamese Burmese Kannada Sindhi Sinhala): index.html lists + report note, 5 news cards 20261228a..e cloned from card 20261227zs. Idempotent."""
import json,re
L=['as','my','kn','sd','si'];CID=dict(zip(L,['20261228a','20261228b','20261228c','20261228d','20261228e']))
LEN={'as':'Assamese','my':'Burmese','kn':'Kannada','sd':'Sindhi','si':'Sinhala'}
XLN={'as':'অসমীয়া','my':'မြန်မာ','kn':'ಕನ್ನಡ','sd':'سنڌي','si':'සිංහල'}
RN={'as':['এই অনুবাদত কোনো ভুল দেখা পালে, অনুগ্ৰহ কৰি সেয়া দেখুৱাই আমাক জনাব, যাতে আমি তাক শুধৰাব পাৰোঁ। জাযাকুমুল্লাহু খাইৰান।','অভিযোগ কৰক','বন্ধ কৰক'],
'my':['ဤဘာသာပြန်ချက်တွင် အမှားတစ်စုံတစ်ရာ တွေ့ပါက ထောက်ပြ၍ ကျွန်ုပ်တို့အား အကြောင်းကြားပေးပါ။ ကျွန်ုပ်တို့ ပြင်ဆင်နိုင်ပါမည်။ ဇာဇာကုမလ္လာဟု ခိုင်ရန်။','တိုင်ကြားရန်','ပိတ်ရန်'],
'kn':['ಈ ಅನುವಾದದಲ್ಲಿ ಯಾವುದೇ ತಪ್ಪು ಕಂಡುಬಂದರೆ, ದಯವಿಟ್ಟು ಅದನ್ನು ಸೂಚಿಸಿ ನಮಗೆ ತಿಳಿಸಿ, ನಾವು ಅದನ್ನು ಸರಿಪಡಿಸುತ್ತೇವೆ. ಜಝಾಕುಮುಲ್ಲಾಹು ಖೈರನ್.','ವರದಿ ಮಾಡಿ','ಮುಚ್ಚಿ'],
'sd':['جيڪڏهن توهان کي هن ترجمي ۾ ڪٿي به ڪا غلطي نظر اچي ته مهرباني ڪري ان جي نشاندهي ڪري اسان کي ڄاڻايو ته جيئن اسين ان کي درست ڪريون. جزاڪم الله خيرًا.','رپورٽ ڪريو','بند ڪريو'],
'si':['මෙම පරිවර්තනයේ කිසියම් වැරදීමක් ඔබට පෙනේ නම්, කරුණාකර එය පෙන්වා දී අපට දන්වන්න, අපි එය නිවැරදි කරන්නෙමු. ජසාකුමුල්ලාහු ඛෛරන්.','වාර්තා කරන්න','වසන්න']}
def S(t): return t.split('|')
NAMES={'ur':S('آسامی|برمی|کنڑ|سندھی|سنہالا'),'ar':S('الأسامية|البورمية|الكنادية|السندية|السنهالية'),'en':S('Assamese|Burmese|Kannada|Sindhi|Sinhala'),
'bn':S('অসমীয়া|বার্মিজ|কন্নড়|সিন্ধি|সিংহলি'),'hi':S('असमिया|बर्मी|कन्नड़|सिंधी|सिंहली'),'gu':S('આસામી|બર્મીઝ|કન્નડ|સિંધી|સિંહાલી'),
'fr':S('assamaise|birmane|kannada|sindhie|cingalaise'),'ne':S('असमिया|बर्मेली|कन्नड|सिन्धी|सिंहली'),'rur':S('Assamese|Burmese|Kannada|Sindhi|Sinhala'),
'ta':S('அசாமிய|பர்மிய|கன்னட|சிந்தி|சிங்கள'),'id':S('Assam|Burma|Kannada|Sindhi|Sinhala'),'tr':S('Assamca|Birmanca|Kannadaca|Sindice|Sinhalaca'),
'de':S('Assamesisch|Birmanisch|Kannada|Sindhi|Singhalesisch'),'bs':S('asamski|burmanski|kanada|sindhi|sinhalski'),'es':S('asamés|birmano|canarés|sindi|cingalés'),
'pt':S('assamês|birmanês|canarim|sindi|cingalês'),'ru':S('ассамский|бирманский|каннада|синдхи|сингальский'),'fa':S('آسامی|برمه‌ای|کنّده|سندی|سینهالی'),
'sw':S('Kiassam|Kiburma|Kikannada|Kisindhi|Kisinhala'),'ms':S('Assam|Burma|Kannada|Sindhi|Sinhala'),'uz':S('assamcha|birmancha|kannadacha|sindhcha|singalcha'),
'ps':S('آسامي|برمايي|کنډا|سندي|سنهالي')}
VI={'ur':'ویتنامی','ar':'الفيتنامية','en':'Vietnamese','bn':'ভিয়েতনামি','hi':'वियतनामी','gu':'વિયેતનામી','fr':'vietnamienne','ne':'भियतनामी','rur':'Vietnamese','ta':'வியட்நாமிய','id':'Vietnam','tr':'Vietnamca','de':'Vietnamesisch','bs':'vijetnamski','es':'vietnamita','pt':'vietnamita','ru':'вьетнамский','fa':'ویتنامی','sw':'Kivietinamu','ms':'Vietnam','uz':'vyetnamcha','ps':'ویتنامي'}
h=open('index.html',encoding='utf-8').read()
def sub1(pat,fn):
    global h
    m=re.search(pat,h,re.S);assert m,pat;h=h[:m.start()]+fn(m)+h[m.end():]
# TKL
def tkl(m):
    s=m.group(0)
    for l in L:
        if "'%s'"%l not in s: s=s.replace("'pa']","'pa','%s']"%l,1) if "'pa']" in s else s
    return s
sub1(r"const TKL=\[[^\]]*\]",lambda m:m.group(0) if all("'%s'"%l in m.group(0) for l in L) else m.group(0)[:-1]+''.join(",'%s'"%l for l in L if "'%s'"%l not in m.group(0))+']')
# TKGEO country hints
def geo(m):
    s=m.group(0)
    for cc,ls in {'MM':['my'],'LK':['si','ta'],'PK':['ps','rur','pa','sd']}.items():
        s=re.sub(r"\b%s:\[[^\]]*\]"%cc,"%s:[%s]"%(cc,','.join("'%s'"%x for x in ls)),s) if re.search(r"\b%s:\["%cc,s) else s.replace('GB:[]',"%s:[%s],GB:[]"%(cc,','.join("'%s'"%x for x in ls)),1)
    s=re.sub(r"IN:\[[^\]]*\]",lambda k:k.group(0) if "'as'" in k.group(0) else k.group(0)[:-1]+",'as','kn','sd']",s)
    return s
sub1(r"const TKGEO=\{.*?\};",geo)
# LEN, XLN0
sub1(r"const LEN=\{[^}]*\}",lambda m:m.group(0) if "as:'Assamese'" in m.group(0) else m.group(0)[:-1]+''.join(",%s:'%s'"%(l,LEN[l]) for l in L)+'}')
sub1(r"const XLN0=\{[^}]*\}",lambda m:m.group(0) if "as:'অসমীয়া'" in m.group(0) else m.group(0).replace("pa:'ਪੰਜਾਬੀ',","pa:'ਪੰਜਾਬੀ',"+''.join("%s:'%s',"%(l,XLN[l]) for l in L),1))
# RTL (sindhi)
h=h.replace("(['ur','ar','fa','ps','ckb','ug'].includes(l)?'تراث خیر القرون'","(['ur','ar','fa','ps','ckb','ug','sd'].includes(l)?'تراث خیر القرون'")
h=h.replace("l==='fa'||l==='ug')?'rtl':'ltr'","l==='fa'||l==='ug'||l==='sd')?'rtl':'ltr'")
h=h.replace("p.dir=['ur','ar','fa','ps','ckb','ug'].includes(lang)","p.dir=['ur','ar','fa','ps','ckb','ug','sd'].includes(lang)")
# report note
if "\nsd:['" not in h:
    anchor="\nwo:['Su ngeen gisee"
    assert anchor in h
    add=''.join("\n%s:%s,"%(l,json.dumps(RN[l],ensure_ascii=False,separators=(',',':'))) for l in L)
    h=h.replace(anchor,add+anchor,1)
# news cards
n=json.load(open('news.json',encoding='utf-8'));base=[c for c in n if c['id']=='20261227zs'][0];ids={c['id'] for c in n}
new=[]
for i,l in enumerate(L):
    if CID[l] in ids: continue
    c=json.loads(json.dumps(base));c['id']=CID[l];c['d']='28-12-2026'
    for u,v in c['t'].items():
        assert VI[u] in v,(u,v);c['t'][u]=v.replace(VI[u],NAMES[u][i])
    new.append(c)
n=new[::-1]+n
open('news.json','w',encoding='utf-8').write(json.dumps(n,ensure_ascii=False,separators=(',',':')))
lines=h.split('\n');j=[k for k,x in enumerate(lines) if x.lstrip().startswith('{"id":"20261227zt"')][0];pre=lines[j][:len(lines[j])-len(lines[j].lstrip())]
lines[j:j]=[pre+json.dumps(c,ensure_ascii=False,separators=(',',':'))+',' for c in new[::-1]]
open('index.html','w',encoding='utf-8').write('\n'.join(lines));print('cards',len(new))
